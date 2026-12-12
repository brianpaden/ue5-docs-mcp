"""Version discovery for Unreal Engine documentation corpora.

Canonical storage layout::

    <docs_root>/<version>/
        en-us/unreal-engine/*.md
        toc-tree.json
        INDEX.md
        rag-index.db

For folders under the docs root whose name is a version (``5.8``), the folder
name is authoritative. Metadata files (``toc-tree.json`` / ``INDEX.md``) are only
consulted for explicitly provided directories whose name is not a version.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

from ue5_docs_mcp.paths import is_version_dir_name

_VERSION_RE = re.compile(r"(\d+\.\d+(?:\.\d+)?)")
_INDEX_VERSION_RE = re.compile(r"Application version[:`\s]+([0-9.]+)", re.IGNORECASE)


@dataclass(frozen=True)
class VersionInfo:
    version: str
    docs_dir: Path

    @property
    def ue_dir(self) -> Path:
        return self.docs_dir / "en-us" / "unreal-engine"

    @property
    def index_file(self) -> Path:
        return self.docs_dir / "INDEX.md"

    @property
    def toc_file(self) -> Path:
        return self.docs_dir / "toc-tree.json"

    @property
    def rag_db(self) -> Path:
        return self.docs_dir / "rag-index.db"

    @property
    def has_rag_index(self) -> bool:
        return self.rag_db.is_file() and self.rag_db.stat().st_size > 0

    def page_count(self) -> int:
        if not self.ue_dir.is_dir():
            return 0
        return sum(1 for _ in self.ue_dir.glob("*.md"))


def version_sort_key(version: str) -> tuple[int, ...]:
    """Convert a version string like ``5.8`` into a sortable tuple of ints."""
    parts: list[int] = []
    for token in version.split("."):
        try:
            parts.append(int(token))
        except ValueError:
            parts.append(-1)
    return tuple(parts)


def is_valid_docs_dir(path: Path) -> bool:
    """Return True if ``path`` looks like a scraped Unreal Engine docs directory."""
    if not path.is_dir():
        return False
    return (
        (path / "en-us" / "unreal-engine").is_dir()
        or (path / "toc-tree.json").is_file()
        or (path / "INDEX.md").is_file()
        or (path / "rag-index.db").is_file()
    )


def _version_from_metadata(path: Path) -> str | None:
    toc_file = path / "toc-tree.json"
    if toc_file.is_file():
        try:
            data = json.loads(toc_file.read_text(encoding="utf-8"))
            ver = str(data.get("application_version") or "").strip()
            if ver:
                return ver
        except (OSError, ValueError):
            pass

    index_file = path / "INDEX.md"
    if index_file.is_file():
        try:
            with index_file.open("r", encoding="utf-8") as f:
                for _ in range(15):
                    line = f.readline()
                    if not line:
                        break
                    m = _INDEX_VERSION_RE.search(line)
                    if m:
                        return m.group(1).strip()
        except OSError:
            pass
    return None


def detect_version_for_dir(path: Path) -> str:
    """Detect the UE version for a docs directory.

    Order: version-shaped folder name → ``toc-tree.json`` → ``INDEX.md`` →
    version substring in the folder name → ``"default"``.
    """
    if is_version_dir_name(path.name):
        return path.name

    from_meta = _version_from_metadata(path)
    if from_meta:
        return from_meta

    m = _VERSION_RE.search(path.name)
    if m:
        return m.group(1)

    return "default"


def discover_versions(
    docs_root: Path,
    explicit_docs_dir: Path | None = None,
) -> dict[str, VersionInfo]:
    """Discover available UE doc versions under ``docs_root``.

    An ``explicit_docs_dir`` is always registered (and overrides a discovered
    corpus with the same version).
    """
    versions: dict[str, VersionInfo] = {}

    root = docs_root.resolve()
    if root.is_dir():
        for child in sorted(root.iterdir()):
            if child.is_dir() and is_version_dir_name(child.name) and is_valid_docs_dir(child):
                versions[child.name] = VersionInfo(version=child.name, docs_dir=child.resolve())

    if explicit_docs_dir is not None:
        resolved = explicit_docs_dir.resolve()
        ver = detect_version_for_dir(resolved)
        versions[ver] = VersionInfo(version=ver, docs_dir=resolved)

    return versions


def select_default_version(
    versions: dict[str, VersionInfo],
    preferred: str | None = None,
) -> str | None:
    """Return ``preferred`` if present, else the highest semantic version."""
    if not versions:
        return None
    if preferred and preferred in versions:
        return preferred
    return max(versions.keys(), key=version_sort_key)
