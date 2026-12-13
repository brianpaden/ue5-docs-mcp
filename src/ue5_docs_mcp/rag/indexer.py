"""Incremental offline RAG indexer for Unreal Engine Markdown documentation.

Builds ``<docs_dir>/rag-index.db`` containing:

- ``documents``: page metadata + SHA-256 content hashes for incremental updates
- ``chunks``: header-aware Markdown chunks
- ``chunks_fts``: SQLite FTS5 BM25 full-text index
- ``chunks_vec``: sqlite-vec float32 cosine vector index (fastembed)
"""

from __future__ import annotations

import hashlib
import json
import re
import sqlite3
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from ue5_docs_mcp.rag import embeddings
from ue5_docs_mcp.rag.chunker import MarkdownChunk, chunk_markdown, parse_doc_metadata
from ue5_docs_mcp.rag.embeddings import DEFAULT_EMBEDDING_MODEL
from ue5_docs_mcp.rag.store import SCHEMA_VERSION, init_schema, open_rag_db
from ue5_docs_mcp.versions import detect_version_for_dir

_DOC_BATCH_SIZE = 50


@dataclass
class IndexResult:
    db_path: Path
    ue_version: str
    documents: int
    chunks: int
    indexed_now: int
    skipped: int
    removed: int
    elapsed_seconds: float


def _safe_file_segment(seg: str) -> str:
    seg = seg.strip().lower()
    seg = re.sub(r"[^a-z0-9._-]+", "-", seg)
    seg = re.sub(r"-{2,}", "-", seg).strip("-")
    return seg or "untitled"


def build_toc_breadcrumbs(toc_file: Path) -> dict[str, str]:
    """Map document slug -> ``'Top Section > Sub Section > ...'`` from ``toc-tree.json``."""
    if not toc_file.is_file():
        return {}
    try:
        data = json.loads(toc_file.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}

    breadcrumbs: dict[str, str] = {}

    def walk(nodes: list[dict[str, Any]], ancestors: list[str]) -> None:
        for node in nodes or []:
            title = str(node.get("title") or node.get("slug") or "").strip()
            page_path = str(node.get("page_path") or "")
            raw_slug = (
                page_path.strip("/").split("/")[-1] if page_path else str(node.get("slug") or "")
            )
            slug = _safe_file_segment(raw_slug) if raw_slug else ""
            if slug and slug not in breadcrumbs:
                breadcrumbs[slug] = " > ".join(ancestors) if ancestors else title
            sub = node.get("sub_entries") or []
            if sub:
                walk(sub, [*ancestors, title] if title else ancestors)

    walk(data.get("entries") or [], [])
    return breadcrumbs


def _sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _delete_doc_and_chunks(conn: sqlite3.Connection, slug: str) -> None:
    chunk_ids = [
        int(r[0]) for r in conn.execute("SELECT id FROM chunks WHERE slug = ?", (slug,)).fetchall()
    ]
    if chunk_ids:
        placeholders = ",".join("?" for _ in chunk_ids)
        conn.execute(f"DELETE FROM chunks_fts WHERE rowid IN ({placeholders})", chunk_ids)
        conn.execute(f"DELETE FROM chunks_vec WHERE chunk_id IN ({placeholders})", chunk_ids)
        conn.execute("DELETE FROM chunks WHERE slug = ?", (slug,))
    conn.execute("DELETE FROM documents WHERE slug = ?", (slug,))


def _remove_db_files(db_path: Path) -> None:
    for path in (db_path, Path(f"{db_path}-wal"), Path(f"{db_path}-shm")):
        path.unlink(missing_ok=True)


