"""Version discovery and corpus path resolution for Unreal Engine docs.

Canonical storage layout:
    <repo_root>/docs/<version>/
        en-us/unreal-engine/*.md
        toc-tree.json
        INDEX.md
        rag-index.db

Backwards-compatible fallback discovery also recognizes legacy folders:
    <repo_root>/docs-md-py/
    <repo_root>/docs-md-py-<version>/
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple


_VERSION_RE = re.compile(r"(\d+\.\d+(?:\.\d+)?)")
_INDEX_VERSION_RE = re.compile(r"Application version[:`\s]+([0-9.]+)", re.IGNORECASE)


@dataclass(frozen=True)
class VersionInfo:
    version: str
    docs_dir: Path
    is_canonical: bool = True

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
        return self.rag_db.exists() and self.rag_db.stat().st_size > 0

    def page_count(self) -> int:
        if not self.ue_dir.exists():
            return 0
        return sum(1 for _ in self.ue_dir.glob("*.md"))


def version_sort_key(version: str) -> Tuple[int, ...]:
    """Convert a version string like '5.8' into a sortable tuple of ints."""
    parts: List[int] = []
    for token in version.split("."):
        try:
            parts.append(int(token))
        except ValueError:
            parts.append(-1)
    return tuple(parts)


def is_valid_docs_dir(path: Path) -> bool:
    """Return True if path looks like a scraped Unreal Engine docs directory."""
    if not path.is_dir():
        return False
    return (
        (path / "en-us" / "unreal-engine").is_dir()
        or (path / "toc-tree.json").is_file()
        or (path / "INDEX.md").is_file()
        or (path / "rag-index.db").is_file()
    )


def detect_version_from_dir(path: Path) -> str:
    """Detect the UE version string from toc-tree.json, INDEX.md, or folder name."""
    toc_file = path / "toc-tree.json"
    if toc_file.is_file():
        try:
            data = json.loads(toc_file.read_text(encoding="utf-8"))
            ver = str(data.get("application_version") or "").strip()
            if ver:
                return ver
        except Exception:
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
        except Exception:
            pass

    m = _VERSION_RE.search(path.name)
    if m:
        return m.group(1)

    return "default"


def discover_versions(
    repo_root: Path,
    docs_root: Optional[Path] = None,
    explicit_docs_dir: Optional[Path] = None,
) -> Dict[str, VersionInfo]:
    """Discover available UE doc versions.

    Canonical `docs/<version>/` directories take precedence over legacy
    `docs-md-py` / `docs-md-py-<version>` directories.
    """
    versions: Dict[str, VersionInfo] = {}

    canonical_root = (docs_root or (repo_root / "docs")).resolve()
    if canonical_root.is_dir():
        for child in sorted(canonical_root.iterdir()):
            if is_valid_docs_dir(child):
                ver = detect_version_from_dir(child)
                versions[ver] = VersionInfo(
                    version=ver,
                    docs_dir=child.resolve(),
                    is_canonical=True,
                )

    # Legacy fallback: docs-md-py and docs-md-py-*
    legacy_candidates: List[Path] = []
    legacy_default = repo_root / "docs-md-py"
    if legacy_default.is_dir():
        legacy_candidates.append(legacy_default)
    for child in sorted(repo_root.glob("docs-md-py-*")):
        if child.is_dir():
            legacy_candidates.append(child)

    for candidate in legacy_candidates:
        if is_valid_docs_dir(candidate):
            ver = detect_version_from_dir(candidate)
            if ver not in versions:
                versions[ver] = VersionInfo(
                    version=ver,
                    docs_dir=candidate.resolve(),
                    is_canonical=False,
                )

    if explicit_docs_dir is not None:
        resolved = explicit_docs_dir.resolve()
        ver = detect_version_from_dir(resolved)
        versions[ver] = VersionInfo(
            version=ver,
            docs_dir=resolved,
            is_canonical=(resolved.parent == canonical_root),
        )

    return versions


def select_default_version(
    versions: Dict[str, VersionInfo],
    preferred: Optional[str] = None,
) -> Optional[str]:
    """Return preferred version if present, else the highest semantic version."""
    if not versions:
        return None
    if preferred and preferred in versions:
        return preferred
    return max(versions.keys(), key=version_sort_key)
