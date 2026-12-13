"""Source (raw JSON) and rendered (Markdown) content inventories for fidelity audits."""

from __future__ import annotations

import html as html_lib
import json
import re
from collections import Counter
from dataclasses import dataclass, field
from html.parser import HTMLParser
from typing import Any

_WORD_RE = re.compile(r"[a-z0-9_]+")
_HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
_FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
_IMAGE_MD_RE = re.compile(r"!\[[^\]]*\]\(([^)]*)\)")
_VIDEO_MD_RE = re.compile(r"\[Video:\s*([^\]]+)\]\(([^)]+)\)")
_LINK_MD_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
_CALLOUT_MD_RE = re.compile(r"^>\s*\[!(NOTE|TIP|WARNING|CAUTION|IMPORTANT)\]", re.IGNORECASE)
_HTML_TAG_RE = re.compile(r"<(?!br\s*/?>)(/?[a-zA-Z][a-zA-Z0-9]*)\b[^>]*>")
_STORAGE_KEY_RE = re.compile(r"/images?/([A-Za-z0-9-]+)")
_CMS_VIDEO_RE = re.compile(r"/cms/videos/([^/]+)/")
_META_LINE_RE = re.compile(r"^>\s*(Source|Application Version):", re.IGNORECASE)
_TRUNCATED_MARKER_RE = re.compile(r"<!--\s*truncated:", re.IGNORECASE)
_UNESCAPED_PIPE_RE = re.compile(r"(?<!\\)\|")

_IGNORED_TOP_LEVEL_KEYS = {
    "title",
    "blocks",
    "id",
    "hash_id",
    "slug",
    "seo_slug",
    "seo_title",
    "seo_description",
    "created_at",
    "updated_at",
    "published_at",
    "settings",
    "application_version",
    "locale",
    "page_path",
    "all_versions",
    "breadcrumbs",
    "document_hash_id",
    "application_families",
    "applications",
    "entitlement",
    "readiness",
    "revision_hash_id",
    "revision_id",
    "source",
    "views_count",
    "document_type",
    "thumbnail_image",
    "banner_image",
    "tags",
    "related_documents",
    "prereq_documents",
}

_AGNOSTIC_SKIP_KEYS = {
    "id",
    "hash_id",
    "slug",
    "seo_slug",
    "seo_title",
    "seo_description",
    "storage_key",
    "image_left_storage_key",
    "image_right_storage_key",
    "context",
    "type",
    "settings",
    "created_at",
    "updated_at",
    "published_at",
    "file_name",
    "file_size",
    "content_type",
    "width",
    "height",
    "url_signature",
    "excerpt_id",
    "excerpt_assignment_id",
    "excerpt_hash_id",
    "image_id",
    "image_left_id",
    "image_right_id",
    "attachment_id",
    "lines_of_code",
    "snippet_type",
    "callout_type",
    "switch_type",
    "style",
    "level",
    "autoplay",
    "document_hash_id",
    "application_version",
    "locale",
    "page_path",
    "all_versions",
    "original_url",
    "url",
    "alt_text",
    "document_url",
    "has_live_revision",
    "status",
    "thumbnail_storage_key",
    "document_id",
    "list_type",
    "application_families",
    "applications",
    "entitlement",
    "readiness",
    "revision_hash_id",
    "revision_id",
    "source",
    "views_count",
    "document_type",
    "thumbnail_image",
    "banner_image",
    "tags",
    "related_documents",
    "prereq_documents",
}


