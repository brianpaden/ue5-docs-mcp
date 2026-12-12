"""Resolution of the versioned documentation root directory.

The docs root is the directory that contains one sub-directory per Unreal Engine
version, e.g. ``docs/5.7/`` and ``docs/5.8/``. It is resolved in this order:

1. An explicit ``--docs-root`` CLI value.
2. The ``UE5_DOCS_ROOT`` environment variable.
3. Walking up from the current working directory looking for a ``docs/`` folder
   that contains at least one ``<version>/`` corpus.
4. The source checkout this package was installed from (editable installs).
5. A per-user data directory (``%LOCALAPPDATA%\\ue5-docs\\docs`` on Windows).
"""

from __future__ import annotations

import os
import re
from pathlib import Path

ENV_DOCS_ROOT = "UE5_DOCS_ROOT"
APP_NAME = "ue5-docs"
DISTRIBUTION_NAME = "ue5-docs-mcp"

VERSION_DIR_RE = re.compile(r"^\d+\.\d+(?:\.\d+)?$")
_PYPROJECT_NAME_RE = re.compile(r'^\s*name\s*=\s*"([^"]+)"', re.MULTILINE)


def is_version_dir_name(name: str) -> bool:
    """Return True if ``name`` looks like a UE version folder (e.g. ``5.8``)."""
    return bool(VERSION_DIR_RE.fullmatch(name))


def _contains_version_corpus(docs_root: Path) -> bool:
    if not docs_root.is_dir():
        return False
    return any(child.is_dir() and is_version_dir_name(child.name) for child in docs_root.iterdir())


def _find_docs_root_from(start: Path) -> Path | None:
    for directory in (start, *start.parents):
        candidate = directory / "docs"
        if _contains_version_corpus(candidate):
            return candidate
    return None


def source_checkout_root() -> Path | None:
    """Return the repository root if this package runs from its source checkout."""
    # src/ue5_docs_mcp/paths.py -> parents[0]=ue5_docs_mcp, [1]=src, [2]=repo root
    repo_root = Path(__file__).resolve().parents[2]
    pyproject = repo_root / "pyproject.toml"
    if not pyproject.is_file():
        return None
    try:
        match = _PYPROJECT_NAME_RE.search(pyproject.read_text(encoding="utf-8"))
    except OSError:
        return None
    if match and match.group(1) == DISTRIBUTION_NAME:
        return repo_root
    return None


def user_data_docs_root() -> Path:
    """Return the per-user data directory used as the final fallback docs root."""
    from platformdirs import user_data_path

    return user_data_path(APP_NAME, appauthor=False) / "docs"


def resolve_docs_root(
    cli_value: Path | str | None = None,
    *,
    must_exist: bool = True,
    cwd: Path | None = None,
) -> Path:
    """Resolve the versioned docs root directory.

    Args:
        cli_value: Explicit ``--docs-root`` value; always wins when provided.
        must_exist: When False, the source checkout's ``docs/`` folder is accepted
            even if it is empty or missing (used by ``scrape`` to create it).
        cwd: Directory to start the upward search from (defaults to ``Path.cwd()``).
    """
    if cli_value:
        return Path(cli_value).expanduser().resolve()

    env_value = os.environ.get(ENV_DOCS_ROOT, "").strip()
    if env_value:
        return Path(env_value).expanduser().resolve()

    found = _find_docs_root_from((cwd or Path.cwd()).resolve())
    if found is not None:
        return found.resolve()

    checkout = source_checkout_root()
    if checkout is not None:
        checkout_docs = checkout / "docs"
        if not must_exist or _contains_version_corpus(checkout_docs):
            return checkout_docs.resolve()

    return user_data_docs_root()
