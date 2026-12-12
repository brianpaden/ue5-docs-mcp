"""Runtime state for the MCP server: discovered versions and per-version caches."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from ue5_docs_mcp.paths import resolve_docs_root
from ue5_docs_mcp.rag.store import RagStore
from ue5_docs_mcp.versions import (
    VersionInfo,
    discover_versions,
    select_default_version,
    version_sort_key,
)

_INDEX_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+\.md)\)")


class ServerState:
    """Holds discovered UE doc versions plus lazily loaded per-version resources."""

    def __init__(self) -> None:
        self.docs_root: Path | None = None
        self.versions: dict[str, VersionInfo] = {}
        self.default_version: str | None = None
        self._configured = False
        self._rag_stores: dict[str, RagStore] = {}
        self._index_cache: dict[str, list[tuple[str, str]]] = {}
        self._toc_cache: dict[str, list[dict[str, Any]]] = {}

    # -- lifecycle ---------------------------------------------------------

    def configure(
        self,
        *,
        docs_root: Path | None = None,
        explicit_docs_dir: Path | None = None,
        default_version: str | None = None,
    ) -> None:
        """(Re)discover versions and reset caches."""
        self.close()
        self.docs_root = resolve_docs_root(docs_root)
        self.versions = discover_versions(self.docs_root, explicit_docs_dir=explicit_docs_dir)

        preferred = default_version
        if not preferred and explicit_docs_dir is not None:
            resolved = explicit_docs_dir.resolve()
            preferred = next(
                (ver for ver, info in self.versions.items() if info.docs_dir == resolved), None
            )
        self.default_version = select_default_version(self.versions, preferred=preferred)
        self._configured = True

    def ensure_configured(self) -> None:
        if not self._configured:
            self.configure()

    def close(self) -> None:
        for store in self._rag_stores.values():
            store.close()
        self._rag_stores.clear()
        self._index_cache.clear()
        self._toc_cache.clear()

    # -- lookups -------------------------------------------------------------

    def sorted_versions(self) -> list[str]:
        return sorted(self.versions, key=version_sort_key, reverse=True)

    def resolve_version(self, version: str = "") -> tuple[VersionInfo | None, str | None]:
        """Return ``(info, None)`` or ``(None, error_message)``."""
        self.ensure_configured()
        if not self.versions:
            return None, (
                "No Unreal Engine documentation directories were found.\n"
                f"Docs root: {self.docs_root}\n"
                "Expected layout: <docs-root>/<version>/ (e.g. docs/5.8/). "
                "Set --docs-root or the UE5_DOCS_ROOT environment variable."
            )
        target = version.strip() or self.default_version or ""
        if target not in self.versions:
            return None, (
                f"Documentation version '{target}' not found.\n"
                f"Available versions: {', '.join(self.sorted_versions())}\n"
                "Use list_versions() to inspect available documentation corpora."
            )
        return self.versions[target], None

    def rag_store(self, info: VersionInfo) -> RagStore | None:
        if not info.has_rag_index:
            return None
        if info.version not in self._rag_stores:
            self._rag_stores[info.version] = RagStore(info.rag_db)
        return self._rag_stores[info.version]

    def index_entries(self, info: VersionInfo) -> list[tuple[str, str]]:
        """Parse ``INDEX.md`` into ``(title, slug)`` pairs (fallback when no RAG index)."""
        if info.version not in self._index_cache:
            entries: list[tuple[str, str]] = []
            if info.index_file.is_file():
                for line in info.index_file.read_text(encoding="utf-8").splitlines():
                    entries.extend(
                        (title, Path(rel).stem) for title, rel in _INDEX_LINK_RE.findall(line)
                    )
            self._index_cache[info.version] = entries
        return self._index_cache[info.version]

    def toc(self, info: VersionInfo) -> list[dict[str, Any]]:
        if info.version not in self._toc_cache:
            entries: list[dict[str, Any]] = []
            if info.toc_file.is_file():
                try:
                    data = json.loads(info.toc_file.read_text(encoding="utf-8"))
                    entries = list(data.get("entries") or [])
                except (OSError, ValueError):
                    entries = []
            self._toc_cache[info.version] = entries
        return self._toc_cache[info.version]

    @staticmethod
    def find_doc(info: VersionInfo, slug: str) -> Path | None:
        ue = info.ue_dir
        if not ue.is_dir():
            return None

        exact = ue / f"{slug}.md"
        if exact.is_file():
            return exact

        slug_lower = slug.lower()
        for candidate in ue.glob("*.md"):
            if candidate.stem.lower() == slug_lower:
                return candidate

        matches = sorted(ue.glob(f"*{slug}*.md"))
        return matches[0] if matches else None
