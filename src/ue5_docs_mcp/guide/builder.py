"""Build an ordered guide from scraped Unreal Engine Markdown docs.

Modes:
  index  - GUIDE_INDEX.md: hierarchical, numbered table of contents (1., 1.1., ...)
  book   - GUIDE_BOOK.md: all page content concatenated in ToC order
  mkdocs - mkdocs.yml: navigation config ready to serve with MkDocs Material
"""

from __future__ import annotations

import json
import os
import re
import time
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Literal

BASE_DOC_URL = "https://dev.epicgames.com/documentation"
DEFAULT_START_PATH = "en-us/unreal-engine/understanding-the-basics-of-unreal-engine"

Mode = Literal["index", "book", "mkdocs"]
Entry = dict[str, Any]

DEFAULT_OUTPUT_NAMES: dict[str, str] = {
    "index": "GUIDE_INDEX.md",
    "book": "GUIDE_BOOK.md",
    "mkdocs": "mkdocs.yml",
}

_METADATA_LINE_RE = re.compile(r"^> (Source:|Application Version:)")


@dataclass
class GuideToc:
    entries: list[Entry]
    app_version: str
    start_path: str


# ---------------------------------------------------------------------------
# ToC loading
# ---------------------------------------------------------------------------


def load_entries_from_index(index_path: Path) -> tuple[list[Entry], str]:
    """Parse ``INDEX.md`` as a flat entry list when ``toc-tree.json`` is unavailable.

    Returns ``(entries, app_version)``.
    """
    link_re = re.compile(r"\[([^\]]+)\]\(([^)]+\.md)\)")
    version_re = re.compile(r"Application version[:`\s]+([0-9.]+)", re.IGNORECASE)

    entries: list[Entry] = []
    app_version = ""
    for line in index_path.read_text(encoding="utf-8").splitlines():
        m = version_re.search(line)
        if m:
            app_version = m.group(1)
        for title, rel_path in link_re.findall(line):
            page_path = rel_path.replace("\\", "/").removesuffix(".md")
            entries.append(
                {
                    "title": title,
                    "slug": Path(rel_path).stem,
                    "page_path": page_path,
                    "sub_entries": [],
                }
            )
    return entries, app_version


def load_toc(docs_dir: Path, toc_file: Path | None = None, app_version: str = "") -> GuideToc:
    """Load the ToC from ``toc-tree.json`` (preferred) or fall back to ``INDEX.md``."""
    toc_path = toc_file or docs_dir / "toc-tree.json"
    if toc_path.is_file():
        print(f"Loading ToC from {toc_path} ...")
        data = json.loads(toc_path.read_text(encoding="utf-8"))
        return GuideToc(
            entries=list(data.get("entries") or []),
            app_version=app_version or str(data.get("application_version") or ""),
            start_path=str(data.get("start_path") or DEFAULT_START_PATH),
        )

    index_path = docs_dir / "INDEX.md"
    if index_path.is_file():
        print(f"toc-tree.json not found. Using {index_path} as a flat fallback ...")
        entries, detected = load_entries_from_index(index_path)
        return GuideToc(
            entries=entries,
            app_version=app_version or detected,
            start_path=DEFAULT_START_PATH,
        )

    raise FileNotFoundError(
        f"Neither {toc_path} nor {index_path} exists. Scrape the docs first "
        "(`ue5-docs scrape`) or pass --toc-file."
    )


# ---------------------------------------------------------------------------
# Path helpers
# ---------------------------------------------------------------------------


def safe_file_segment(seg: str) -> str:
    seg = seg.strip().lower()
    seg = re.sub(r"[^a-z0-9._-]+", "-", seg)
    seg = re.sub(r"-{2,}", "-", seg).strip("-")
    return seg or "untitled"


def entry_to_rel_path(entry: Entry, locale: str, app_slug: str) -> str:
    """Convert a ToC entry to its expected relative ``.md`` path."""
    page_path = entry.get("page_path") or f"{locale}/{app_slug}/{entry.get('slug', '')}"
    parts = [p for p in page_path.strip("/").split("/") if p]
    if len(parts) >= 3:
        return (
            f"{safe_file_segment(parts[0])}/{safe_file_segment(parts[1])}/"
            f"{safe_file_segment(parts[-1])}.md"
        )
    slug = safe_file_segment(entry.get("slug") or "")
    return f"{safe_file_segment(locale)}/{safe_file_segment(app_slug)}/{slug}.md"


