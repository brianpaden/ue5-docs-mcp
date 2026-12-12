from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

from ue5_docs_mcp import paths
from ue5_docs_mcp.paths import ENV_DOCS_ROOT, is_version_dir_name, resolve_docs_root


def test_is_version_dir_name() -> None:
    assert is_version_dir_name("5.8")
    assert is_version_dir_name("5.10.1")
    assert not is_version_dir_name("latest")
    assert not is_version_dir_name("docs-md-py-5.8")


def test_cli_value_wins_over_env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv(ENV_DOCS_ROOT, str(tmp_path / "from-env"))
    assert resolve_docs_root(tmp_path / "from-cli") == (tmp_path / "from-cli").resolve()


def test_env_wins_over_cwd_walk(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, sample_corpus: Callable[..., Path]
) -> None:
    sample_corpus(tmp_path / "project" / "docs" / "5.8", "5.8")
    monkeypatch.setenv(ENV_DOCS_ROOT, str(tmp_path / "from-env"))
    assert resolve_docs_root(cwd=tmp_path / "project") == (tmp_path / "from-env").resolve()


def test_cwd_walk_finds_ancestor_docs(tmp_path: Path, sample_corpus: Callable[..., Path]) -> None:
    sample_corpus(tmp_path / "project" / "docs" / "5.8", "5.8")
    nested = tmp_path / "project" / "Source" / "Game"
    nested.mkdir(parents=True)
    assert resolve_docs_root(cwd=nested) == (tmp_path / "project" / "docs").resolve()


def test_cwd_walk_ignores_docs_without_version_dirs(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    (tmp_path / "project" / "docs" / "guides").mkdir(parents=True)
    monkeypatch.setattr(paths, "source_checkout_root", lambda: None)
    monkeypatch.setattr(paths, "user_data_docs_root", lambda: tmp_path / "user-data" / "docs")
    assert resolve_docs_root(cwd=tmp_path / "project") == tmp_path / "user-data" / "docs"


def test_falls_back_to_source_checkout(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, sample_corpus: Callable[..., Path]
) -> None:
    checkout = tmp_path / "checkout"
    sample_corpus(checkout / "docs" / "5.8", "5.8")
    monkeypatch.setattr(paths, "source_checkout_root", lambda: checkout)
    empty_cwd = tmp_path / "elsewhere"
    empty_cwd.mkdir()
    assert resolve_docs_root(cwd=empty_cwd) == (checkout / "docs").resolve()


def test_source_checkout_without_corpus_needs_must_exist_false(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    checkout = tmp_path / "checkout"
    checkout.mkdir()
    monkeypatch.setattr(paths, "source_checkout_root", lambda: checkout)
    monkeypatch.setattr(paths, "user_data_docs_root", lambda: tmp_path / "user-data" / "docs")
    empty_cwd = tmp_path / "elsewhere"
    empty_cwd.mkdir()

    assert resolve_docs_root(cwd=empty_cwd) == tmp_path / "user-data" / "docs"
    assert resolve_docs_root(cwd=empty_cwd, must_exist=False) == (checkout / "docs").resolve()


def test_user_data_dir_is_last_resort(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(paths, "source_checkout_root", lambda: None)
    empty_cwd = tmp_path / "elsewhere"
    empty_cwd.mkdir()
    result = resolve_docs_root(cwd=empty_cwd)
    assert result == paths.user_data_docs_root()
    assert result.parts[-2:] == ("ue5-docs", "docs")


def test_source_checkout_root_detects_this_repo() -> None:
    root = paths.source_checkout_root()
    assert root is not None
    assert (root / "src" / "ue5_docs_mcp" / "paths.py").is_file()
