from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

from ue5_docs_mcp import __version__, cli
from ue5_docs_mcp.scraper import deps


def test_version_flag(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        cli.main(["--version"])
    assert exc.value.code == 0
    assert __version__ in capsys.readouterr().out
    assert __version__ != "0.0.0+unknown"


def test_no_command_prints_help(capsys: pytest.CaptureFixture[str]) -> None:
    assert cli.main([]) == 1
    assert "serve" in capsys.readouterr().out


@pytest.mark.parametrize(
    "command", ["serve", "index", "scrape", "guide", "render", "audit", "eval", "versions"]
)
def test_subcommand_help(command: str, capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        cli.main([command, "--help"])
    assert exc.value.code == 0
    assert "--docs-root" in capsys.readouterr().out


def test_versions_command_with_docs_root_after_subcommand(
    tmp_path: Path, sample_corpus: Callable[..., Path], capsys: pytest.CaptureFixture[str]
) -> None:
    sample_corpus(tmp_path / "docs" / "5.8", "5.8")
    assert cli.main(["versions", "--docs-root", str(tmp_path / "docs")]) == 0
    assert "**UE 5.8** *(default)*" in capsys.readouterr().out


def test_docs_root_before_subcommand(
    tmp_path: Path, sample_corpus: Callable[..., Path], capsys: pytest.CaptureFixture[str]
) -> None:
    sample_corpus(tmp_path / "docs" / "5.7", "5.7")
    assert cli.main(["--docs-root", str(tmp_path / "docs"), "versions"]) == 0
    assert "**UE 5.7** *(default)*" in capsys.readouterr().out


def test_scrape_without_extra_gives_friendly_error(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(deps, "missing_scrape_modules", lambda: ["cloudscraper"])
    assert cli.main(["scrape", "--application-version", "5.8"]) == 2
    err = capsys.readouterr().err
    assert "uv sync --extra scrape" in err
    assert "cloudscraper" in err


def test_index_unknown_version_errors(
    tmp_path: Path, sample_corpus: Callable[..., Path], capsys: pytest.CaptureFixture[str]
) -> None:
    sample_corpus(tmp_path / "docs" / "5.8", "5.8")
    assert cli.main(["--docs-root", str(tmp_path / "docs"), "index", "--version", "9.9"]) == 1
    assert "Available: 5.8" in capsys.readouterr().err


def test_guide_command_writes_index(
    tmp_path: Path, sample_corpus: Callable[..., Path], capsys: pytest.CaptureFixture[str]
) -> None:
    docs = sample_corpus(tmp_path / "docs" / "5.8", "5.8")
    assert cli.main(["--docs-root", str(tmp_path / "docs"), "guide", "--version", "5.8"]) == 0
    assert (docs / "GUIDE_INDEX.md").is_file()