def _remote_url(entry: Entry, locale: str, app_slug: str) -> str:
    page_path = entry.get("page_path") or f"{locale}/{app_slug}/{entry.get('slug', '')}"
    return f"{BASE_DOC_URL}/{page_path}"


def walk_toc(
    entries: list[Entry], prefix: tuple[int, ...] = ()
) -> Iterator[tuple[int, str, Entry]]:
    """DFS walk of the ToC tree yielding ``(depth, section_number, entry)``.

    Section numbers look like ``"1"``, ``"1.2"``, ``"3.4.5"``.
    """
    for i, entry in enumerate(entries or [], start=1):
        nums = (*prefix, i)
        yield len(nums), ".".join(str(n) for n in nums), entry
        sub = entry.get("sub_entries") or []
        if sub:
            yield from walk_toc(sub, prefix=nums)


def count_entries(nodes: list[Entry]) -> int:
    return sum(1 + count_entries(e.get("sub_entries") or []) for e in nodes or [])


def _generated_stamp() -> str:
    return time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())


# ---------------------------------------------------------------------------
# Mode: index
# ---------------------------------------------------------------------------


def build_index(
    entries: list[Entry],
    docs_dir: Path,
    locale: str,
    app_slug: str,
    app_version: str,
    start_path: str,
) -> str:
    lines: list[str] = [
        "# Unreal Engine - Complete Guide: Index",
        "",
        f"> **Version:** `{app_version}`  ",
        f"> **Start path:** `{start_path}`  ",
        f"> **Generated:** {_generated_stamp()}",
        "",
        "---",
        "",
    ]

    for depth, section, entry in walk_toc(entries):
        title = entry.get("title") or entry.get("slug") or "Untitled"
        rel_path = entry_to_rel_path(entry, locale, app_slug)
        exists = (docs_dir / rel_path).exists()
        # Link to the local file if it exists, otherwise to the remote page
        link = rel_path if exists else _remote_url(entry, locale, app_slug)
        mark = "✓" if exists else "✗"

        if depth == 1:
            lines += ["", f"## {section}. {title}", ""]
        elif depth == 2:
            lines.append(f"- **{section}.** [{title}]({link}) {mark}")
        else:
            indent = "  " * (depth - 2)
            lines.append(f"{indent}- {section}. [{title}]({link}) {mark}")

    lines += ["", "---", "", "> ✓ = local file available  ✗ = remote link only", ""]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Mode: book
# ---------------------------------------------------------------------------


def _page_body(content: str) -> str:
    """Strip the page's H1 title and the Source / Application Version metadata lines."""
    body_lines: list[str] = []
    skip_header = True
    for line in content.splitlines():
        if skip_header and line.startswith("# "):
            skip_header = False
            continue
        if _METADATA_LINE_RE.match(line):
            continue
        body_lines.append(line)
    return "\n".join(body_lines).strip()


def build_book(
    entries: list[Entry],
    docs_dir: Path,
    locale: str,
    app_slug: str,
    app_version: str,
    start_path: str,
    verbose: bool = False,
) -> Iterator[str]:
    """Yield chunks of the book file (generator keeps memory usage low)."""
    yield "# Unreal Engine - Complete Guide\n\n"
    yield f"> **Version:** `{app_version}`  \n"
    yield f"> **Start path:** `{start_path}`  \n"
    yield f"> **Generated:** {_generated_stamp()}\n\n"
    yield "---\n\n"

    for depth, section, entry in walk_toc(entries):
        title = entry.get("title") or entry.get("slug") or "Untitled"
        rel_path = entry_to_rel_path(entry, locale, app_slug)
        local_file = docs_dir / rel_path

        md_level = min(depth + 1, 6)  # depth 1 -> ##, depth 2 -> ###, ...
        yield f"\n{'#' * md_level} {section}. {title}\n\n"

        if local_file.exists():
            body = _page_body(local_file.read_text(encoding="utf-8"))
            yield (body + "\n\n") if body else "_[No content available]_\n\n"
        else:
            url = _remote_url(entry, locale, app_slug)
            yield f"_[Not downloaded - read online: [{url}]({url})]_\n\n"
            if verbose:
                print(f"  MISSING: {rel_path}")

        yield "---\n\n"


# ---------------------------------------------------------------------------
# Mode: mkdocs
# ---------------------------------------------------------------------------


