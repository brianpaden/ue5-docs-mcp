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


def test_compare_doc_versions(two_versions: Path) -> None:
    # Identical content across 5.7 and 5.8 (ignoring metadata lines)
    same = app.compare_doc_versions("lumen-global-illumination", "5.7", "5.8")
    assert "No content differences" in same

    # Modify 5.8 page and verify diff
    page_58 = two_versions / "5.8" / "en-us" / "unreal-engine" / "lumen-global-illumination.md"
    page_58.write_text(
        page_58.read_text(encoding="utf-8") + "\n## New in 5.8\n\nFaster Lumen GI.\n",
        encoding="utf-8",
    )
    diff_out = app.compare_doc_versions("lumen-global-illumination", "5.7", "5.8")
    assert "+## New in 5.8" in diff_out
    assert "+Faster Lumen GI." in diff_out

    # Page added only in 5.8
    added = two_versions / "5.8" / "en-us" / "unreal-engine" / "new-58-feature.md"
    added.write_text("# New 5.8 Feature\n\nDetails.\n", encoding="utf-8")
    added_out = app.compare_doc_versions("new-58-feature", "5.7", "5.8")
    assert "new in UE 5.8" in added_out

    # Missing in both
    assert "not found" in app.compare_doc_versions("totally-missing", "5.7", "5.8")
    # Missing version
    assert "not found" in app.compare_doc_versions("lumen-global-illumination", "5.7", "9.9")


def test_registered_mcp_tools_resources_and_prompts(two_versions: Path) -> None:
    import anyio

    async def inspect_server() -> tuple[list[str], list[bool], list[str], list[str], list[str]]:
        tools = await app.mcp.list_tools()
        resources = await app.mcp.list_resources()
        templates = await app.mcp.list_resource_templates()
        prompts = await app.mcp.list_prompts()
        return (
            sorted(t.name for t in tools),
            [bool(t.annotations and t.annotations.read_only_hint) for t in tools],
            [str(r.uri) for r in resources],
            sorted(t.uri_template for t in templates),
            sorted(p.name for p in prompts),
        )

    tool_names, read_only_flags, res_uris, tmpl_uris, prompt_names = anyio.run(inspect_server)
    assert tool_names == [
        "compare_doc_versions",
        "get_doc",
        "list_sections",
        "list_versions",
        "search_docs",
    ]
    assert all(read_only_flags)
    assert "ue5://versions" in res_uris
    assert tmpl_uris == ["ue5://docs/{version}/{slug}", "ue5://toc/{version}"]
    assert prompt_names == ["compare_ue_versions", "explain_ue_topic", "ue_cpp_api_lookup"]

    assert "**UE 5.8**" in app.resource_versions()
    assert "Rendering" in app.resource_toc("5.8")
    assert "Lumen Global Illumination" in app.resource_doc("5.8", "lumen-global-illumination")
    assert "explain" in app.explain_ue_topic("Lumen", version="5.8").lower()
    assert "compare_doc_versions" in app.compare_ue_versions("Lumen", "5.7", "5.8")
    assert "mode='keyword'" in app.ue_cpp_api_lookup("AActor")
