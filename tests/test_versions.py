from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

from ue5_docs_mcp.versions import (
    detect_version_for_dir,
    discover_versions,
    select_default_version,
    version_sort_key,
)


def test_discovers_version_folders_and_defaults_to_highest(
    tmp_path: Path, sample_corpus: Callable[..., Path]
) -> None:
    sample_corpus(tmp_path / "docs" / "5.7", "5.7")
    sample_corpus(tmp_path / "docs" / "5.8", "5.8")
    sample_corpus(tmp_path / "docs" / "5.10", "5.10")

    versions = discover_versions(tmp_path / "docs")
    assert set(versions) == {"5.7", "5.8", "5.10"}
    assert select_default_version(versions) == "5.10"
    assert select_default_version(versions, preferred="5.7") == "5.7"
    assert select_default_version(versions, preferred="9.9") == "5.10"


def test_folder_name_wins_over_toc_metadata(
    tmp_path: Path, sample_corpus: Callable[..., Path]
) -> None:
    """Regression: docs/5.7 whose toc-tree.json says 5.8 must not shadow docs/5.8."""
    sample_corpus(tmp_path / "docs" / "5.7", "5.7", toc_version="5.8")
    sample_corpus(tmp_path / "docs" / "5.8", "5.8")

    versions = discover_versions(tmp_path / "docs")
    assert set(versions) == {"5.7", "5.8"}
    assert versions["5.7"].docs_dir.name == "5.7"
    assert versions["5.8"].docs_dir.name == "5.8"


def test_non_version_folders_are_ignored(
    tmp_path: Path, sample_corpus: Callable[..., Path]
) -> None:
    sample_corpus(tmp_path / "docs" / "5.8", "5.8")
    sample_corpus(tmp_path / "docs" / "scratch", "5.9")
    assert set(discover_versions(tmp_path / "docs")) == {"5.8"}


def test_explicit_docs_dir_uses_metadata(
    tmp_path: Path, sample_corpus: Callable[..., Path]
) -> None:
    custom = sample_corpus(tmp_path / "my-corpus", "5.9")
    versions = discover_versions(tmp_path / "missing-root", explicit_docs_dir=custom)
    assert set(versions) == {"5.9"}
    assert detect_version_for_dir(custom) == "5.9"


def test_missing_root_returns_empty(tmp_path: Path) -> None:
    assert discover_versions(tmp_path / "nope") == {}
    assert select_default_version({}) is None


def test_version_sort_key() -> None:
    assert sorted(["5.10", "5.8", "5.7.1"], key=version_sort_key) == ["5.7.1", "5.8", "5.10"]
