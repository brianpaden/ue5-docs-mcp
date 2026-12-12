#!/usr/bin/env python3
"""
Hybrid RAG + MCP server exposing versioned Unreal Engine documentation to LLMs.

Tools:
  search_docs   — hybrid (FTS5 BM25 + sqlite-vec semantic) chunk search
  get_doc       — retrieve a page, specific heading section, or paginated slice
  list_sections — browse the real toc-tree.json hierarchy
  list_versions — list available local Unreal Engine doc versions & index status

Usage:
  uv run python -m mcp_server.server
  uv run python -m mcp_server.server --default-version 5.8
  uv run python -m mcp_server.server --docs-dir ./docs/5.8
  uv run python -m mcp_server.server --transport streamable-http --port 8080
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

try:
    from mcp.server.mcpserver import MCPServer  # mcp >= 2.0
    _MCP_V2 = True
except ImportError:
    try:
        from mcp.server.fastmcp import FastMCP as MCPServer  # mcp 1.x
        _MCP_V2 = False
    except ImportError:
        sys.exit(
            "The 'mcp' package is required.\n"
            "Install it with:  uv sync  or  pip install -e ."
        )

from mcp_server.chunker import extract_headings, extract_section
from mcp_server.rag import RagStore
from mcp_server.versions import (
    VersionInfo,
    discover_versions,
    select_default_version,
    version_sort_key,
)


# ---------------------------------------------------------------------------
# Runtime configuration & caches
# ---------------------------------------------------------------------------

REPO_ROOT = Path(__file__).resolve().parent.parent

_VERSIONS: Dict[str, VersionInfo] = {}
_DEFAULT_VERSION: Optional[str] = None
_RAG_STORES: Dict[str, RagStore] = {}
_INDEX_CACHE: Dict[str, List[Tuple[str, str]]] = {}
_TOC_CACHE: Dict[str, List[Dict[str, Any]]] = {}


def configure_server(
    *,
    repo_root: Path = REPO_ROOT,
    docs_root: Optional[Path] = None,
    explicit_docs_dir: Optional[Path] = None,
    default_version: Optional[str] = None,
) -> None:
    """Discover local doc versions and initialize server state."""
    global _VERSIONS, _DEFAULT_VERSION

    # Close any previously open RAG stores
    for store in _RAG_STORES.values():
        try:
            store.close()
        except Exception:
            pass
    _RAG_STORES.clear()
    _INDEX_CACHE.clear()
    _TOC_CACHE.clear()

    _VERSIONS = discover_versions(
        repo_root=repo_root,
        docs_root=docs_root,
        explicit_docs_dir=explicit_docs_dir,
    )

    preferred = default_version
    if not preferred and explicit_docs_dir is not None:
        resolved = explicit_docs_dir.resolve()
        for ver, info in _VERSIONS.items():
            if info.docs_dir == resolved:
                preferred = ver
                break

    _DEFAULT_VERSION = select_default_version(_VERSIONS, preferred=preferred)


def _ensure_configured() -> None:
    if not _VERSIONS:
        configure_server()


def _resolve_version(version: str = "") -> Tuple[Optional[VersionInfo], Optional[str]]:
    _ensure_configured()
    if not _VERSIONS:
        return None, (
            "No Unreal Engine documentation directories were found.\n"
            "Expected canonical layout: docs/<version>/ (e.g. docs/5.8/) "
            "or legacy docs-md-py/."
        )
    target = version.strip() or _DEFAULT_VERSION or ""
    if target not in _VERSIONS:
        available = ", ".join(sorted(_VERSIONS.keys(), key=version_sort_key, reverse=True))
        return None, (
            f"Documentation version '{target}' not found.\n"
            f"Available versions: {available}\n"
            "Use list_versions() to inspect available documentation corpora."
        )
    return _VERSIONS[target], None


def _get_rag_store(info: VersionInfo) -> Optional[RagStore]:
    if not info.has_rag_index:
        return None
    if info.version not in _RAG_STORES:
        _RAG_STORES[info.version] = RagStore(info.rag_db)
    return _RAG_STORES[info.version]


def _load_index(info: VersionInfo) -> List[Tuple[str, str]]:
    """Parse INDEX.md as fallback when rag-index.db has not been built yet."""
    if info.version in _INDEX_CACHE:
        return _INDEX_CACHE[info.version]

    if not info.index_file.is_file():
        _INDEX_CACHE[info.version] = []
        return []

    entries: List[Tuple[str, str]] = []
    link_re = re.compile(r"\[([^\]]+)\]\(([^)]+\.md)\)")
    for line in info.index_file.read_text(encoding="utf-8").splitlines():
        for title, rel_path in link_re.findall(line):
            entries.append((title, Path(rel_path).stem))
    _INDEX_CACHE[info.version] = entries
    return entries


def _load_toc(info: VersionInfo) -> List[Dict[str, Any]]:
    if info.version in _TOC_CACHE:
        return _TOC_CACHE[info.version]
    if not info.toc_file.is_file():
        _TOC_CACHE[info.version] = []
        return []
    try:
        data = json.loads(info.toc_file.read_text(encoding="utf-8"))
        entries = data.get("entries") or []
    except Exception:
        entries = []
    _TOC_CACHE[info.version] = entries
    return entries


def _find_doc(info: VersionInfo, slug: str) -> Optional[Path]:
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
    if matches:
        return matches[0]

    return None


def _count_subtree(node: Dict[str, Any]) -> int:
    sub = node.get("sub_entries") or []
    return 1 + sum(_count_subtree(child) for child in sub)


def _node_slug(node: Dict[str, Any]) -> str:
    page_path = str(node.get("page_path") or "")
    if page_path:
        return page_path.strip("/").split("/")[-1]
    return str(node.get("slug") or "")


def _find_toc_node(nodes: List[Dict[str, Any]], parent_query: str) -> Optional[Dict[str, Any]]:
    q = parent_query.strip().lower()
    partial: Optional[Dict[str, Any]] = None

    def walk(items: List[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
        nonlocal partial
        for item in items or []:
            title = str(item.get("title") or "").lower()
            slug = _node_slug(item).lower()
            if title == q or slug == q:
                return item
            if partial is None and (q in title or q in slug):
                partial = item
            found = walk(item.get("sub_entries") or [])
            if found is not None:
                return found
        return None

    return walk(nodes) or partial


# ---------------------------------------------------------------------------
# MCP server & tools
# ---------------------------------------------------------------------------

mcp = MCPServer(
    "ue5-docs",
    instructions=(
        "Unreal Engine documentation server with hybrid semantic + keyword RAG search. "
        "Use search_docs() to find relevant documentation chunks, get_doc() to read a full "
        "page or jump to a specific heading, list_sections() to browse the official ToC "
        "hierarchy, and list_versions() to see available UE versions."
    ),
)


@mcp.tool()
def search_docs(
    query: str,
    max_results: int = 8,
    section: str = "",
    mode: str = "hybrid",
    version: str = "",
) -> str:
    """
    Search Unreal Engine documentation using hybrid RAG (BM25 full-text + semantic vectors).

    Returns ranked documentation chunks with page title, slug, ToC breadcrumb,
    heading path, and excerpt. Use get_doc(slug, section=...) to read full details.

    Args:
        query: Natural-language question, class name, macro, feature, or Blueprint node.
               Examples: "How does Lumen handle translucent reflections?",
                         "UCharacterMovementComponent replication", "SpawnActorDeferred"
        max_results: Maximum chunks to return (default 8, max 20).
        section: Optional section/category filter matched against ToC breadcrumb or slug
                 (e.g. "Niagara", "Networking", "Gameplay Ability").
        mode: Retrieval mode — "hybrid" (default, RRF of BM25 + vectors),
              "semantic" (vector similarity only), or "keyword" (FTS5 BM25 only).
        version: Optional UE version (e.g. "5.8", "5.7"). Defaults to newest available.
    """
    info, err = _resolve_version(version)
    if err or info is None:
        return err or "Documentation version unavailable."

    max_results = min(max(1, max_results), 20)
    query = query.strip()
    if not query:
        return "Please provide a non-empty search query."

    store = _get_rag_store(info)
    if store is not None:
        hits = store.search(
            query=query,
            max_results=max_results,
            section=section or None,
            mode=mode,
        )
        if not hits:
            tip = f" (section filter: '{section}')" if section else ""
            return (
                f'No RAG results for "{query}" in UE {info.version}{tip}.\n'
                "Tips:\n"
                "- Try removing or broadening the section filter\n"
                "- Try mode='semantic' for conceptual queries or mode='keyword' for exact identifiers\n"
                "- Use list_sections() to browse available categories"
            )

        lines = [
            f"### UE {info.version} Search Results for: **{query}** "
            f"({len(hits)} chunks, mode={mode})\n"
        ]
        for idx, hit in enumerate(hits, start=1):
            excerpt = hit.text.strip()
            if len(excerpt) > 700:
                excerpt = excerpt[:700].rstrip() + "…"
            lines.append(
                f"#### {idx}. {hit.title} (`{hit.slug}`)\n"
                f"- **Section:** {hit.breadcrumb or 'Unreal Engine'}  |  "
                f"**Heading:** {hit.heading_path or 'Overview'}  |  "
                f"**Match:** {hit.match_type} ({hit.score:.4f})\n\n"
                f"{excerpt}\n"
            )
        lines.append(
            "Use `get_doc(slug)` or `get_doc(slug, section='Heading Name')` to read the full section."
        )
        return "\n".join(lines)

    # Graceful fallback when rag-index.db has not been built yet
    index = _load_index(info)
    if not index:
        return (
            f"Neither rag-index.db nor INDEX.md was found in {info.docs_dir}.\n"
            f"Build the RAG index with:\n"
            f"  uv run scripts/build_rag_index.py --docs-dir \"{info.docs_dir}\""
        )

    query_lower = query.lower()
    section_lower = section.strip().lower()
    scored: List[Tuple[int, str, str]] = []
    for title, slug in index:
        if section_lower and section_lower not in f"{title} {slug}".lower():
            continue
        title_lower = title.lower()
        slug_lower = slug.lower()
        if query_lower in title_lower:
            score = 2 if title_lower.startswith(query_lower) else 1
            scored.append((score, title, slug))
        elif query_lower in slug_lower:
            scored.append((0, title, slug))

    scored.sort(key=lambda x: -x[0])
    results = scored[:max_results]
    if not results:
        words = query_lower.split()
        for title, slug in index:
            combined = f"{title} {slug}".lower()
            if all(w in combined for w in words):
                results.append((0, title, slug))
                if len(results) >= max_results:
                    break

    if not results:
        return (
            f'No title/slug matches for "{query}" in UE {info.version} (RAG index not built yet).\n'
            f"Build the full hybrid RAG index for semantic & body search:\n"
            f"  uv run scripts/build_rag_index.py --version {info.version}"
        )

    lines = [
        f"### UE {info.version} Title Search Results for: **{query}** ({len(results)} found)\n",
        f"> Note: `rag-index.db` is not built for UE {info.version} yet (showing title/slug fallback). "
        f"Run `uv run scripts/build_rag_index.py --version {info.version}` to enable hybrid RAG.\n",
    ]
    for _, title, slug in results:
        lines.append(f"- {title}  →  slug: `{slug}`")
    lines.append("\nUse `get_doc(slug)` to read the full content of any page.")
    return "\n".join(lines)


@mcp.tool()
def get_doc(
    slug: str,
    section: str = "",
    offset: int = 0,
    max_chars: int = 8000,
    version: str = "",
) -> str:
    """
    Retrieve a Unreal Engine documentation page, a specific heading section, or a paginated slice.

    Args:
        slug: Page identifier from search_docs() or list_sections().
              Examples: "gameplay-ability-system-overview", "actor-communication-in-unreal-engine"
        section: Optional heading name to jump directly to that section (case-insensitive).
        offset: Character offset to start reading from (for paginating long pages).
        max_chars: Maximum characters to return (default 8000, max 40000).
        version: Optional UE version (e.g. "5.8", "5.7"). Defaults to newest available.
    """
    info, err = _resolve_version(version)
    if err or info is None:
        return err or "Documentation version unavailable."

    slug = slug.strip().strip("/")
    if not slug:
        return "Please provide a document slug (from search_docs results)."

    doc_path = _find_doc(info, slug)
    if doc_path is None:
        return (
            f'Page not found in UE {info.version}: "{slug}"\n'
            "Use search_docs() to find the correct slug."
        )

    content = doc_path.read_text(encoding="utf-8")
    max_chars = min(max(500, max_chars), 40000)
    offset = max(0, offset)

    if section.strip():
        extracted = extract_section(content, section)
        if extracted is None:
            headings = extract_headings(content)
            heading_list = "\n".join(
                f"{'  ' * (lvl - 1)}- {title}" for lvl, title in headings[:40]
            )
            return (
                f'Section "{section}" not found in `{doc_path.stem}` (UE {info.version}).\n\n'
                f"Available headings:\n{heading_list or '(no headings)'}"
            )
        content = extracted

    total_len = len(content)
    if offset >= total_len:
        return (
            f"Offset {offset:,} is past the end of `{doc_path.stem}` "
            f"(total length: {total_len:,} chars)."
        )

    sliced = content[offset : offset + max_chars]
    remaining = total_len - (offset + len(sliced))
    if remaining > 0:
        headings = extract_headings(content)
        outline = ""
        if headings and not section.strip():
            top_headings = [f"- {t}" for lvl, t in headings if lvl in (2, 3)][:20]
            if top_headings:
                outline = "\n\n**Page headings (use `section=...` to jump):**\n" + "\n".join(top_headings)
        sliced += (
            f"\n\n[… {remaining:,} characters remaining (total {total_len:,}). "
            f"Call `get_doc(slug='{doc_path.stem}', offset={offset + len(sliced)})` to continue.]"
            f"{outline}"
        )

    return sliced


@mcp.tool()
def list_sections(
    parent: str = "",
    depth: int = 2,
    version: str = "",
) -> str:
    """
    Browse the Unreal Engine documentation Table of Contents hierarchy from toc-tree.json.

    Args:
        parent: Optional section title or slug to drill into (e.g. "Rendering", "Gameplay").
                Leave empty to list top-level categories.
        depth: Tree depth to display (1 to 4, default 2).
        version: Optional UE version (e.g. "5.8", "5.7"). Defaults to newest available.
    """
    info, err = _resolve_version(version)
    if err or info is None:
        return err or "Documentation version unavailable."

    depth = min(max(1, depth), 4)
    entries = _load_toc(info)

    if not entries:
        index = _load_index(info)
        return (
            f"## Unreal Engine {info.version} — Documentation\n\n"
            f"`toc-tree.json` not found in `{info.docs_dir}` ({len(index):,} pages in INDEX.md).\n"
            "Use `search_docs(query)` to search pages."
        )

    if parent.strip():
        target = _find_toc_node(entries, parent)
        if target is None:
            top_names = ", ".join(str(e.get("title") or "") for e in entries[:15])
            return (
                f'Section "{parent}" not found in UE {info.version} ToC.\n'
                f"Top-level sections include: {top_names}"
            )
        root_title = str(target.get("title") or parent)
        root_nodes = target.get("sub_entries") or []
        header = (
            f"## Unreal Engine {info.version} — {root_title} "
            f"(`{_node_slug(target)}`, {_count_subtree(target)} pages)\n"
        )
    else:
        total_pages = sum(_count_subtree(e) for e in entries)
        root_nodes = entries
        header = (
            f"## Unreal Engine {info.version} — Documentation Categories "
            f"({total_pages:,} ToC entries)\n"
        )

    lines: List[str] = [header]

    def render(nodes: List[Dict[str, Any]], level: int) -> None:
        if level > depth:
            return
        indent = "  " * (level - 1)
        for node in nodes or []:
            title = str(node.get("title") or node.get("slug") or "Untitled")
            slug = _node_slug(node)
            sub = node.get("sub_entries") or []
            if sub:
                count = _count_subtree(node)
                lines.append(f"{indent}- **{title}** ({count} pages, slug: `{slug}`)")
                if level < depth:
                    render(sub, level + 1)
            else:
                lines.append(f"{indent}- {title} (`{slug}`)")

    render(root_nodes, 1)
    lines.append(
        "\nUse `list_sections(parent='<title>')` to drill deeper, "
        "`search_docs(query, section='<title>')` to search within a section, "
        "or `get_doc(slug)` to read a page."
    )
    return "\n".join(lines)


@mcp.tool()
def list_versions() -> str:
    """
    List all locally available Unreal Engine documentation versions and their RAG index status.
    """
    _ensure_configured()
    if not _VERSIONS:
        return (
            "No local Unreal Engine documentation versions found.\n"
            f"Place scraped docs under `{REPO_ROOT / 'docs' / '<version>'}` (e.g. `docs/5.8/`)."
        )

    ordered = sorted(_VERSIONS.keys(), key=version_sort_key, reverse=True)
    lines = ["## Available Unreal Engine Documentation Versions\n"]
    for ver in ordered:
        info = _VERSIONS[ver]
        default_tag = " *(default)*" if ver == _DEFAULT_VERSION else ""
        layout = "canonical" if info.is_canonical else "legacy"
        if info.has_rag_index:
            store = _get_rag_store(info)
            st = store.stats() if store else {}
            rag_status = (
                f"RAG indexed ({st.get('documents', 0):,} docs, "
                f"{st.get('chunks', 0):,} chunks, model=`{st.get('embedding_model', '')}`)"
            )
        else:
            rag_status = f"Not indexed — run `uv run scripts/build_rag_index.py --version {ver}`"

        lines.append(
            f"- **UE {ver}**{default_tag}: {info.page_count():,} pages | "
            f"{rag_status} | `{info.docs_dir}` ({layout})"
        )

    lines.append("\nPass `version='5.8'` (or another version) to any tool to query a specific release.")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="UE5 Docs Hybrid RAG + MCP Server")
    parser.add_argument(
        "--docs-root",
        type=Path,
        default=None,
        help="Canonical versioned docs root directory (default: <repo>/docs)",
    )
    parser.add_argument(
        "--docs-dir",
        type=Path,
        default=None,
        help="Explicit single docs directory (e.g. docs/5.8 or docs-md-py-5.8)",
    )
    parser.add_argument(
        "--default-version",
        default="",
        help="Default UE version to serve (e.g. 5.8). Defaults to highest discovered version.",
    )
    parser.add_argument(
        "--transport",
        choices=["stdio", "streamable-http", "sse"],
        default="stdio",
        help="MCP transport protocol (default: stdio)",
    )
    parser.add_argument(
        "--host",
        default="127.0.0.1",
        help="Bind host for HTTP/SSE transport (default: 127.0.0.1)",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8080,
        help="Bind port for HTTP/SSE transport (default: 8080)",
    )
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    configure_server(
        repo_root=REPO_ROOT,
        docs_root=args.docs_root,
        explicit_docs_dir=args.docs_dir,
        default_version=args.default_version or None,
    )

    if not _VERSIONS:
        print(
            f"Warning: no UE documentation directories found under {REPO_ROOT / 'docs'} "
            "or legacy docs-md-py*.",
            file=sys.stderr,
        )
    else:
        avail = ", ".join(sorted(_VERSIONS.keys(), key=version_sort_key, reverse=True))
        print(
            f"UE5 Docs MCP Server ready — versions: [{avail}], default: {_DEFAULT_VERSION}",
            file=sys.stderr,
        )

    if args.transport != "stdio":
        if _MCP_V2:
            mcp.run(transport=args.transport, host=args.host, port=args.port)
        else:
            mcp.settings.host = args.host
            mcp.settings.port = args.port
            mcp.run(transport=args.transport)
    else:
        mcp.run()


if __name__ == "__main__":
    main()
