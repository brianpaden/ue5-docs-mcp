"""Hybrid RAG + MCP server exposing versioned Unreal Engine documentation to LLMs.

Tools:
  search_docs          - hybrid (FTS5 BM25 + sqlite-vec semantic) chunk search
  get_doc              - retrieve a page, a specific heading section, or a paginated slice
  list_sections        - browse the real toc-tree.json hierarchy
  list_versions        - list available local Unreal Engine doc versions & index status
  compare_doc_versions - unified diff of a documentation page across two UE versions

Resources:
  ue5://versions             - available local UE versions & index status
  ue5://toc/{version}        - top-level Table of Contents for a UE version
  ue5://docs/{version}/{slug} - full Markdown page content

Prompts:
  explain_ue_topic     - research and explain an Unreal Engine topic with citations
  compare_ue_versions  - compare how a topic or page changed between UE releases
  ue_cpp_api_lookup    - inspect C++ class/API usage from UE docs
"""

from __future__ import annotations

import difflib
import re
import sys
from pathlib import Path
from typing import Any, Literal

from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

from ue5_docs_mcp import __version__
from ue5_docs_mcp.rag.chunker import extract_headings, extract_section
from ue5_docs_mcp.server.state import ServerState

Transport = Literal["stdio", "streamable-http", "sse"]

STATE = ServerState()

_READ_ONLY = ToolAnnotations(
    read_only_hint=True,
    destructive_hint=False,
    idempotent_hint=True,
    open_world_hint=False,
)

_VOLATILE_META_RE = re.compile(r"^>\s*(?:Source|Application Version):", re.IGNORECASE)


def configure(
    *,
    docs_root: Path | None = None,
    explicit_docs_dir: Path | None = None,
    default_version: str | None = None,
) -> ServerState:
    """Discover local doc versions and initialize the global server state."""
    STATE.configure(
        docs_root=docs_root,
        explicit_docs_dir=explicit_docs_dir,
        default_version=default_version,
    )
    return STATE


def _index_hint(version: str) -> str:
    return f"uv run ue5-docs index --version {version}"


# ---------------------------------------------------------------------------
# ToC helpers
# ---------------------------------------------------------------------------


def _count_subtree(node: dict[str, Any]) -> int:
    return 1 + sum(_count_subtree(child) for child in node.get("sub_entries") or [])


def _node_slug(node: dict[str, Any]) -> str:
    page_path = str(node.get("page_path") or "")
    if page_path:
        return page_path.strip("/").split("/")[-1]
    return str(node.get("slug") or "")


def _find_toc_node(nodes: list[dict[str, Any]], parent_query: str) -> dict[str, Any] | None:
    q = parent_query.strip().lower()
    partial: dict[str, Any] | None = None

    def walk(items: list[dict[str, Any]]) -> dict[str, Any] | None:
        nonlocal partial
        for item in items or []:
            title = str(item.get("title") or "").lower()
            slug = _node_slug(item).lower()
            if q in (title, slug):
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
    version=__version__,
    instructions=(
        "Unreal Engine documentation server with hybrid semantic + keyword RAG search. "
        "Use search_docs() to find relevant documentation chunks, get_doc() to read a full "
        "page or jump to a specific heading, list_sections() to browse the official ToC "
        "hierarchy, list_versions() to see available UE versions, and compare_doc_versions() "
        "to diff a page across two UE releases."
    ),
)


def _title_fallback_search(
    entries: list[tuple[str, str]], query: str, section: str, max_results: int
) -> list[tuple[str, str]]:
    query_lower = query.lower()
    section_lower = section.strip().lower()
    scored: list[tuple[int, str, str]] = []
    for title, slug in entries:
        if section_lower and section_lower not in f"{title} {slug}".lower():
            continue
        title_lower = title.lower()
        if query_lower in title_lower:
            scored.append((2 if title_lower.startswith(query_lower) else 1, title, slug))
        elif query_lower in slug.lower():
            scored.append((0, title, slug))

    scored.sort(key=lambda x: -x[0])
    results = [(title, slug) for _, title, slug in scored[:max_results]]
    if results:
        return results

    words = query_lower.split()
    for title, slug in entries:
        if all(w in f"{title} {slug}".lower() for w in words):
            results.append((title, slug))
            if len(results) >= max_results:
                break
    return results


