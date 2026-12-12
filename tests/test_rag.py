from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

from conftest import FakeEmbedder
from ue5_docs_mcp.rag.indexer import build_index_for_dir
from ue5_docs_mcp.rag.store import RagStore, build_fts_query


def test_build_fts_query_quotes_tokens() -> None:
    assert build_fts_query("UCharacter::Tick NOT x") == '"UCharacter" AND "Tick" AND "NOT" AND "x"'
    assert build_fts_query("a b", "OR") == '"a" OR "b"'
    assert build_fts_query("!!!") == ""


def test_incremental_indexing(
    tmp_path: Path, sample_corpus: Callable[..., Path], fake_embedder: FakeEmbedder
) -> None:
    docs = sample_corpus(tmp_path / "docs" / "5.8", "5.8")

    first = build_index_for_dir(docs)
    assert first.documents == 2
    assert first.indexed_now == 2
    assert first.chunks >= 3
    assert first.ue_version == "5.8"

    second = build_index_for_dir(docs)
    assert second.indexed_now == 0
    assert second.skipped == 2

    page = docs / "en-us" / "unreal-engine" / "actor-replication.md"
    page.write_text(page.read_text(encoding="utf-8") + "\nExtra content.\n", encoding="utf-8")
    (docs / "en-us" / "unreal-engine" / "lumen-global-illumination.md").unlink()

    third = build_index_for_dir(docs)
    assert third.indexed_now == 1
    assert third.removed == 1
    assert third.documents == 1


def test_wal_is_checkpointed(
    tmp_path: Path, sample_corpus: Callable[..., Path], fake_embedder: FakeEmbedder
) -> None:
    docs = sample_corpus(tmp_path / "docs" / "5.8", "5.8")
    result = build_index_for_dir(docs)
    wal = Path(f"{result.db_path}-wal")
    assert not wal.exists() or wal.stat().st_size == 0


def test_hybrid_keyword_and_section_search(
    tmp_path: Path, sample_corpus: Callable[..., Path], fake_embedder: FakeEmbedder
) -> None:
    docs = sample_corpus(tmp_path / "docs" / "5.8", "5.8")
    build_index_for_dir(docs)

    store = RagStore(docs / "rag-index.db")
    try:
        hits = store.search("Lumen translucent reflections", mode="hybrid")
        assert hits
        assert hits[0].slug == "lumen-global-illumination"
        assert hits[0].title == "Lumen Global Illumination"
        assert "Rendering" in hits[0].breadcrumb

        cpp_hits = store.search(
            "UCharacterMovementComponent::TickComponent TArray<FString>", mode="keyword"
        )
        assert cpp_hits
        assert cpp_hits[0].slug == "actor-replication"

        semantic = store.search("Lumen reflections", mode="semantic")
        assert all(h.match_type == "semantic" for h in semantic)

        filtered = store.search("Lumen", section="Networking", mode="hybrid")
        assert all("lumen" not in h.slug for h in filtered)

        stats = store.stats()
        assert stats["documents"] == 2
        assert stats["ue_version"] == "5.8"
    finally:
        store.close()