def build_index_for_dir(
    docs_dir: Path,
    *,
    model_name: str = DEFAULT_EMBEDDING_MODEL,
    batch_size: int = 64,
    max_chars: int = 1600,
    overlap_chars: int = 180,
    force: bool = False,
    max_files: int = 0,
) -> IndexResult:
    """Build or incrementally update ``<docs_dir>/rag-index.db``."""
    docs_dir = docs_dir.resolve()
    ue_dir = docs_dir / "en-us" / "unreal-engine"
    if not ue_dir.is_dir():
        raise FileNotFoundError(f"Markdown corpus directory not found: {ue_dir}")

    ue_version = detect_version_for_dir(docs_dir)
    db_path = docs_dir / "rag-index.db"

    t0 = time.monotonic()
    print(f"Indexing UE {ue_version} docs from {docs_dir}")
    print(f"  Model: {model_name} | DB: {db_path}")

    embedder = embeddings.get_embedder(model_name)
    embedding_dim = len(next(iter(embedder.passage_embed(["probe"]))))

    if force:
        _remove_db_files(db_path)

    conn = open_rag_db(db_path, readonly=False)
    try:
        init_schema(conn, embedding_dim=embedding_dim)

        existing_meta = {
            str(r["key"]): str(r["value"])
            for r in conn.execute("SELECT key, value FROM meta").fetchall()
        }
        if existing_meta and (
            existing_meta.get("embedding_model") != model_name
            or existing_meta.get("embedding_dim") != str(embedding_dim)
            or existing_meta.get("schema_version") != SCHEMA_VERSION
        ):
            print("  Index metadata changed; rebuilding index from scratch...")
            conn.close()
            _remove_db_files(db_path)
            conn = open_rag_db(db_path, readonly=False)
            init_schema(conn, embedding_dim=embedding_dim)

        breadcrumbs = build_toc_breadcrumbs(docs_dir / "toc-tree.json")
        md_files = sorted(ue_dir.glob("*.md"))
        if max_files > 0:
            md_files = md_files[:max_files]

        existing_hashes: dict[str, str] = {
            str(r["slug"]): str(r["content_hash"])
            for r in conn.execute("SELECT slug, content_hash FROM documents").fetchall()
        }

        current_slugs = {p.stem for p in md_files}
        deleted_slugs = set(existing_hashes) - current_slugs
        if deleted_slugs:
            with conn:
                for slug in deleted_slugs:
                    _delete_doc_and_chunks(conn, slug)
            print(f"  Removed {len(deleted_slugs)} deleted document(s).")

        to_index: list[tuple[str, str, str]] = []  # (slug, content, sha256)
        skipped = 0
        for md_path in md_files:
            content = md_path.read_text(encoding="utf-8")
            content_hash = _sha256_text(content)
            if existing_hashes.get(md_path.stem) == content_hash:
                skipped += 1
                continue
            to_index.append((md_path.stem, content, content_hash))

        print(f"  Found {len(md_files)} pages: {len(to_index)} to index, {skipped} unchanged.")

        total_chunks_added = 0
        now_iso = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

        # Process in document groups so memory stays bounded and progress is visible
        for start in range(0, len(to_index), _DOC_BATCH_SIZE):
            doc_batch = to_index[start : start + _DOC_BATCH_SIZE]
            pending_chunks: list[tuple[str, str, str, MarkdownChunk]] = []
            doc_records: list[tuple[str, str, str, str, str, int]] = []

            for slug, content, content_hash in doc_batch:
                meta = parse_doc_metadata(content, fallback_title=slug)
                breadcrumb = breadcrumbs.get(slug, "")
                chunks = chunk_markdown(content, max_chars=max_chars, overlap_chars=overlap_chars)
                doc_records.append(
                    (slug, meta.title, meta.source_url, breadcrumb, content_hash, len(content))
                )
                pending_chunks.extend((slug, meta.title, breadcrumb, ch) for ch in chunks)

            # Rich embedding passages combine title, breadcrumb, heading, and body
            passages = [
                f"{title}\n{breadcrumb}\n{ch.heading_path}\n\n{ch.text}".strip()
                for _, title, breadcrumb, ch in pending_chunks
            ]
            vectors = (
                list(embedder.passage_embed(passages, batch_size=batch_size)) if passages else []
            )

            with conn:
                for slug, title, source_url, breadcrumb, content_hash, char_count in doc_records:
                    _delete_doc_and_chunks(conn, slug)
                    conn.execute(
                        """
                        INSERT INTO documents (
                            slug, title, source_url, breadcrumb,
                            content_hash, char_count, updated_at
                        )
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                        """,
                        (slug, title, source_url, breadcrumb, content_hash, char_count, now_iso),
                    )

                for (slug, title, breadcrumb, ch), vec in zip(pending_chunks, vectors, strict=True):
                    cur = conn.execute(
                        "INSERT INTO chunks (slug, chunk_index, heading_path, text) "
                        "VALUES (?, ?, ?, ?)",
                        (slug, ch.chunk_index, ch.heading_path, ch.text),
                    )
                    chunk_id = int(cur.lastrowid or 0)
                    conn.execute(
                        "INSERT INTO chunks_fts (rowid, title, breadcrumb, heading_path, text) "
                        "VALUES (?, ?, ?, ?, ?)",
                        (chunk_id, title, breadcrumb, ch.heading_path, ch.text),
                    )
                    conn.execute(
                        "INSERT INTO chunks_vec (chunk_id, embedding) VALUES (?, ?)",
                        (chunk_id, embeddings.serialize_f32(vec.tolist())),
                    )

            total_chunks_added += len(pending_chunks)
            done_docs = min(start + _DOC_BATCH_SIZE, len(to_index))
            print(
                f"  [{done_docs}/{len(to_index)} docs] "
                f"+{total_chunks_added} chunks embedded ({time.monotonic() - t0:.1f}s)"
            )

        build_seconds = round(time.monotonic() - t0, 2)
        with conn:
            conn.executemany(
                "INSERT OR REPLACE INTO meta (key, value) VALUES (?, ?)",
                [
                    ("schema_version", SCHEMA_VERSION),
                    ("embedding_model", model_name),
                    ("embedding_dim", str(embedding_dim)),
                    ("ue_version", ue_version),
                    ("built_at", now_iso),
                    ("build_seconds", str(build_seconds)),
                ],
            )

        total_docs = int(conn.execute("SELECT COUNT(*) FROM documents").fetchone()[0])
        total_chunks = int(conn.execute("SELECT COUNT(*) FROM chunks").fetchone()[0])

        # Fold the write-ahead log back into the main DB file. Readers open the
        # DB read-only and never checkpoint, so without this the -wal file lingers.
        conn.execute("PRAGMA wal_checkpoint(TRUNCATE);")
    finally:
        conn.close()

    size_mb = db_path.stat().st_size / (1024 * 1024)
    elapsed = time.monotonic() - t0
    print(
        f"Done! {db_path} ({size_mb:.1f} MB) - "
        f"{total_docs:,} docs, {total_chunks:,} chunks in {elapsed:.1f}s"
    )
    return IndexResult(
        db_path=db_path,
        ue_version=ue_version,
        documents=total_docs,
        chunks=total_chunks,
        indexed_now=len(to_index),
        skipped=skipped,
        removed=len(deleted_slugs),
        elapsed_seconds=round(elapsed, 2),
    )
