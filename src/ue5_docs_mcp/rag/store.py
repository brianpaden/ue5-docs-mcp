"""Single-file SQLite FTS5 + sqlite-vec hybrid RAG store."""

from __future__ import annotations

import re
import sqlite3
import threading
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import sqlite_vec

from ue5_docs_mcp.rag import embeddings
from ue5_docs_mcp.rag.embeddings import DEFAULT_EMBEDDING_DIM, DEFAULT_EMBEDDING_MODEL

SCHEMA_VERSION = "1"
_RRF_K = 60.0
_MAX_CHUNKS_PER_PAGE = 2


@dataclass
class SearchHit:
    slug: str
    title: str
    breadcrumb: str
    heading_path: str
    source_url: str
    text: str
    score: float
    match_type: str  # "hybrid" | "semantic" | "keyword"


def open_rag_db(db_path: Path, readonly: bool = False) -> sqlite3.Connection:
    """Open a SQLite connection with sqlite-vec loaded."""
    if readonly:
        uri = f"file:{db_path.as_posix()}?mode=ro"
        conn = sqlite3.connect(uri, uri=True, check_same_thread=False)
    else:
        db_path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(str(db_path), check_same_thread=False)

    conn.row_factory = sqlite3.Row
    conn.enable_load_extension(True)
    try:
        sqlite_vec.load(conn)
    finally:
        conn.enable_load_extension(False)

    if not readonly:
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")
        conn.execute("PRAGMA foreign_keys=ON;")
    return conn


def init_schema(conn: sqlite3.Connection, embedding_dim: int = DEFAULT_EMBEDDING_DIM) -> None:
    """Create tables, FTS5 index, and sqlite-vec virtual table if not present."""
    conn.executescript(
        f"""
        CREATE TABLE IF NOT EXISTS meta (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS documents (
            slug TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            source_url TEXT NOT NULL DEFAULT '',
            breadcrumb TEXT NOT NULL DEFAULT '',
            content_hash TEXT NOT NULL,
            char_count INTEGER NOT NULL DEFAULT 0,
            updated_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            slug TEXT NOT NULL,
            chunk_index INTEGER NOT NULL,
            heading_path TEXT NOT NULL DEFAULT '',
            text TEXT NOT NULL,
            FOREIGN KEY(slug) REFERENCES documents(slug) ON DELETE CASCADE
        );

        CREATE INDEX IF NOT EXISTS idx_chunks_slug ON chunks(slug);

        CREATE VIRTUAL TABLE IF NOT EXISTS chunks_fts USING fts5(
            title,
            breadcrumb,
            heading_path,
            text,
            tokenize="porter unicode61 tokenchars '_.-'"
        );

        CREATE VIRTUAL TABLE IF NOT EXISTS chunks_vec USING vec0(
            chunk_id INTEGER PRIMARY KEY,
            embedding float[{embedding_dim}] distance_metric=cosine
        );
        """
    )
    conn.commit()


def _query_tokens(raw_query: str) -> list[str]:
    return re.findall(r"[A-Za-z0-9_.-]+", raw_query)[:16]


def build_fts_query(raw_query: str, operator: str = "AND") -> str:
    """Convert an arbitrary user query into a safe FTS5 MATCH expression.

    Each token is quoted so FTS5 operators or punctuation never raise errors.
    """
    tokens = _query_tokens(raw_query)
    return f" {operator} ".join(f'"{tok}"' for tok in tokens)


