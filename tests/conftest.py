"""Shared fixtures: deterministic fake embedder and a tiny sample docs corpus."""

from __future__ import annotations

import hashlib
import json
import math
from collections.abc import Callable, Iterable, Iterator
from pathlib import Path
from typing import Any

import numpy as np
import pytest

from ue5_docs_mcp.paths import ENV_DOCS_ROOT
from ue5_docs_mcp.rag import embeddings


class FakeEmbedder:
    """Deterministic 32-dim bag-of-words embedder for fast offline tests."""

    DIM = 32

    def _embed_one(self, text: str) -> np.ndarray:
        vec = np.zeros(self.DIM, dtype=np.float32)
        for tok in text.lower().split():
            h = int(hashlib.md5(tok.encode("utf-8")).hexdigest()[:8], 16)
            vec[h % self.DIM] += 1.0
        norm = math.sqrt(float(np.dot(vec, vec)))
        if norm > 0:
            vec /= norm
        else:
            vec[0] = 1.0
        return vec

    def passage_embed(self, texts: Iterable[str], **_: Any) -> Iterator[np.ndarray]:
        for t in texts:
            yield self._embed_one(t)

    def query_embed(self, query: str, **_: Any) -> Iterator[np.ndarray]:
        yield self._embed_one(query)


@pytest.fixture
def fake_embedder(monkeypatch: pytest.MonkeyPatch) -> FakeEmbedder:
    fake = FakeEmbedder()
    monkeypatch.setattr(embeddings, "get_embedder", lambda model_name="": fake)
    return fake


@pytest.fixture(autouse=True)
def _isolate_docs_root_env(monkeypatch: pytest.MonkeyPatch) -> None:
    """Never let a developer's UE5_DOCS_ROOT leak into tests."""
    monkeypatch.delenv(ENV_DOCS_ROOT, raising=False)


def write_sample_corpus(docs_dir: Path, version: str, toc_version: str | None = None) -> Path:
    """Create a 2-page corpus with toc-tree.json and INDEX.md under ``docs_dir``."""
    ue_dir = docs_dir / "en-us" / "unreal-engine"
    ue_dir.mkdir(parents=True, exist_ok=True)

    (ue_dir / "lumen-global-illumination.md").write_text(
        f"""# Lumen Global Illumination

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-global-illumination

> Application Version: {version}

Lumen is Unreal Engine's fully dynamic global illumination and reflections system.

## Translucent Reflections

Lumen supports high-quality reflections on translucent materials using front-layer reflection \
captures and hardware ray tracing.

```cpp
// Enable Lumen via console variable
r.Lumen.Reflections.Allow 1
// # Not a heading inside code fence
```

## Performance Tuning

Use `r.Lumen.ScreenProbeGather` settings to balance quality and frame rate.
""",
        encoding="utf-8",
    )

    (ue_dir / "actor-replication.md").write_text(
        f"""# Actor Replication

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/actor-replication

> Application Version: {version}

Replication synchronizes Actor state across server and clients in multiplayer games.

## UCharacterMovementComponent Replication

`UCharacterMovementComponent::TickComponent` handles client-side prediction and server \
reconciliation using `TArray<FString>` debug logs.
""",
        encoding="utf-8",
    )

    toc = {
        "application_version": toc_version or version,
        "start_path": "en-us/unreal-engine/understanding-the-basics-of-unreal-engine",
        "entries": [
            {
                "title": "Rendering",
                "slug": "rendering",
                "page_path": "en-us/unreal-engine/rendering",
                "sub_entries": [
                    {
                        "title": "Lumen Global Illumination",
                        "slug": "lumen-global-illumination",
                        "page_path": "en-us/unreal-engine/lumen-global-illumination",
                        "sub_entries": [],
                    }
                ],
            },
            {
                "title": "Networking and Multiplayer",
                "slug": "networking",
                "page_path": "en-us/unreal-engine/networking",
                "sub_entries": [
                    {
                        "title": "Actor Replication",
                        "slug": "actor-replication",
                        "page_path": "en-us/unreal-engine/actor-replication",
                        "sub_entries": [],
                    }
                ],
            },
        ],
    }
    (docs_dir / "toc-tree.json").write_text(json.dumps(toc, indent=2), encoding="utf-8")
    (docs_dir / "INDEX.md").write_text(
        f"# Unreal Engine Docs Export\n\n- Application version: `{version}`\n\n"
        "- [Lumen Global Illumination](en-us/unreal-engine/lumen-global-illumination.md)\n"
        "- [Actor Replication](en-us/unreal-engine/actor-replication.md)\n",
        encoding="utf-8",
    )
    return docs_dir


@pytest.fixture
def sample_corpus() -> Callable[..., Path]:
    return write_sample_corpus
