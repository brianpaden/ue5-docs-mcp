"""Local ONNX text embeddings via fastembed."""

from __future__ import annotations

import struct
import threading
from collections.abc import Iterable, Sequence
from typing import TYPE_CHECKING, Any, Protocol

if TYPE_CHECKING:
    import numpy as np

DEFAULT_EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"
DEFAULT_EMBEDDING_DIM = 384


class Embedder(Protocol):
    """Subset of ``fastembed.TextEmbedding`` used by the indexer and store."""

    def passage_embed(self, texts: Iterable[str], **kwargs: Any) -> Iterable[np.ndarray]: ...

    def query_embed(self, query: str, **kwargs: Any) -> Iterable[np.ndarray]: ...


_EMBEDDER_LOCK = threading.Lock()
_EMBEDDER_CACHE: dict[str, Embedder] = {}


def get_embedder(model_name: str = DEFAULT_EMBEDDING_MODEL) -> Embedder:
    """Lazily initialize and cache a fastembed ``TextEmbedding`` model."""
    with _EMBEDDER_LOCK:
        if model_name not in _EMBEDDER_CACHE:
            from fastembed import TextEmbedding

            _EMBEDDER_CACHE[model_name] = TextEmbedding(model_name=model_name)
        return _EMBEDDER_CACHE[model_name]


def serialize_f32(vector: Sequence[float]) -> bytes:
    """Pack a float sequence as little-endian float32 bytes for sqlite-vec."""
    return struct.pack(f"<{len(vector)}f", *vector)