class _HtmlExtractor(HTMLParser):
    """Extract visible text and ``<a href>`` URLs from HTML fragments."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.text_parts: list[str] = []
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "a":
            for k, v in attrs:
                if k.lower() == "href" and v:
                    self.links.append(v.strip())
        elif tag.lower() in {"br", "p", "div", "li", "td", "th"}:
            self.text_parts.append(" ")

    def handle_data(self, data: str) -> None:
        self.text_parts.append(data)


def parse_html_fragment(fragment: str) -> tuple[str, list[str]]:
    """Return ``(plain_text, hrefs)`` from an HTML fragment."""
    if not fragment:
        return "", []
    parser = _HtmlExtractor()
    parser.feed(fragment)
    parser.close()
    return " ".join(parser.text_parts), parser.links


def tokenize_words(text: str) -> list[str]:
    """Normalize text into lowercase alphanumeric/underscore word tokens."""
    if not text:
        return []
    return _WORD_RE.findall(html_lib.unescape(text).lower())


@dataclass
class CodeInfo:
    snippet_type: str
    lines_of_code: int
    preview_lines: int
    truncated: bool


@dataclass
class Inventory:
    text_words: Counter[str] = field(default_factory=Counter)
    agnostic_words: Counter[str] = field(default_factory=Counter)
    headings: list[str] = field(default_factory=list)
    image_keys: set[str] = field(default_factory=set)
    video_ids: set[str] = field(default_factory=set)
    code_blocks: list[CodeInfo] = field(default_factory=list)
    tables: int = 0
    table_cells: int = 0
    broken_table_rows: int = 0
    links: set[str] = field(default_factory=set)
    callouts: int = 0
    tabs: int = 0
    attachments: int = 0
    glossary_terms: int = 0
    top_level_fields: set[str] = field(default_factory=set)
    unknown_types: Counter[str] = field(default_factory=Counter)
    json_fallback_blocks: int = 0
    raw_html_tags: int = 0


def _is_hidden(block: dict[str, Any]) -> bool:
    return bool((block.get("settings") or {}).get("is_hidden"))


def _add_html_text(inv: Inventory, fragment: str | None) -> None:
    if not fragment:
        return
    plain, hrefs = parse_html_fragment(fragment)
    inv.text_words.update(tokenize_words(plain))
    inv.links.update(hrefs)


def _walk_source_block(block: dict[str, Any], inv: Inventory) -> None:
    if not isinstance(block, dict) or _is_hidden(block):
        return
    btype = str(block.get("type") or "")

    if btype in {"paragraph", "enhanced_table_header"}:
        _add_html_text(inv, block.get("content") or block.get("content_html"))
    elif btype == "header":
        plain, hrefs = parse_html_fragment(str(block.get("content") or ""))
        heading_text = " ".join(plain.split())
        if heading_text:
            inv.headings.append(heading_text)
        inv.text_words.update(tokenize_words(plain))
        inv.links.update(hrefs)
    elif btype == "markdown":
        raw_md_html = str(block.get("content_html") or block.get("content") or "")
        if "<block-" in raw_md_html.lower():
            from ue5_docs_mcp.scraper.render import _preprocess_epic_html

            raw_md_html = _preprocess_epic_html(raw_md_html)
            for m_img in re.finditer(r'<img\b[^>]*\bsrc="([^"]+)"', raw_md_html, re.I):
                inv.image_keys.add(_extract_image_key(m_img.group(1)))
            for m_vid in re.finditer(r"/cms/videos/([^/]+)/", raw_md_html):
                inv.video_ids.add(m_vid.group(1))
            inv.callouts += len(
                re.findall(r"\[!(?:NOTE|TIP|WARNING|CAUTION|IMPORTANT)\]", raw_md_html)
            )
        _add_html_text(inv, raw_md_html)
    elif btype == "image":
        key = block.get("storage_key") or (block.get("image") or {}).get("storage_key")
        if key:
            inv.image_keys.add(str(key))
        _add_html_text(inv, block.get("caption"))
    elif btype == "video":
        vid = (block.get("video") or {}).get("identifier") or block.get("video_id")
        if vid:
            inv.video_ids.add(str(vid))
        _add_html_text(inv, block.get("caption"))
    elif btype == "external_video":
        url = block.get("original_url") or block.get("url")
        if url:
            inv.video_ids.add(str(url))
        _add_html_text(inv, block.get("caption"))
    elif btype == "enhanced_list":
        for item in block.get("items") or []:
            if isinstance(item, list):
                for sub in item:
                    if isinstance(sub, dict):
                        _walk_source_block(sub, inv)
    elif btype == "document_list":
        if block.get("title"):
            inv.text_words.update(tokenize_words(str(block["title"])))
        for item in block.get("items") or []:
            if isinstance(item, dict):
                if item.get("title"):
                    inv.text_words.update(tokenize_words(str(item["title"])))
                if item.get("description"):
                    inv.text_words.update(tokenize_words(str(item["description"])))
                if item.get("document_url"):
                    inv.links.add(str(item["document_url"]).strip())
    elif btype == "enhanced_table":
        rows = block.get("rows") or []
        inv.tables += 1
        for row in rows:
            if not isinstance(row, list):
                continue
            inv.table_cells += len(row)
            for cell in row:
                if isinstance(cell, list):
                    for sub in cell:
                        if isinstance(sub, dict):
                            _walk_source_block(sub, inv)
    elif btype == "callout":
        inv.callouts += 1
        for sub in block.get("blocks") or []:
            if isinstance(sub, dict):
                _walk_source_block(sub, inv)
    elif btype == "include":
        for sub in block.get("blocks") or []:
            if isinstance(sub, dict):
                _walk_source_block(sub, inv)
    elif btype == "switch":
        switchable = block.get("switchable_blocks") or {}
        if isinstance(switchable, dict):
            inv.tabs += len(switchable)
            for tab_blocks in switchable.values():
                if isinstance(tab_blocks, list):
                    for sub in tab_blocks:
                        if isinstance(sub, dict):
                            _walk_source_block(sub, inv)
    elif btype == "code_snippet":
        preview = html_lib.unescape(str(block.get("code_preview") or ""))
        preview_lines = preview.count("\n") + 1 if preview else 0
        loc = int(block.get("lines_of_code") or preview_lines)
        inv.code_blocks.append(
            CodeInfo(
                snippet_type=str(block.get("snippet_type") or ""),
                lines_of_code=loc,
                preview_lines=preview_lines,
                truncated=loc > preview_lines > 0 or (loc > 0 and preview_lines == 0),
            )
        )
        if block.get("title"):
            inv.text_words.update(tokenize_words(str(block["title"])))
        if block.get("description"):
            _add_html_text(inv, str(block["description"]))
    elif btype == "comparison_slider":
        for side in ("left", "right"):
            key = block.get(f"image_{side}_storage_key") or (block.get(f"image_{side}") or {}).get(
                "storage_key"
            )
            if key:
                inv.image_keys.add(str(key))
            _add_html_text(inv, block.get(f"caption_{side}"))
    elif btype == "sequence_slider":
        _add_html_text(inv, block.get("caption"))
        for img in block.get("images") or []:
            if isinstance(img, dict):
                key = img.get("storage_key") or (img.get("image") or {}).get("storage_key")
                if key:
                    inv.image_keys.add(str(key))
    elif btype == "attachment":
        inv.attachments += 1
        _add_html_text(inv, block.get("caption"))
    elif btype == "glossary":
        terms = block.get("glossary_terms") or []
        inv.glossary_terms += len(terms)
        for term in terms:
            if isinstance(term, dict):
                if term.get("title"):
                    inv.text_words.update(tokenize_words(str(term["title"])))
                for sub in term.get("blocks") or []:
                    if isinstance(sub, dict):
                        _walk_source_block(sub, inv)
    else:
        inv.unknown_types[btype or "missing"] += 1
        if "content" in block:
            _add_html_text(inv, str(block["content"]))
        if "content_html" in block:
            _add_html_text(inv, str(block["content_html"]))


def _harvest_agnostic(obj: Any, out: Counter[str]) -> None:
    """Schema-agnostic word harvester that skips hidden blocks and boilerplate keys."""
    if isinstance(obj, dict):
        if _is_hidden(obj):
            return
        for key, val in obj.items():
            if key in _AGNOSTIC_SKIP_KEYS:
                continue
            if isinstance(val, str):
                if val.startswith(("http://", "https://")):
                    continue
                plain, _ = parse_html_fragment(val)
                out.update(tokenize_words(plain))
            else:
                _harvest_agnostic(val, out)
    elif isinstance(obj, list):
        for item in obj:
            _harvest_agnostic(item, out)


def source_inventory(doc: dict[str, Any]) -> Inventory:
    """Build a source inventory from a raw Epic ``document.json`` payload."""
    inv = Inventory()

    for key, val in doc.items():
        if key in _IGNORED_TOP_LEVEL_KEYS or not val:
            continue
        inv.top_level_fields.add(key)
        if isinstance(val, str):
            _add_html_text(inv, val)

    for block in doc.get("blocks") or []:
        if isinstance(block, dict):
            _walk_source_block(block, inv)

    _harvest_agnostic(
        {k: v for k, v in doc.items() if k not in _IGNORED_TOP_LEVEL_KEYS or k == "blocks"},
        inv.agnostic_words,
    )
    return inv


def _extract_image_key(url: str) -> str:
    m = _STORAGE_KEY_RE.search(url)
    return m.group(1) if m else url.strip()


def _extract_video_id(label: str, url: str) -> str:
    m = _CMS_VIDEO_RE.search(url)
    if m:
        return m.group(1)
    if url.startswith(("http://", "https://")):
        return url.strip()
    return label.strip()


def _strip_md_syntax(line: str) -> str:
    text = _IMAGE_MD_RE.sub(" ", line)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = _HTML_TAG_RE.sub(" ", text)
    return text


def rendered_inventory(markdown: str) -> Inventory:
    """Build a rendered inventory from a scraped/rendered Markdown document."""
    inv = Inventory()
    lines = markdown.splitlines()

    # Strip the scraper's top header (# Title, > Source:, > Application Version:)
    start_idx = 0
    for idx, line in enumerate(lines[:10]):
        s = line.strip()
        if idx == 0 and s.startswith("# "):
            start_idx = idx + 1
        elif _META_LINE_RE.match(s) or not s:
            start_idx = max(start_idx, idx + 1)
        else:
            break

    body_lines = lines[start_idx:]
    in_fence = False
    fence_char = ""
    fence_len = 0
    fence_lang = ""
    fence_buf: list[str] = []

    prose_lines: list[str] = []
    table_cols: int | None = None

    def flush_fence() -> None:
        code_text = "\n".join(fence_buf)
        if fence_lang.lower() == "json":
            try:
                parsed = json.loads(code_text)
                if isinstance(parsed, dict) and "type" in parsed:
                    inv.json_fallback_blocks += 1
                    inv.unknown_types[str(parsed.get("type") or "unknown")] += 1
                    return
            except ValueError:
                pass
        line_count = len(fence_buf)
        inv.code_blocks.append(
            CodeInfo(
                snippet_type=fence_lang,
                lines_of_code=line_count,
                preview_lines=line_count,
                truncated=bool(_TRUNCATED_MARKER_RE.search(code_text)),
            )
        )

    for idx, line in enumerate(body_lines):
        m_fence = _FENCE_RE.match(line)
        if m_fence:
            marker = m_fence.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
                fence_lang = m_fence.group(2).strip()
                fence_buf = []
                table_cols = None
                continue
            if marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False
                flush_fence()
                # Check if the very next non-empty line has a truncation marker
                for nxt in body_lines[idx + 1 : idx + 3]:
                    if _TRUNCATED_MARKER_RE.search(nxt) and inv.code_blocks:
                        inv.code_blocks[-1].truncated = True
                        break
                continue

        if in_fence:
            fence_buf.append(line)
            continue

        stripped = line.strip()

        if _CALLOUT_MD_RE.match(stripped):
            inv.callouts += 1

        # Pipe tables
        if stripped.startswith("|") and stripped.endswith("|") and len(stripped) >= 2:
            cols = len(_UNESCAPED_PIPE_RE.findall(stripped)) - 1
            if table_cols is None:
                inv.tables += 1
                table_cols = cols
                inv.table_cells += cols
            elif re.fullmatch(r"[\s|:-]+", stripped):
                pass  # separator row
            else:
                inv.table_cells += cols
                if cols != table_cols:
                    inv.broken_table_rows += 1
        else:
            table_cols = None

        m_head = _HEADING_RE.match(line)
        if m_head:
            heading_txt = re.sub(r"\s+", " ", _strip_md_syntax(m_head.group(2))).strip()
            if heading_txt:
                inv.headings.append(heading_txt)

        for img_url in _IMAGE_MD_RE.findall(line):
            if img_url.strip():
                inv.image_keys.add(_extract_image_key(img_url))

        for label, vid_url in _VIDEO_MD_RE.findall(line):
            inv.video_ids.add(_extract_video_id(label, vid_url))

        for href in _LINK_MD_RE.findall(line):
            if not re.search(r"/cms/videos/|/embed\.html$", href):
                inv.links.add(href.strip())

        inv.raw_html_tags += len(_HTML_TAG_RE.findall(line))
        prose_lines.append(_strip_md_syntax(line))

    inv.text_words.update(tokenize_words("\n".join(prose_lines)))
    return inv