def build_mkdocs_nav(
    entries: list[Entry],
    docs_dir: Path,
    locale: str,
    app_slug: str,
    out_path: Path,
    site_name: str = "Unreal Engine Docs",
    app_version: str = "",
) -> str:
    """Generate an ``mkdocs.yml`` with the full navigation hierarchy.

    ``docs_dir`` is written relative to the config file location, as MkDocs requires.
    """

    def render_nav(nodes: list[Entry], indent: int = 2) -> list[str]:
        nav_lines: list[str] = []
        pad = " " * indent
        for entry in nodes or []:
            title_safe = str(entry.get("title") or entry.get("slug") or "Untitled").replace(
                "'", "''"
            )
            rel_path = entry_to_rel_path(entry, locale, app_slug)
            sub = entry.get("sub_entries") or []
            if sub:
                nav_lines.append(f"{pad}- '{title_safe}':")
                nav_lines.extend(render_nav(sub, indent + 4))
            elif (docs_dir / rel_path).exists():
                nav_lines.append(f"{pad}- '{title_safe}': {rel_path}")
            else:
                nav_lines.append(f"{pad}- '{title_safe}': {rel_path}  # NOT DOWNLOADED")
        return nav_lines

    rel_docs_dir = Path(os.path.relpath(docs_dir.resolve(), out_path.resolve().parent)).as_posix()
    version_comment = f"  # Unreal Engine {app_version}" if app_version else ""

    header = f"""site_name: '{site_name}'{version_comment}
docs_dir: '{rel_docs_dir}'
theme:
  name: material
  palette:
    - scheme: default
      primary: deep purple
      accent: purple
  features:
    - navigation.tabs
    - navigation.sections
    - navigation.expand
    - navigation.top
    - search.highlight
    - content.code.annotate
plugins:
  - search
nav:
"""
    return header + "\n".join(render_nav(entries)) + "\n"


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------


def default_output_path(mode: Mode, docs_dir: Path) -> Path:
    """GUIDE files go inside the corpus (so relative links resolve); mkdocs.yml in CWD."""
    if mode == "mkdocs":
        return Path.cwd() / DEFAULT_OUTPUT_NAMES["mkdocs"]
    return docs_dir / DEFAULT_OUTPUT_NAMES[mode]


def build_guide(
    *,
    mode: Mode,
    docs_dir: Path,
    out_path: Path | None = None,
    toc_file: Path | None = None,
    app_version: str = "",
    start_path: str = "",
    site_name: str = "Unreal Engine Docs",
    verbose: bool = False,
) -> Path:
    """Generate the requested guide output and return its path."""
    docs_dir = docs_dir.resolve()
    if not docs_dir.is_dir():
        raise FileNotFoundError(f"docs directory does not exist: {docs_dir}")

    out = (out_path or default_output_path(mode, docs_dir)).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)

    toc = load_toc(docs_dir, toc_file=toc_file, app_version=app_version)
    if start_path:
        toc.start_path = start_path
    start_parts = [p for p in toc.start_path.strip("/").split("/") if p]
    if len(start_parts) < 2:
        raise ValueError("start-path must contain at least locale/application")
    locale, app_slug = start_parts[0], start_parts[1]

    print(f"ToC entries: {count_entries(toc.entries)} | Mode: {mode} | Output: {out}")

    if mode == "index":
        content = build_index(
            toc.entries, docs_dir, locale, app_slug, toc.app_version, toc.start_path
        )
        out.write_text(content, encoding="utf-8")
        print(f"✓ Index generated: {out} ({content.count(chr(10))} lines)")
    elif mode == "book":
        print("Generating full book (this can take a few seconds) ...")
        with out.open("w", encoding="utf-8") as f:
            for chunk in build_book(
                toc.entries,
                docs_dir,
                locale,
                app_slug,
                toc.app_version,
                toc.start_path,
                verbose=verbose,
            ):
                f.write(chunk)
        print(f"✓ Book generated: {out} ({out.stat().st_size / (1024 * 1024):.1f} MB)")
    else:
        content = build_mkdocs_nav(
            toc.entries,
            docs_dir,
            locale,
            app_slug,
            out_path=out,
            site_name=site_name,
            app_version=toc.app_version,
        )
        out.write_text(content, encoding="utf-8")
        print(f"✓ mkdocs.yml generated: {out} ({content.count(chr(10))} lines)")
        print(f"   To serve: uv run --group site mkdocs serve -f {out.name}")
    return out
