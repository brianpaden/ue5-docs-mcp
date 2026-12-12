"""Unit and integration tests for version discovery, chunker, SQLite-vec RAG, and MCP tools."""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
from typing import Iterable, List
from unittest.mock import patch

import numpy as np
import pytest

from mcp_server import indexer, rag, server
from mcp_server.chunker import chunk_markdown, extract_headings, extract_section, parse_doc_metadata
from mcp_server.versions import discover_versions, select_default_version


class _FakeEmbedder:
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

    def passage_embed(self, texts: Iterable[str], batch_size: int = 64) -> Iterable[np.ndarray]:
        for t in texts:
            yield self._embed_one(t)

    def query_embed(self, query: str) -> Iterable[np.ndarray]:
        yield self._embed_one(query)


def _create_sample_corpus(docs_dir: Path, version: str) -> None:
    ue_dir = docs_dir / "en-us" / "unreal-engine"
    ue_dir.mkdir(parents=True, exist_ok=True)

    (ue_dir / "lumen-global-illumination.md").write_text(
        f"""# Lumen Global Illumination

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-global-illumination

> Application Version: {version}

Lumen is Unreal Engine's fully dynamic global illumination and reflections system.

## Translucent Reflections

Lumen supports high-quality reflections on translucent materials using front-layer reflection captures and hardware ray tracing.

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

`UCharacterMovementComponent::TickComponent` handles client-side prediction and server reconciliation using `TArray<FString>` debug logs.
""",
        encoding="utf-8",
    )

    toc = {
        "application_version": version,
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


def test_version_discovery_and_canonical_precedence(tmp_path: Path) -> None:
    _create_sample_corpus(tmp_path / "docs" / "5.7", "5.7")
    _create_sample_corpus(tmp_path / "docs" / "5.8", "5.8")
    _create_sample_corpus(tmp_path / "docs-md-py", "5.7")  # legacy duplicate of 5.7
    _create_sample_corpus(tmp_path / "docs-md-py-5.9", "5.9")  # legacy 5.9

    versions = discover_versions(repo_root=tmp_path)
    assert set(versions.keys()) == {"5.7", "5.8", "5.9"}
    assert versions["5.7"].is_canonical is True
    assert versions["5.7"].docs_dir == (tmp_path / "docs" / "5.7").resolve()
    assert versions["5.9"].is_canonical is False
    assert select_default_version(versions) == "5.9"
    assert select_default_version(versions, preferred="5.8") == "5.8"


def test_chunker_respects_headings_and_code_fences() -> None:
    md = """# Title

> Source: https://example.com/doc
> Application Version: 5.8

Intro paragraph.

## Section A

```cpp
// ## Fake Heading Inside Fence
void Foo() {}
```

## Section B

Details for B.
"""
    meta = parse_doc_metadata(md, fallback_title="fallback-slug")
    assert meta.title == "Title"
    assert meta.app_version == "5.8"

    headings = extract_headings(md)
    assert headings == [(1, "Title"), (2, "Section A"), (2, "Section B")]

    chunks = chunk_markdown(md, max_chars=1600)
    paths = [c.heading_path for c in chunks]
    assert "Title > Section A" in paths
    assert "Title > Section B" in paths
    assert all("Fake Heading" not in p for p in paths)

    sec = extract_section(md, "section b")
    assert sec is not None
    assert "Details for B." in sec


def test_indexer_incremental_and_hybrid_rag_search(tmp_path: Path) -> None:
    docs_58 = tmp_path / "docs" / "5.8"
    _create_sample_corpus(docs_58, "5.8")
    fake = _FakeEmbedder()

    with patch.object(indexer, "get_embedder", return_value=fake), patch.object(
        rag, "get_embedder", return_value=fake
    ):
        res1 = indexer.build_index_for_dir(docs_58)
        assert res1["documents"] == 2
        assert res1["indexed_now"] == 2
        assert res1["chunks"] >= 3

        # Re-run without changes: should skip everything
        res2 = indexer.build_index_for_dir(docs_58)
        assert res2["indexed_now"] == 0
        assert res2["skipped"] == 2

        # Query with hybrid, semantic, keyword, section filter, and C++ syntax
        store = rag.RagStore(docs_58 / "rag-index.db")
        try:
            hits = store.search("Lumen translucent reflections", mode="hybrid")
            assert hits
            assert hits[0].slug == "lumen-global-illumination"
            assert "Rendering" in hits[0].breadcrumb

            cpp_hits = store.search("UCharacterMovementComponent::TickComponent TArray<FString>", mode="keyword")
            assert cpp_hits
            assert cpp_hits[0].slug == "actor-replication"

            filtered = store.search("Lumen", section="Networking", mode="hybrid")
            assert all("lumen" not in h.slug for h in filtered)
        finally:
            store.close()


def test_mcp_server_tools_end_to_end(tmp_path: Path) -> None:
    docs_57 = tmp_path / "docs" / "5.7"
    docs_58 = tmp_path / "docs" / "5.8"
    _create_sample_corpus(docs_57, "5.7")
    _create_sample_corpus(docs_58, "5.8")
    fake = _FakeEmbedder()

    with patch.object(indexer, "get_embedder", return_value=fake), patch.object(
        rag, "get_embedder", return_value=fake
    ):
        # Index only 5.8, leave 5.7 unindexed to test graceful fallback
        indexer.build_index_for_dir(docs_58)

        server.configure_server(repo_root=tmp_path)

        versions_out = server.list_versions()
        assert "UE 5.8" in versions_out
        assert "*(default)*" in versions_out
        assert "RAG indexed" in versions_out
        assert "UE 5.7" in versions_out
        assert "Not indexed" in versions_out

        # Hybrid RAG search on default (5.8)
        search_58 = server.search_docs("translucent reflections")
        assert "lumen-global-illumination" in search_58
        assert "UE 5.8 Search Results" in search_58

        # Fallback title search on unindexed 5.7
        search_57 = server.search_docs("Lumen", version="5.7")
        assert "lumen-global-illumination" in search_57
        assert "fallback" in search_57

        # get_doc section jump & missing section headings hint
        sec_out = server.get_doc("lumen-global-illumination", section="Translucent Reflections")
        assert "front-layer reflection captures" in sec_out
        assert "Performance Tuning" not in sec_out

        missing_sec = server.get_doc("lumen-global-illumination", section="Nonexistent")
        assert "Available headings:" in missing_sec
        assert "Translucent Reflections" in missing_sec

        # list_sections powered by toc-tree.json
        toc_top = server.list_sections()
        assert "Rendering" in toc_top
        assert "Networking and Multiplayer" in toc_top

        toc_sub = server.list_sections(parent="Rendering")
        assert "Lumen Global Illumination" in toc_sub