@mcp.tool(annotations=_READ_ONLY)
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
        mode: Retrieval mode - "hybrid" (default, RRF of BM25 + vectors),
              "semantic" (vector similarity only), or "keyword" (FTS5 BM25 only).
        version: Optional UE version (e.g. "5.8", "5.7"). Defaults to newest available.
    """
    info, err = STATE.resolve_version(version)
    if err or info is None:
        return err or "Documentation version unavailable."

    max_results = min(max(1, max_results), 20)
    query = query.strip()
    if not query:
        return "Please provide a non-empty search query."

    store = STATE.rag_store(info)
    if store is not None:
        hits = store.search(
            query=query, max_results=max_results, section=section or None, mode=mode
        )
        if not hits:
            tip = f" (section filter: '{section}')" if section else ""
            return (
                f'No RAG results for "{query}" in UE {info.version}{tip}.\n'
                "Tips:\n"
                "- Try removing or broadening the section filter\n"
                "- Try mode='semantic' for conceptual queries or mode='keyword' for exact "
                "identifiers\n"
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
            "Use `get_doc(slug)` or `get_doc(slug, section='Heading Name')` to read the full "
            "section."
        )
        return "\n".join(lines)

    # Graceful fallback when rag-index.db has not been built yet
    entries = STATE.index_entries(info)
    if not entries:
        return (
            f"Neither rag-index.db nor INDEX.md was found in {info.docs_dir}.\n"
            f"Build the RAG index with:\n  {_index_hint(info.version)}"
        )

    results = _title_fallback_search(entries, query, section, max_results)
    if not results:
        return (
            f'No title/slug matches for "{query}" in UE {info.version} '
            "(RAG index not built yet).\n"
            f"Build the full hybrid RAG index for semantic & body search:\n"
            f"  {_index_hint(info.version)}"
        )

    lines = [
        f"### UE {info.version} Title Search Results for: **{query}** ({len(results)} found)\n",
        f"> Note: `rag-index.db` is not built for UE {info.version} yet (showing title/slug "
        f"fallback). Run `{_index_hint(info.version)}` to enable hybrid RAG.\n",
    ]
    lines.extend(f"- {title}  →  slug: `{slug}`" for title, slug in results)
    lines.append("\nUse `get_doc(slug)` to read the full content of any page.")
    return "\n".join(lines)


@mcp.tool(annotations=_READ_ONLY)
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
    info, err = STATE.resolve_version(version)
    if err or info is None:
        return err or "Documentation version unavailable."

    slug = slug.strip().strip("/")
    if not slug:
        return "Please provide a document slug (from search_docs results)."

    doc_path = STATE.find_doc(info, slug)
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
            heading_list = "\n".join(
                f"{'  ' * (lvl - 1)}- {title}" for lvl, title in extract_headings(content)[:40]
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
        outline = ""
        if not section.strip():
            top_headings = [f"- {t}" for lvl, t in extract_headings(content) if lvl in (2, 3)][:20]
            if top_headings:
                outline = "\n\n**Page headings (use `section=...` to jump):**\n" + "\n".join(
                    top_headings
                )
        sliced += (
            f"\n\n[… {remaining:,} characters remaining (total {total_len:,}). "
            f"Call `get_doc(slug='{doc_path.stem}', offset={offset + len(sliced)})` to continue.]"
            f"{outline}"
        )

    return sliced


@mcp.tool(annotations=_READ_ONLY)
def list_sections(parent: str = "", depth: int = 2, version: str = "") -> str:
    """
    Browse the Unreal Engine documentation Table of Contents hierarchy from toc-tree.json.

    Args:
        parent: Optional section title or slug to drill into (e.g. "Rendering", "Gameplay").
                Leave empty to list top-level categories.
        depth: Tree depth to display (1 to 4, default 2).
        version: Optional UE version (e.g. "5.8", "5.7"). Defaults to newest available.
    """
    info, err = STATE.resolve_version(version)
    if err or info is None:
        return err or "Documentation version unavailable."

    depth = min(max(1, depth), 4)
    entries = STATE.toc(info)

    if not entries:
        count = len(STATE.index_entries(info))
        return (
            f"## Unreal Engine {info.version} - Documentation\n\n"
            f"`toc-tree.json` not found in `{info.docs_dir}` ({count:,} pages in INDEX.md).\n"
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
        root_nodes: list[dict[str, Any]] = target.get("sub_entries") or []
        header = (
            f"## Unreal Engine {info.version} - {target.get('title') or parent} "
            f"(`{_node_slug(target)}`, {_count_subtree(target)} pages)\n"
        )
    else:
        total_pages = sum(_count_subtree(e) for e in entries)
        root_nodes = entries
        header = (
            f"## Unreal Engine {info.version} - Documentation Categories "
            f"({total_pages:,} ToC entries)\n"
        )

    lines: list[str] = [header]

    def render(nodes: list[dict[str, Any]], level: int) -> None:
        indent = "  " * (level - 1)
        for node in nodes or []:
            title = str(node.get("title") or node.get("slug") or "Untitled")
            slug = _node_slug(node)
            sub = node.get("sub_entries") or []
            if sub:
                lines.append(
                    f"{indent}- **{title}** ({_count_subtree(node)} pages, slug: `{slug}`)"
                )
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


@mcp.tool(annotations=_READ_ONLY)
def list_versions() -> str:
    """
    List all locally available Unreal Engine documentation versions and their RAG index status.
    """
    STATE.ensure_configured()
    if not STATE.versions:
        return (
            "No local Unreal Engine documentation versions found.\n"
            f"Docs root: `{STATE.docs_root}`. Place scraped docs under "
            "`<docs-root>/<version>/` (e.g. `docs/5.8/`)."
        )

    lines = ["## Available Unreal Engine Documentation Versions\n"]
    for ver in STATE.sorted_versions():
        info = STATE.versions[ver]
        default_tag = " *(default)*" if ver == STATE.default_version else ""
        store = STATE.rag_store(info)
        if store is not None:
            st = store.stats()
            rag_status = (
                f"RAG indexed ({st['documents']:,} docs, {st['chunks']:,} chunks, "
                f"model=`{st['embedding_model']}`)"
            )
        else:
            rag_status = f"Not indexed - run `{_index_hint(ver)}`"

        lines.append(
            f"- **UE {ver}**{default_tag}: {info.page_count():,} pages | "
            f"{rag_status} | `{info.docs_dir}`"
        )

    lines.append(
        "\nPass `version='5.8'` (or another version) to any tool to query a specific release."
    )
    return "\n".join(lines)


@mcp.tool(annotations=_READ_ONLY)
def compare_doc_versions(
    slug: str,
    version_a: str,
    version_b: str,
    max_lines: int = 120,
) -> str:
    """
    Compare an Unreal Engine documentation page across two local UE versions (unified diff).

    Args:
        slug: Page identifier (from search_docs or list_sections).
        version_a: Base UE version (e.g. "5.7").
        version_b: Target UE version (e.g. "5.8").
        max_lines: Maximum diff lines to return (default 120, max 400).
    """
    slug = slug.strip().strip("/")
    if not slug:
        return "Please provide a document slug to compare."

    info_a, err_a = STATE.resolve_version(version_a)
    if err_a or info_a is None:
        return err_a or f"Version '{version_a}' unavailable."

    info_b, err_b = STATE.resolve_version(version_b)
    if err_b or info_b is None:
        return err_b or f"Version '{version_b}' unavailable."

    path_a = STATE.find_doc(info_a, slug)
    path_b = STATE.find_doc(info_b, slug)

    if path_a is None and path_b is None:
        return f'Page "{slug}" was not found in UE {info_a.version} or UE {info_b.version}.'
    if path_a is None:
        return f'Page "{slug}" is new in UE {info_b.version} (not present in UE {info_a.version}).'
    if path_b is None:
        return (
            f'Page "{slug}" exists in UE {info_a.version} but was removed or renamed in '
            f"UE {info_b.version}."
        )

    def _clean_lines(path: Path) -> list[str]:
        return [
            line
            for line in path.read_text(encoding="utf-8").splitlines()
            if not _VOLATILE_META_RE.match(line)
        ]

    lines_a = _clean_lines(path_a)
    lines_b = _clean_lines(path_b)
    diff = list(
        difflib.unified_diff(
            lines_a,
            lines_b,
            fromfile=f"UE {info_a.version}/{path_a.stem}.md",
            tofile=f"UE {info_b.version}/{path_b.stem}.md",
            n=2,
            lineterm="",
        )
    )
    if not diff:
        return (
            f"No content differences between UE {info_a.version} and UE {info_b.version} "
            f"for `{path_a.stem}`."
        )

    max_lines = min(max(20, max_lines), 400)
    truncated = max(0, len(diff) - max_lines)
    shown = "\n".join(diff[:max_lines])
    out = (
        f"### Diff for `{path_a.stem}`: UE {info_a.version} → UE {info_b.version}\n\n"
        f"```diff\n{shown}\n```"
    )
    if truncated > 0:
        out += (
            f"\n\n[… {truncated:,} diff line(s) truncated. "
            f"Pass `max_lines={min(400, max_lines + 120)}` or read each version via `get_doc()`.]"
        )
    return out


# ---------------------------------------------------------------------------
# MCP resources & prompts
# ---------------------------------------------------------------------------


@mcp.resource(
    "ue5://versions",
    name="ue5_versions",
    description="Available local Unreal Engine documentation versions and RAG index status",
    mime_type="text/markdown",
)
def resource_versions() -> str:
    return list_versions()


@mcp.resource(
    "ue5://toc/{version}",
    name="ue5_toc",
    description="Top-level Unreal Engine documentation Table of Contents for a version",
    mime_type="text/markdown",
)
def resource_toc(version: str) -> str:
    return list_sections(depth=2, version=version)


@mcp.resource(
    "ue5://docs/{version}/{slug}",
    name="ue5_doc",
    description="Full Markdown content of an Unreal Engine documentation page",
    mime_type="text/markdown",
)
def resource_doc(version: str, slug: str) -> str:
    return get_doc(slug=slug, max_chars=40000, version=version)


@mcp.prompt()
def explain_ue_topic(topic: str, version: str = "") -> str:
    """Guide the assistant to research and explain an Unreal Engine topic with doc citations."""
    ver_note = f" in Unreal Engine {version}" if version.strip() else ""
    ver_arg = f", version='{version.strip()}'" if version.strip() else ""
    return (
        f"Research and explain **{topic}**{ver_note} using the `ue5-docs` MCP server:\n"
        f"1. Run `search_docs(query={topic!r}{ver_arg})` to find the most relevant sections.\n"
        f"2. Read the primary page(s) with `get_doc(slug, section=...{ver_arg})`.\n"
        f"3. Summarize how it works, list key C++ classes or Blueprint nodes, and cite the "
        f"`> Source:` URLs from the documentation."
    )


@mcp.prompt()
def compare_ue_versions(topic_or_slug: str, version_a: str = "5.7", version_b: str = "5.8") -> str:
    """Compare how an Unreal Engine feature or doc page changed between two versions."""
    return (
        f"Compare **{topic_or_slug}** between Unreal Engine {version_a} and {version_b}:\n"
        f"1. If `{topic_or_slug}` is not already a slug, call "
        f"`search_docs(query={topic_or_slug!r}, version={version_b!r})` to find the exact slug.\n"
        f"2. Call `compare_doc_versions(slug=..., version_a={version_a!r}, "
        f"version_b={version_b!r})` to inspect what was added, changed, or removed.\n"
        f"3. Highlight breaking changes, new APIs/settings, and migration notes."
    )


@mcp.prompt()
def ue_cpp_api_lookup(symbol: str, version: str = "") -> str:
    """Look up exact C++ class, macro, or function documentation in Unreal Engine."""
    ver_arg = f", version='{version.strip()}'" if version.strip() else ""
    return (
        f"Look up the Unreal Engine C++ API `{symbol}` using exact keyword + hybrid search:\n"
        f"1. Call `search_docs(query={symbol!r}, mode='keyword'{ver_arg})` first for exact "
        f"identifier matches, then `mode='hybrid'` if broader context is needed.\n"
        f"2. Open matching pages with `get_doc(slug, section=...{ver_arg})` to verify header, "
        f"specifiers, signatures, and usage notes."
    )


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------


def run(transport: Transport = "stdio", host: str = "127.0.0.1", port: int = 8080) -> None:
    """Run the MCP server on the given transport (call ``configure()`` first)."""
    STATE.ensure_configured()
    if STATE.versions:
        print(
            f"UE5 Docs MCP Server ready - versions: [{', '.join(STATE.sorted_versions())}], "
            f"default: {STATE.default_version}, docs root: {STATE.docs_root}",
            file=sys.stderr,
        )
    else:
        print(
            f"Warning: no UE documentation versions found under {STATE.docs_root}",
            file=sys.stderr,
        )

    if transport == "stdio":
        mcp.run()
    else:
        mcp.run(transport=transport, host=host, port=port)
