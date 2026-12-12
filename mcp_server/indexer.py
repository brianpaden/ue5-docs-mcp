"""Incremental offline RAG indexer for Unreal Engine Markdown documentation.

Builds `<docs_dir>/rag-index.db` containing:
  - `documents`: page metadata + SHA-256 content hashes for incremental updates
  - `chunks`: header-aware Markdown chunks
  - `chunks_fts`: SQLite FTS5 BM25 full-text index
  - `chunks_vec`: sqlite-vec float32 cosine vector index (fastembed)

Usage:
    uv run scripts/build_rag_index.py --version 5.8
    uv run scripts/build_rag_index.py --docs-dir docs/5.8
    uv run scripts/build_rag_index.py --all
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from mcp_server.chunker import MarkdownChunk, chunk_markdown, parse_doc_metadata
from mcp_server.rag import (
    DEFAULT_EMBEDDING_DIM,
    DEFAULT_EMBEDDING_MODEL,
    SCHEMA_VERSION,
    get_embedder,
    init_schema,
    open_rag_db,
    serialize_f32,
)
from mcp_server.versions import (
    VersionInfo,
    detect_version_from_dir,
    discover_versions,
    select_default_version,
)


def _safe_file_segment(seg: str) -> str:
    seg = seg.strip().lower()
    seg = re.sub(r"[^a-z0-9._-]+", "-", seg)
    seg = re.sub(r"-{2,}", "-", seg).strip("-")
    return seg or "untitled"


def build_toc_breadcrumbs(toc_file: Path) -> Dict[str, str]:
    """Map document slug -> 'Top Section > Sub Section > ...' from toc-tree.json."""
    if not toc_file.is_file():
        return {}
    try:
        data = json.loads(toc_file.read_text(encoding="utf-8"))
    except Exception:
        return {}

    breadcrumbs: Dict[str, str] = {}

    def walk(nodes: List[Dict[str, Any]], ancestors: List[str]) -> None:
        for node in nodes or []:
            title = str(node.get("title") or node.get("slug") or "").strip()
            page_path = str(node.get("page_path") or "")
            raw_slug = page_path.strip("/").split("/")[-1] if page_path else str(node.get("slug") or "")
            slug = _safe_file_segment(raw_slug) if raw_slug else ""
            if slug and slug not in breadcrumbs:
                breadcrumbs[slug] = " > ".join(ancestors) if ancestors else title
            sub = node.get("sub_entries") or []
            if sub:
                walk(sub, ancestors + ([title] if title else []))

    walk(data.get("entries") or [], [])
    return breadcrumbs


def _sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _delete_doc_and_chunks(conn: Any, slug: str) -> None:
    chunk_ids = [
        int(r[0]) for r in conn.execute("SELECT id FROM chunks WHERE slug = ?", (slug,)).fetchall()
    ]
    if chunk_ids:
        placeholders = ",".join("?" for _ in chunk_ids)
        conn.execute(f"DELETE FROM chunks_fts WHERE rowid IN ({placeholders})", chunk_ids)
        conn.execute(f"DELETE FROM chunks_vec WHERE chunk_id IN ({placeholders})", chunk_ids)
        conn.execute("DELETE FROM chunks WHERE slug = ?", (slug,))
    conn.execute("DELETE FROM documents WHERE slug = ?", (slug,))


def build_index_for_dir(
    docs_dir: Path,
    *,
    model_name: str = DEFAULT_EMBEDDING_MODEL,
    batch_size: int = 64,
    max_chars: int = 1600,
    overlap_chars: int = 180,
    force: bool = False,
    max_files: int = 0,
) -> Dict[str, Any]:
    """Build or incrementally update `<docs_dir>/rag-index.db`."""
    docs_dir = docs_dir.resolve()
    ue_dir = docs_dir / "en-us" / "unreal-engine"
    if not ue_dir.is_dir():
        raise FileNotFoundError(f"Markdown corpus directory not found: {ue_dir}")

    ue_version = detect_version_from_dir(docs_dir)
    db_path = docs_dir / "rag-index.db"

    t0 = time.monotonic()
    print(f"Indexing UE {ue_version} docs from {docs_dir}")
    print(f"  Model: {model_name} | DB: {db_path}")

    # Probe embedding dimension from the model once
    embedder = get_embedder(model_name)
    probe_vec = next(embedder.passage_embed(["probe"]))
    embedding_dim = len(probe_vec)

    if force and db_path.exists():
        db_path.unlink()
        for suffix in ("-wal", "-shm"):
            sidecar = Path(str(db_path) + suffix)
            if sidecar.exists():
                sidecar.unlink()

    conn = open_rag_db(db_path, readonly=False)
    try:
        init_schema(conn, embedding_dim=embedding_dim)

        existing_meta = {
            r["key"]: r["value"] for r in conn.execute("SELECT key, value FROM meta").fetchall()
        }
        if (
            existing_meta
            and (
                existing_meta.get("embedding_model") != model_name
                or existing_meta.get("embedding_dim") != str(embedding_dim)
                or existing_meta.get("schema_version") != SCHEMA_VERSION
            )
        ):
            print("  Index metadata changed; rebuilding index from scratch...")
            conn.close()
            db_path.unlink(missing_ok=True)
            conn = open_rag_db(db_path, readonly=False)
            init_schema(conn, embedding_dim=embedding_dim)

        breadcrumbs = build_toc_breadcrumbs(docs_dir / "toc-tree.json")
        md_files = sorted(ue_dir.glob("*.md"))
        if max_files > 0:
            md_files = md_files[:max_files]

        existing_hashes: Dict[str, str] = {
            str(r["slug"]): str(r["content_hash"])
            for r in conn.execute("SELECT slug, content_hash FROM documents").fetchall()
        }

        current_slugs = {p.stem for p in md_files}
        deleted_slugs = set(existing_hashes.keys()) - current_slugs
        if deleted_slugs:
            with conn:
                for slug in deleted_slugs:
                    _delete_doc_and_chunks(conn, slug)
            print(f"  Removed {len(deleted_slugs)} deleted document(s).")

        to_index: List[Tuple[Path, str, str, str]] = []  # (path, slug, content, sha256)
        skipped = 0
        for md_path in md_files:
            slug = md_path.stem
            content = md_path.read_text(encoding="utf-8")
            content_hash = _sha256_text(content)
            if existing_hashes.get(slug) == content_hash:
                skipped += 1
                continue
            to_index.append((md_path, slug, content, content_hash))

        print(
            f"  Found {len(md_files)} pages: {len(to_index)} to index, {skipped} unchanged."
        )

        total_chunks_added = 0
        now_iso = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

        # Process in document groups so memory stays bounded and progress is visible
        doc_batch_size = 50
        for start in range(0, len(to_index), doc_batch_size):
            doc_batch = to_index[start : start + doc_batch_size]
            pending_chunks: List[Tuple[str, str, str, MarkdownChunk]] = []
            doc_records: List[Tuple[str, str, str, str, str, int]] = []

            for _, slug, content, content_hash in doc_batch:
                meta = parse_doc_metadata(content, fallback_title=slug)
                breadcrumb = breadcrumbs.get(slug, "")
                chunks = chunk_markdown(
                    content,
                    max_chars=max_chars,
                    overlap_chars=overlap_chars,
                )
                doc_records.append(
                    (slug, meta.title, meta.source_url, breadcrumb, content_hash, len(content))
                )
                for ch in chunks:
                    pending_chunks.append((slug, meta.title, breadcrumb, ch))

            # Build rich embedding passages combining title, breadcrumb, heading, and body
            passages = [
                f"{title}\n{breadcrumb}\n{ch.heading_path}\n\n{ch.text}".strip()
                for _, title, breadcrumb, ch in pending_chunks
            ]

            embeddings = (
                list(embedder.passage_embed(passages, batch_size=batch_size))
                if passages
                else []
            )

            with conn:
                for slug, title, source_url, breadcrumb, content_hash, char_count in doc_records:
                    _delete_doc_and_chunks(conn, slug)
                    conn.execute(
                        """
                        INSERT INTO documents (slug, title, source_url, breadcrumb, content_hash, char_count, updated_at)
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                        """,
                        (slug, title, source_url, breadcrumb, content_hash, char_count, now_iso),
                    )

                for (slug, title, breadcrumb, ch), vec in zip(pending_chunks, embeddings):
                    cur = conn.execute(
                        """
                        INSERT INTO chunks (slug, chunk_index, heading_path, text)
                        VALUES (?, ?, ?, ?)
                        """,
                        (slug, ch.chunk_index, ch.heading_path, ch.text),
                    )
                    chunk_id = int(cur.lastrowid)
                    conn.execute(
                        """
                        INSERT INTO chunks_fts (rowid, title, breadcrumb, heading_path, text)
                        VALUES (?, ?, ?, ?, ?)
                        """,
                        (chunk_id, title, breadcrumb, ch.heading_path, ch.text),
                    )
                    conn.execute(
                        """
                        INSERT INTO chunks_vec (chunk_id, embedding)
                        VALUES (?, ?)
                        """,
                        (chunk_id, serialize_f32(vec.tolist())),
                    )

            total_chunks_added += len(pending_chunks)
            done_docs = min(start + doc_batch_size, len(to_index))
            elapsed = time.monotonic() - t0
            print(
                f"  [{done_docs}/{len(to_index)} docs] "
                f"+{total_chunks_added} chunks embedded ({elapsed:.1f}s)"
            )

        with conn:
            meta_rows = [
                ("schema_version", SCHEMA_VERSION),
                ("embedding_model", model_name),
                ("embedding_dim", str(embedding_dim)),
                ("ue_version", ue_version),
                ("built_at", now_iso),
            ]
            conn.executemany(
                "INSERT OR REPLACE INTO meta (key, value) VALUES (?, ?)", meta_rows
            )

        total_docs = conn.execute("SELECT COUNT(*) FROM documents").fetchone()[0]
        total_chunks = conn.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
    finally:
        conn.close()

    size_mb = db_path.stat().st_size / (1024 * 1024)
    elapsed = time.monotonic() - t0
    print(
        f"Done! {db_path} ({size_mb:.1f} MB) — "
        f"{total_docs:,} docs, {total_chunks:,} chunks in {elapsed:.1f}s"
    )
    return {
        "db_path": str(db_path),
        "ue_version": ue_version,
        "documents": total_docs,
        "chunks": total_chunks,
        "indexed_now": len(to_index),
        "skipped": skipped,
        "elapsed_seconds": round(elapsed, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build or incrementally update the SQLite FTS5 + sqlite-vec RAG index."
    )
    parser.add_argument(
        "--docs-dir",
        type=Path,
        default=None,
        help="Explicit docs directory (e.g. docs/5.8 or docs-md-py-5.8)",
    )
    parser.add_argument(
        "--docs-root",
        type=Path,
        default=None,
        help="Canonical versioned docs root directory (default: <repo>/docs)",
    )
    parser.add_argument(
        "--version",
        default="",
        help="UE version to index (e.g. 5.8, 5.7). Defaults to highest discovered version.",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        default=False,
        help="Index all discovered UE documentation versions.",
    )
    parser.add_argument(
        "--model",
        default=DEFAULT_EMBEDDING_MODEL,
        help=f"fastembed model name (default: {DEFAULT_EMBEDDING_MODEL})",
    )
    parser.add_argument(
        "--batch-size",
        type=int,
        default=64,
        help="Embedding batch size (default: 64)",
    )
    parser.add_argument(
        "--max-chars",
        type=int,
        default=1600,
        help="Target max characters per chunk (default: 1600)",
    )
    parser.add_argument(
        "--overlap-chars",
        type=int,
        default=180,
        help="Overlap characters between split chunks (default: 180)",
    )
    parser.add_argument(
        "--max-files",
        type=int,
        default=0,
        help="Limit number of files to index (0 = all; useful for quick testing)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        default=False,
        help="Rebuild the RAG index from scratch",
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent

    targets: List[Path] = []
    if args.docs_dir is not None:
        targets.append(args.docs_dir.resolve())
    else:
        versions = discover_versions(repo_root=repo_root, docs_root=args.docs_root)
        if not versions:
            raise SystemExit(
                f"No UE documentation directories found under {repo_root / 'docs'} or legacy docs-md-py*."
            )
        if args.all:
            targets = [v.docs_dir for v in versions.values()]
        else:
            chosen = select_default_version(versions, preferred=args.version or None)
            if chosen is None or (args.version and args.version not in versions):
                avail = ", ".join(sorted(versions.keys()))
                raise SystemExit(f"Version '{args.version}' not found. Available: {avail}")
            targets.append(versions[chosen].docs_dir)

    for target in targets:
        build_index_for_dir(
            target,
            model_name=args.model,
            batch_size=args.batch_size,
            max_chars=args.max_chars,
            overlap_chars=args.overlap_chars,
            force=args.force,
            max_files=args.max_files,
        )


if __name__ == "__main__":
    main()
