"""Single-file SQLite FTS5 + sqlite-vec hybrid RAG store using fastembed."""

from __future__ import annotations

import re
import sqlite3
import struct
import threading
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

import sqlite_vec


DEFAULT_EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"
DEFAULT_EMBEDDING_DIM = 384
SCHEMA_VERSION = "1"

_EMBEDDER_LOCK = threading.Lock()
_EMBEDDER_CACHE: Dict[str, Any] = {}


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


def serialize_f32(vector: Sequence[float]) -> bytes:
    """Pack a float sequence as little-endian float32 bytes for sqlite-vec."""
    return struct.pack(f"<{len(vector)}f", *vector)


def get_embedder(model_name: str = DEFAULT_EMBEDDING_MODEL) -> Any:
    """Lazily initialize and cache a fastembed TextEmbedding model."""
    with _EMBEDDER_LOCK:
        if model_name not in _EMBEDDER_CACHE:
            from fastembed import TextEmbedding

            _EMBEDDER_CACHE[model_name] = TextEmbedding(model_name=model_name)
        return _EMBEDDER_CACHE[model_name]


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


def init_schema(
    conn: sqlite3.Connection,
    embedding_dim: int = DEFAULT_EMBEDDING_DIM,
) -> None:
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


def _build_fts_query(raw_query: str) -> str:
    """Convert an arbitrary user query into a safe FTS5 MATCH expression."""
    tokens = re.findall(r"[A-Za-z0-9_.-]+", raw_query)
    if not tokens:
        return ""
    # Quote each token so FTS5 operators (AND/OR/NOT/NEAR) or punctuation never error
    quoted = [f'"{tok}"' for tok in tokens[:16]]
    if len(quoted) == 1:
        return quoted[0]
    return " AND ".join(quoted)


def _build_fts_or_query(raw_query: str) -> str:
    tokens = re.findall(r"[A-Za-z0-9_.-]+", raw_query)
    if not tokens:
        return ""
    return " OR ".join(f'"{tok}"' for tok in tokens[:16])


class RagStore:
    """Read-only hybrid search interface over a per-version rag-index.db."""

    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self._conn = open_rag_db(db_path, readonly=True)
        self._lock = threading.Lock()
        self.meta = self._load_meta()

    def _load_meta(self) -> Dict[str, str]:
        try:
            rows = self._conn.execute("SELECT key, value FROM meta").fetchall()
            return {r["key"]: r["value"] for r in rows}
        except sqlite3.Error:
            return {}

    @property
    def embedding_model(self) -> str:
        return self.meta.get("embedding_model", DEFAULT_EMBEDDING_MODEL)

    def stats(self) -> Dict[str, Any]:
        with self._lock:
            doc_count = self._conn.execute("SELECT COUNT(*) FROM documents").fetchone()[0]
            chunk_count = self._conn.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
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

    def _fts_search(self, query: str, limit: int) -> List[Tuple[int, float]]:
        fts_expr = _build_fts_query(query)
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
                or_expr = _build_fts_or_query(query)
                rows = self._conn.execute(sql, (or_expr, limit)).fetchall()
        # bm25() returns negative scores where more negative = better match
        return [(int(r["chunk_id"]), float(-r["rank"])) for r in rows]

    def _vec_search(self, query: str, limit: int) -> List[Tuple[int, float]]:
        embedder = get_embedder(self.embedding_model)
        query_vec = next(embedder.query_embed(query))
        vec_bytes = serialize_f32(query_vec.tolist())

        sql = """
            SELECT chunk_id, distance
            FROM chunks_vec
            WHERE embedding MATCH ? AND k = ?
            ORDER BY distance
        """
        with self._lock:
            rows = self._conn.execute(sql, (vec_bytes, limit)).fetchall()
        # cosine distance in [0, 2] → similarity in [-1, 1]
        return [(int(r["chunk_id"]), max(0.0, 1.0 - float(r["distance"]))) for r in rows]

    def _fetch_chunks(self, chunk_ids: Iterable[int]) -> Dict[int, sqlite3.Row]:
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

    def search(
        self,
        query: str,
        max_results: int = 8,
        section: Optional[str] = None,
        mode: str = "hybrid",
    ) -> List[SearchHit]:
        """Run hybrid (FTS5 + sqlite-vec RRF), semantic, or keyword search."""
        mode = mode.lower().strip()
        if mode not in {"hybrid", "semantic", "keyword"}:
            mode = "hybrid"

        # Over-fetch when filtering by section or deduplicating multiple chunks per page
        fetch_k = max(max_results * 5, 40) if section else max(max_results * 3, 24)

        fts_results: List[Tuple[int, float]] = []
        vec_results: List[Tuple[int, float]] = []

        if mode in {"hybrid", "keyword"}:
            fts_results = self._fts_search(query, fetch_k)
        if mode in {"hybrid", "semantic"}:
            vec_results = self._vec_search(query, fetch_k)

        # Combine scores
        rrf_k = 60.0
        combined: Dict[int, Tuple[float, str]] = {}

        if mode == "hybrid":
            fts_ranks = {cid: idx for idx, (cid, _) in enumerate(fts_results, start=1)}
            vec_ranks = {cid: idx for idx, (cid, _) in enumerate(vec_results, start=1)}
            all_ids = set(fts_ranks.keys()) | set(vec_ranks.keys())
            for cid in all_ids:
                score = 0.0
                if cid in fts_ranks:
                    score += 1.0 / (rrf_k + fts_ranks[cid])
                if cid in vec_ranks:
                    score += 1.0 / (rrf_k + vec_ranks[cid])
                if cid in fts_ranks and cid in vec_ranks:
                    mtype = "hybrid"
                elif cid in vec_ranks:
                    mtype = "semantic"
                else:
                    mtype = "keyword"
                combined[cid] = (score, mtype)
        elif mode == "semantic":
            for cid, sim in vec_results:
                combined[cid] = (sim, "semantic")
        else:
            for cid, bm25_score in fts_results:
                combined[cid] = (bm25_score, "keyword")

        if not combined:
            return []

        ranked_ids = sorted(combined.keys(), key=lambda cid: -combined[cid][0])
        rows_by_id = self._fetch_chunks(ranked_ids)

        section_lower = section.strip().lower() if section else ""
        hits: List[SearchHit] = []
        per_slug_count: Dict[str, int] = {}

        for cid in ranked_ids:
            row = rows_by_id.get(cid)
            if row is None:
                continue
            slug = str(row["slug"])
            breadcrumb = str(row["breadcrumb"])
            heading_path = str(row["heading_path"])

            if section_lower:
                haystack = f"{breadcrumb} {slug} {heading_path}".lower()
                if section_lower not in haystack:
                    continue

            # Cap to at most 2 chunks from the same page so results stay diverse
            if per_slug_count.get(slug, 0) >= 2:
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
