from __future__ import annotations

from collections.abc import Callable
from pathlib import Path
from typing import Any

from ue5_docs_mcp.guide.builder import build_guide, walk_toc


def test_walk_toc_numbers_sections() -> None:
    toc: list[dict[str, Any]] = [
        {"title": "A", "sub_entries": [{"title": "A1"}, {"title": "A2"}]},
        {"title": "B"},
    ]
    assert [(d, s) for d, s, _ in walk_toc(toc)] == [(1, "1"), (2, "1.1"), (2, "1.2"), (1, "2")]


def test_index_mode_defaults_inside_docs_dir(
    tmp_path: Path, sample_corpus: Callable[..., Path]
) -> None:
    docs = sample_corpus(tmp_path / "docs" / "5.8", "5.8")
    out = build_guide(mode="index", docs_dir=docs)
    assert out == (docs / "GUIDE_INDEX.md").resolve()
    text = out.read_text(encoding="utf-8")
    assert "Complete Guide: Index" in text
    assert "[Lumen Global Illumination](en-us/unreal-engine/lumen-global-illumination.md) ✓" in text
    assert "## 1. Rendering" in text
    assert "## 2. Networking and Multiplayer" in text


def test_book_mode_strips_metadata(tmp_path: Path, sample_corpus: Callable[..., Path]) -> None:
    docs = sample_corpus(tmp_path / "docs" / "5.8", "5.8")
    out = build_guide(mode="book", docs_dir=docs, out_path=tmp_path / "BOOK.md")
    text = out.read_text(encoding="utf-8")
    assert "### 1.1. Lumen Global Illumination" in text
    assert "front-layer reflection" in text
    assert "> Source:" not in text


def test_mkdocs_docs_dir_is_relative_to_config(
    tmp_path: Path, sample_corpus: Callable[..., Path]
) -> None:
    docs = sample_corpus(tmp_path / "docs" / "5.8", "5.8")
    out = build_guide(mode="mkdocs", docs_dir=docs, out_path=tmp_path / "mkdocs.yml")
    text = out.read_text(encoding="utf-8")
    assert "docs_dir: 'docs/5.8'" in text
    assert "- 'Lumen Global Illumination': en-us/unreal-engine/lumen-global-illumination.md" in text


def test_falls_back_to_index_md(tmp_path: Path, sample_corpus: Callable[..., Path]) -> None:
    docs = sample_corpus(tmp_path / "docs" / "5.8", "5.8")
    (docs / "toc-tree.json").unlink()
    out = build_guide(mode="index", docs_dir=docs)
    assert "Lumen Global Illumination" in out.read_text(encoding="utf-8")