class RagStore:
    """Read-only hybrid search interface over a per-version ``rag-index.db``."""

    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self._conn = open_rag_db(db_path, readonly=True)
        self._lock = threading.Lock()
        self.meta = self._load_meta()

    def _load_meta(self) -> dict[str, str]:
        try:
            rows = self._conn.execute("SELECT key, value FROM meta").fetchall()
        except sqlite3.Error:
            return {}
        return {str(r["key"]): str(r["value"]) for r in rows}

    @property
    def embedding_model(self) -> str:
        return self.meta.get("embedding_model", DEFAULT_EMBEDDING_MODEL)

    def stats(self) -> dict[str, Any]:
        with self._lock:
            doc_count = int(self._conn.execute("SELECT COUNT(*) FROM documents").fetchone()[0])
            chunk_count = int(self._conn.execute("SELECT COUNT(*) FROM chunks").fetchone()[0])
        return {
            "documents": doc_count,
            "chunks": chunk_count,
            "embedding_model": self.embedding_model,
            "ue_version": self.meta.get("ue_version", ""),
            "built_at": self.meta.get("built_at", ""),
        }

    def close(self) -> None:
        with self._lock:
            self._conn.close()

    def _fts_search(self, query: str, limit: int) -> list[tuple[int, float]]:
        fts_expr = build_fts_query(query, "AND")
        if not fts_expr:
            return []

        sql = """
            SELECT rowid AS chunk_id, bm25(chunks_fts, 4.0, 2.0, 2.5, 1.0) AS rank
            FROM chunks_fts
            WHERE chunks_fts MATCH ?
            ORDER BY rank
            LIMIT ?
        """
        with self._lock:
            rows = self._conn.execute(sql, (fts_expr, limit)).fetchall()
            if not rows and " AND " in fts_expr:
                rows = self._conn.execute(sql, (build_fts_query(query, "OR"), limit)).fetchall()
        # bm25() returns negative scores where more negative = better match
        return [(int(r["chunk_id"]), float(-r["rank"])) for r in rows]

    def _vec_search(self, query: str, limit: int) -> list[tuple[int, float]]:
        embedder = embeddings.get_embedder(self.embedding_model)
        query_vec = next(iter(embedder.query_embed(query)))
        vec_bytes = embeddings.serialize_f32(query_vec.tolist())

        sql = """
            SELECT chunk_id, distance
            FROM chunks_vec
            WHERE embedding MATCH ? AND k = ?
            ORDER BY distance
        """
        with self._lock:
            rows = self._conn.execute(sql, (vec_bytes, limit)).fetchall()
        # cosine distance in [0, 2] -> similarity clamped to [0, 1]
        return [(int(r["chunk_id"]), max(0.0, 1.0 - float(r["distance"]))) for r in rows]

    def _fetch_chunks(self, chunk_ids: Iterable[int]) -> dict[int, sqlite3.Row]:
        ids = list(chunk_ids)
        if not ids:
            return {}
        placeholders = ",".join("?" for _ in ids)
        sql = f"""
            SELECT c.id, c.slug, c.heading_path, c.text,
                   d.title, d.breadcrumb, d.source_url
            FROM chunks c
            JOIN documents d ON d.slug = c.slug
            WHERE c.id IN ({placeholders})
        """
        with self._lock:
            rows = self._conn.execute(sql, ids).fetchall()
        return {int(r["id"]): r for r in rows}

    @staticmethod
    def _fuse(
        mode: str,
        fts_results: list[tuple[int, float]],
        vec_results: list[tuple[int, float]],
    ) -> dict[int, tuple[float, str]]:
        combined: dict[int, tuple[float, str]] = {}
        if mode == "semantic":
            for cid, sim in vec_results:
                combined[cid] = (sim, "semantic")
            return combined
        if mode == "keyword":
            for cid, bm25_score in fts_results:
                combined[cid] = (bm25_score, "keyword")
            return combined

        # Hybrid: Reciprocal Rank Fusion
        fts_ranks = {cid: idx for idx, (cid, _) in enumerate(fts_results, start=1)}
        vec_ranks = {cid: idx for idx, (cid, _) in enumerate(vec_results, start=1)}
        for cid in set(fts_ranks) | set(vec_ranks):
            score = 0.0
            if cid in fts_ranks:
                score += 1.0 / (_RRF_K + fts_ranks[cid])
            if cid in vec_ranks:
                score += 1.0 / (_RRF_K + vec_ranks[cid])
            if cid in fts_ranks and cid in vec_ranks:
                mtype = "hybrid"
            elif cid in vec_ranks:
                mtype = "semantic"
            else:
                mtype = "keyword"
            combined[cid] = (score, mtype)
        return combined

    def search(
        self,
        query: str,
        max_results: int = 8,
        section: str | None = None,
        mode: str = "hybrid",
    ) -> list[SearchHit]:
        """Run hybrid (FTS5 + sqlite-vec RRF), semantic, or keyword search."""
        mode = mode.lower().strip()
        if mode not in {"hybrid", "semantic", "keyword"}:
            mode = "hybrid"

        # Over-fetch when filtering by section or de-duplicating chunks per page
        fetch_k = max(max_results * 5, 40) if section else max(max_results * 3, 24)

        fts_results = self._fts_search(query, fetch_k) if mode in {"hybrid", "keyword"} else []
        vec_results = self._vec_search(query, fetch_k) if mode in {"hybrid", "semantic"} else []

        combined = self._fuse(mode, fts_results, vec_results)
        if not combined:
            return []

        ranked_ids = sorted(combined, key=lambda cid: -combined[cid][0])
        rows_by_id = self._fetch_chunks(ranked_ids)

        section_lower = section.strip().lower() if section else ""
        hits: list[SearchHit] = []
        per_slug_count: dict[str, int] = {}

        for cid in ranked_ids:
            row = rows_by_id.get(cid)
            if row is None:
                continue
            slug = str(row["slug"])
            breadcrumb = str(row["breadcrumb"])
            heading_path = str(row["heading_path"])

            if section_lower and section_lower not in f"{breadcrumb} {slug} {heading_path}".lower():
                continue

            # Keep results diverse: at most N chunks from the same page
            if per_slug_count.get(slug, 0) >= _MAX_CHUNKS_PER_PAGE:
                continue
            per_slug_count[slug] = per_slug_count.get(slug, 0) + 1

            score, mtype = combined[cid]
            hits.append(
                SearchHit(
                    slug=slug,
                    title=str(row["title"]),
                    breadcrumb=breadcrumb,
                    heading_path=heading_path,
                    source_url=str(row["source_url"]),
                    text=str(row["text"]),
                    score=score,
                    match_type=mtype,
                )
            )
            if len(hits) >= max_results:
                break

        return hits
