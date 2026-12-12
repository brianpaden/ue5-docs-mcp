from __future__ import annotations

from collections.abc import Callable, Iterator
from pathlib import Path

import pytest

from conftest import FakeEmbedder
from ue5_docs_mcp.rag.indexer import build_index_for_dir
from ue5_docs_mcp.server import app


@pytest.fixture
def two_versions(
    tmp_path: Path, sample_corpus: Callable[..., Path], fake_embedder: FakeEmbedder
) -> Iterator[Path]:
    """docs/5.7 (not indexed, toc mislabeled 5.8) + docs/5.8 (indexed)."""
    root = tmp_path / "docs"
    sample_corpus(root / "5.7", "5.7", toc_version="5.8")
    build_index_for_dir(sample_corpus(root / "5.8", "5.8"))
    app.configure(docs_root=root)
    yield root
    app.STATE.close()


def test_list_versions(two_versions: Path) -> None:
    out = app.list_versions()
    assert "**UE 5.8** *(default)*" in out
    assert "RAG indexed" in out
    assert "**UE 5.7**" in out
    assert "Not indexed - run `uv run ue5-docs index --version 5.7`" in out


def test_search_docs_hybrid_and_fallback(two_versions: Path) -> None:
    out_58 = app.search_docs("translucent reflections")
    assert "UE 5.8 Search Results" in out_58
    assert "Lumen Global Illumination (`lumen-global-illumination`)" in out_58

    out_57 = app.search_docs("Lumen", version="5.7")
    assert "lumen-global-illumination" in out_57
    assert "fallback" in out_57
    assert "uv run ue5-docs index --version 5.7" in out_57

    assert "not found" in app.search_docs("x", version="9.9")
    assert "non-empty" in app.search_docs("   ")


def test_get_doc_sections_and_pagination(two_versions: Path) -> None:
    sec = app.get_doc("lumen-global-illumination", section="Translucent Reflections")
    assert "front-layer reflection" in sec
    assert "Performance Tuning" not in sec

    missing = app.get_doc("lumen-global-illumination", section="Nonexistent")
    assert "Available headings:" in missing
    assert "Translucent Reflections" in missing

    page = app.get_doc("lumen-global-illumination", max_chars=500)
    assert "characters remaining" in page
    assert "offset=500" in page

    assert "past the end" in app.get_doc("actor-replication", offset=10**6)
    assert "Page not found" in app.get_doc("does-not-exist")


def test_list_sections(two_versions: Path) -> None:
    top = app.list_sections()
    assert "Rendering" in top
    assert "Networking and Multiplayer" in top

    sub = app.list_sections(parent="Rendering")
    assert "Lumen Global Illumination" in sub

    assert "not found" in app.list_sections(parent="Nope")


def test_no_versions_message(tmp_path: Path) -> None:
    app.configure(docs_root=tmp_path / "empty")
    try:
        assert "No local Unreal Engine documentation versions found" in app.list_versions()
        assert "No Unreal Engine documentation directories" in app.search_docs("x")
    finally:
        app.STATE.close()


async def _list_tool_names() -> list[str]:
    tools = await app.mcp.list_tools()
    return sorted(t.name for t in tools)


def test_registered_mcp_tools() -> None:
    import anyio

    assert anyio.run(_list_tool_names) == [
        "get_doc",
        "list_sections",
        "list_versions",
        "search_docs",
    ]
