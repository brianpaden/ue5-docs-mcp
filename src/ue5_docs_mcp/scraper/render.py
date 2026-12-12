"""Rendering of Epic Developer Community document JSON blocks to Markdown."""

from __future__ import annotations

import json
import re
from collections.abc import Callable, Iterable
from functools import cache
from typing import Any

from ue5_docs_mcp.scraper.deps import require_scrape_deps

Block = dict[str, Any]


# ---------------------------------------------------------------------------
# Text / path helpers
# ---------------------------------------------------------------------------


def normalize_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text.replace("\xa0", " ")).strip()


def safe_file_segment(seg: str) -> str:
    seg = seg.strip().lower()
    seg = re.sub(r"[^a-z0-9._-]+", "-", seg)
    seg = re.sub(r"-{2,}", "-", seg).strip("-")
    return seg or "untitled"


def rel_markdown_path(page_path: str, locale: str, app_slug: str, slug: str) -> str:
    """Map a ``locale/app/.../slug`` page path to ``locale/app/slug.md``."""
    parts = [p for p in page_path.strip("/").split("/") if p]
    if len(parts) >= 3:
        return (
            f"{safe_file_segment(parts[0])}/{safe_file_segment(parts[1])}/"
            f"{safe_file_segment(parts[-1])}.md"
        )
    return f"{safe_file_segment(locale)}/{safe_file_segment(app_slug)}/{safe_file_segment(slug)}.md"


@cache
def _markdownify() -> Callable[..., str]:
    require_scrape_deps()
    from markdownify import markdownify

    fn: Callable[..., str] = markdownify
    return fn


def html_to_markdown(html: str | None) -> str:
    if not html:
        return ""
    return _markdownify()(html, heading_style="ATX").strip()


def is_hidden(block: Block) -> bool:
    return bool((block.get("settings") or {}).get("is_hidden"))


def make_image_url(block: Block) -> str:
    image = block.get("image") or {}
    storage_key = block.get("storage_key") or image.get("storage_key")
    context = block.get("context") or image.get("context") or "documentation"
    if not storage_key:
        return ""
    return f"https://dev.epicgames.com/community/api/{context}/image/{storage_key}"


def _video_url(identifier: str) -> str:
    return f"https://dev.epicgames.com/community/api/cms/videos/{identifier}/embed.html"


# ---------------------------------------------------------------------------
# Block -> Markdown
# ---------------------------------------------------------------------------


def inline_from_blocks(blocks: Iterable[Block], hash_to_path: dict[str, str]) -> str:
    parts: list[str] = []
    for b in blocks:
        t = b.get("type")
        if t in {"paragraph", "header", "enhanced_table_header"}:
            txt = html_to_markdown(b.get("content") or b.get("content_html") or "")
            if txt:
                parts.append(normalize_ws(txt))
        elif t == "markdown":
            txt = html_to_markdown(b.get("content_html") or b.get("content") or "")
            if txt:
                parts.append(normalize_ws(txt))
        elif t == "image":
            img = make_image_url(b)
            alt = normalize_ws(b.get("alt_text") or b.get("caption") or "Image")
            if img:
                parts.append(f"![{alt}]({img})")
        elif t == "video":
            identifier = (b.get("video") or {}).get("identifier") or b.get("video_id") or ""
            if identifier:
                parts.append(f"[Video: {identifier}]({_video_url(identifier)})")
        elif t == "document_list":
            doc_hash = b.get("document_hash_id")
            title = b.get("title") or "Related Document"
            if doc_hash:
                link = hash_to_path.get(doc_hash, "")
                parts.append(f"[{title}]({link})" if link else f"[{title}]")
        elif t == "enhanced_list":
            # Flatten nested lists in inline contexts.
            for item in b.get("items") or []:
                if isinstance(item, list):
                    text = inline_from_blocks(item, hash_to_path)
                    if text:
                        parts.append(text)
    return normalize_ws(" ".join(parts))


def table_to_markdown(rows: list[Any], hash_to_path: dict[str, str]) -> str:
    rendered: list[list[str]] = []
    for row in rows or []:
        rendered.append(
            [
                inline_from_blocks(cell or [], hash_to_path).replace("\n", "<br>").strip() or " "
                for cell in row or []
            ]
        )
    if not rendered:
        return ""
    width = max(len(r) for r in rendered)
    rendered = [r + [" "] * (width - len(r)) for r in rendered]
    lines = [
        "| " + " | ".join(rendered[0]) + " |",
        "| " + " | ".join(["---"] * width) + " |",
    ]
    lines.extend("| " + " | ".join(r) + " |" for r in rendered[1:])
    return "\n".join(lines)


def block_to_markdown(block: Block, hash_to_path: dict[str, str]) -> str:
    if is_hidden(block):
        return ""
    btype = block.get("type")
    if btype == "header":
        level = max(1, min(int(block.get("level") or 2), 6))
        text = html_to_markdown(block.get("content") or "")
        return f"{'#' * level} {normalize_ws(text)}".strip()
    if btype == "paragraph":
        return html_to_markdown(block.get("content") or "")
    if btype == "markdown":
        return html_to_markdown(block.get("content_html") or block.get("content") or "")
    if btype == "image":
        image_url = make_image_url(block)
        alt = normalize_ws(block.get("alt_text") or "Image")
        caption = normalize_ws(block.get("caption") or "")
        out = f"![{alt}]({image_url})" if image_url else f"![{alt}]()"
        if caption:
            out += f"\n\n_{caption}_"
        return out
    if btype == "video":
        identifier = (block.get("video") or {}).get("identifier") or block.get("video_id") or ""
        return f"[Video: {identifier}]({_video_url(identifier)})" if identifier else ""
    if btype == "enhanced_list":
        ordered = (block.get("style") or "unordered") == "ordered"
        list_lines: list[str] = []
        for idx, item in enumerate(block.get("items") or [], start=1):
            text = inline_from_blocks(item or [], hash_to_path)
            if text:
                list_lines.append(f"{idx}. {text}" if ordered else f"- {text}")
        return "\n".join(list_lines)
    if btype == "document_list":
        doc_hash = block.get("document_hash_id")
        if doc_hash:
            target = hash_to_path.get(doc_hash, "")
            doc_title = block.get("title") or "Related Document"
            return f"- [{doc_title}]({target})" if target else f"- {doc_title}"
        doc_lines: list[str] = []
        for item in block.get("items") or []:
            if isinstance(item, dict):
                title = item.get("title") or "Document"
                item_hash = item.get("document_hash_id")
                target = hash_to_path.get(item_hash, "") if item_hash else ""
                doc_lines.append(f"- [{title}]({target})" if target else f"- {title}")
        return "\n".join(doc_lines)
    if btype == "enhanced_table":
        return table_to_markdown(block.get("rows") or [], hash_to_path)
    if btype == "enhanced_table_header":
        return normalize_ws(html_to_markdown(block.get("content") or ""))
    # Fallback for unknown block types.
    if "content" in block:
        return html_to_markdown(block.get("content") or "")
    if "content_html" in block:
        return html_to_markdown(block.get("content_html") or "")
    return f"```json\n{json.dumps(block, ensure_ascii=False, indent=2)}\n```"
