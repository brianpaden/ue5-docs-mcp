"""Rendering of Epic Developer Community document JSON blocks to Markdown."""

from __future__ import annotations

import html as html_lib
import json
import re
from collections import Counter
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field
from functools import cache
from typing import Any

from ue5_docs_mcp.scraper.deps import require_scrape_deps

Block = dict[str, Any]

SNIPPET_LANG: dict[str, str] = {
    "cpp_programming": "cpp",
    "java": "java",
    "config": "ini",
    "c_sharp": "csharp",
    "python": "python",
    "hlsl": "hlsl",
    "shell": "bash",
    "command_line": "shell",
    "console_output": "text",
    "blueprint": "text",
}

_CALLOUT_ALERT: dict[str, str] = {
    "info": "NOTE",
    "note": "NOTE",
    "tip": "TIP",
    "warning": "WARNING",
    "caution": "CAUTION",
    "danger": "CAUTION",
    "important": "IMPORTANT",
}

_SWITCH_LABELS: dict[str, str] = {
    "blueprint": "Blueprint",
    "blueprints": "Blueprint",
    "cpp": "C++",
    "c_plus_plus": "C++",
    "cpp_programming": "C++",
    "python": "Python",
}

_ATTR_RE = re.compile(r'([a-zA-Z0-9_-]+)\s*=\s*(?:"([^"]*)"|\'([^\']*)\')')
_BLOCK_LIGHTBOX_RE = re.compile(
    r"<block-lightbox\b([^>]*)>(?:.*?</block-lightbox>)?", re.IGNORECASE | re.DOTALL
)
_BLOCK_DIR_ITEM_RE = re.compile(
    r"<block-dir-item\b([^>]*)>(?:.*?</block-dir-item>)?", re.IGNORECASE | re.DOTALL
)
_BLOCK_VIDEO_RE = re.compile(
    r"<block-video\b([^>]*)>(?:.*?</block-video>)?", re.IGNORECASE | re.DOTALL
)
_BLOCK_EXT_VIDEO_RE = re.compile(
    r"<block-external-video\b([^>]*)>(?:.*?</block-external-video>)?",
    re.IGNORECASE | re.DOTALL,
)
_BLOCK_CALLOUT_RE = re.compile(
    r"<block-callout\b([^>]*)>(.*?)</block-callout>", re.IGNORECASE | re.DOTALL
)
_BLOCK_SNIPPET_RE = re.compile(
    r"<block-snippet\b([^>]*)>(.*?)</block-snippet>", re.IGNORECASE | re.DOTALL
)
_BLOCK_UNWRAP_RE = re.compile(
    r"</?block-(?:asyncgif|comparison-slider|slider-sequence|excerpt|dir|"
    r"switch|switch-option|switch-content|relative-link)\b[^>]*>",
    re.IGNORECASE,
)
_DOC_URL_MD_RE = re.compile(
    r"\]\(https?://dev\.epicgames\.com/documentation/"
    r"(?:[a-z]{2}-[a-z]{2}/)?unreal-engine/([^#?)\s/]+)(?:\?[^#)\s]*)?(#[^)\s]*)?\)",
    re.IGNORECASE,
)
_EPIC_DOC_RAW_URL_RE = re.compile(
    r"https?://dev\.epicgames\.com/documentation/"
    r"(?:[a-z]{2}-[a-z]{2}/)?unreal-engine/([^#?/\s]+)(?:\?[^#\s]*)?(#[^\s]*)?",
    re.IGNORECASE,
)
_OUTER_FENCE_RE = re.compile(r"^```[^\n]*\n?(.*?)\n?```$", re.DOTALL)


@dataclass
class RenderContext:
    hash_to_slug: dict[str, str] = field(default_factory=dict)
    slug_set: set[str] = field(default_factory=set)
    toc_children: dict[str, list[tuple[str, str]]] = field(default_factory=dict)
    current_slug: str = ""
    source_url: str = ""
    heading_offset: int = 0
    unknown_types: Counter[str] = field(default_factory=Counter)

    def with_heading_offset(self, offset: int) -> RenderContext:
        return RenderContext(
            hash_to_slug=self.hash_to_slug,
            slug_set=self.slug_set,
            toc_children=self.toc_children,
            current_slug=self.current_slug,
            source_url=self.source_url,
            heading_offset=offset,
            unknown_types=self.unknown_types,
        )


def _as_context(ctx: RenderContext | dict[str, str]) -> RenderContext:
    if isinstance(ctx, RenderContext):
        return ctx
    # Legacy dict[hash_id, rel_path] compatibility: normalize to bare slugs
    cleaned = {k: v.rsplit("/", 1)[-1].removesuffix(".md") for k, v in ctx.items() if v}
    return RenderContext(hash_to_slug=cleaned)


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


def _parse_attrs(raw_attrs: str) -> dict[str, str]:
    attrs: dict[str, str] = {}
    for key, dq, sq in _ATTR_RE.findall(raw_attrs):
        attrs[key.lower()] = html_lib.unescape(dq or sq)
    return attrs


def _preprocess_epic_html(raw_html: str) -> str:
    """Convert Epic custom ``<block-*>`` tags into standard HTML for markdownify."""
    if "<block-" not in raw_html.lower():
        return raw_html

    def sub_lightbox(m: re.Match[str]) -> str:
        attrs = _parse_attrs(m.group(1))
        src = html_lib.escape(attrs.get("src", ""), quote=True)
        alt = html_lib.escape(attrs.get("alt") or attrs.get("title") or "Image", quote=True)
        return f'<img src="{src}" alt="{alt}" />' if src else ""

    def sub_dir_item(m: re.Match[str]) -> str:
        attrs = _parse_attrs(m.group(1))
        name = html_lib.escape(attrs.get("page-name") or "Topic")
        href = html_lib.escape(attrs.get("href", ""), quote=True)
        desc = attrs.get("description", "").strip()
        link = f'<a href="{href}">{name}</a>' if href else name
        suffix = f" — {html_lib.escape(desc)}" if desc else ""
        return f"<p>- {link}{suffix}</p>"

    def sub_video(m: re.Match[str]) -> str:
        attrs = _parse_attrs(m.group(1))
        vid = attrs.get("video-id", "").strip()
        if not vid:
            return ""
        url = html_lib.escape(_video_url(vid), quote=True)
        return f'<p><a href="{url}">Video: {html_lib.escape(vid)}</a></p>'

    def sub_ext_video(m: re.Match[str]) -> str:
        attrs = _parse_attrs(m.group(1))
        url = attrs.get("original-url") or attrs.get("url") or ""
        if not url and attrs.get("provider", "").lower() == "youtube" and attrs.get("video-id"):
            url = f"https://www.youtube.com/watch?v={attrs['video-id']}"
        if not url:
            return ""
        caption = attrs.get("caption") or url
        return (
            f'<p><a href="{html_lib.escape(url, quote=True)}">'
            f"Video: {html_lib.escape(caption)}</a></p>"
        )

    def sub_callout(m: re.Match[str]) -> str:
        attrs = _parse_attrs(m.group(1))
        ctype = attrs.get("callout-type", "info").lower()
        alert = _CALLOUT_ALERT.get(ctype, "NOTE")
        inner = m.group(2).strip()
        return f"<blockquote><p>[!{alert}]</p>\n{inner}</blockquote>"

    def sub_snippet(m: re.Match[str]) -> str:
        attrs = _parse_attrs(m.group(1))
        stype = attrs.get("snippet-type", "")
        lang = SNIPPET_LANG.get(stype, stype or "text")
        code = m.group(2).strip("\r\n")
        img_src = attrs.get("snippet-img-src", "").strip()
        img_tag = (
            f'<p><img src="{html_lib.escape(img_src, quote=True)}" alt="Snippet diagram" /></p>\n'
            if img_src
            else ""
        )
        return f'{img_tag}<pre><code class="language-{html_lib.escape(lang)}">{code}</code></pre>'

    out = _BLOCK_LIGHTBOX_RE.sub(sub_lightbox, raw_html)
    out = _BLOCK_DIR_ITEM_RE.sub(sub_dir_item, out)
    out = _BLOCK_VIDEO_RE.sub(sub_video, out)
    out = _BLOCK_EXT_VIDEO_RE.sub(sub_ext_video, out)
    out = _BLOCK_CALLOUT_RE.sub(sub_callout, out)
    out = _BLOCK_SNIPPET_RE.sub(sub_snippet, out)
    out = _BLOCK_UNWRAP_RE.sub("", out)
    return out


@cache
def _markdownify() -> Callable[..., str]:
    require_scrape_deps()
    from markdownify import markdownify

    fn: Callable[..., str] = markdownify
    return fn


def html_to_markdown(html: str | None) -> str:
    if not html:
        return ""
    preprocessed = _preprocess_epic_html(html)
    return _markdownify()(preprocessed, heading_style="ATX").strip()


def is_hidden(block: Block) -> bool:
    return bool((block.get("settings") or {}).get("is_hidden"))


def make_image_url(block: Block, prefix: str = "") -> str:
    image = block.get(f"image{prefix}") or (block.get("image") if not prefix else None) or {}
    storage_key = (
        block.get(f"image{prefix}_storage_key")
        or (block.get("storage_key") if not prefix else None)
        or image.get("storage_key")
    )
    context = block.get("context") or image.get("context") or "documentation"
    if not storage_key:
        return ""
    return f"https://dev.epicgames.com/community/api/{context}/image/{storage_key}"


def _video_url(identifier: str) -> str:
    return f"https://dev.epicgames.com/community/api/cms/videos/{identifier}/embed.html"


def localize_doc_links(md: str, slug_set: set[str]) -> str:
    """Rewrite absolute Epic documentation links to relative ``<slug>.md`` when in corpus."""
    if not slug_set:
        return md

    def repl(m: re.Match[str]) -> str:
        raw_slug = m.group(1)
        anchor = m.group(2) or ""
        norm = safe_file_segment(raw_slug)
        if norm in slug_set:
            return f"]({norm}.md{anchor})"
        return m.group(0)

    return _DOC_URL_MD_RE.sub(repl, md)


def _resolve_doc_url(url: str, ctx: RenderContext) -> str:
    m = _EPIC_DOC_RAW_URL_RE.match(url.strip())
    if m:
        norm = safe_file_segment(m.group(1))
        anchor = m.group(2) or ""
        if not ctx.slug_set or norm in ctx.slug_set:
            return f"{norm}.md{anchor}"
    return url.strip()


# ---------------------------------------------------------------------------
# Block -> Markdown
# ---------------------------------------------------------------------------


def _render_document_list(block: Block, ctx: RenderContext) -> str:
    items = block.get("items") or []
    if items:
        doc_lines: list[str] = []
        for item in items:
            if not isinstance(item, dict):
                continue
            title = normalize_ws(str(item.get("title") or "Document"))
            desc = normalize_ws(str(item.get("description") or ""))
            url = str(item.get("document_url") or "")
            item_hash = item.get("document_hash_id")
            target = ""
            if url:
                target = _resolve_doc_url(url, ctx)
            elif item_hash and item_hash in ctx.hash_to_slug:
                target = f"{ctx.hash_to_slug[item_hash]}.md"
            link = f"[{title}]({target})" if target else title
            doc_lines.append(f"- {link} — {desc}" if desc else f"- {link}")
        if doc_lines:
            return "\n".join(doc_lines)

    doc_hash = block.get("document_hash_id")
    if doc_hash:
        target_slug = ctx.hash_to_slug.get(doc_hash, "")
        if target_slug and target_slug == ctx.current_slug:
            children = ctx.toc_children.get(ctx.current_slug) or []
            if children:
                return "\n".join(f"- [{t}]({s}.md)" for t, s in children)
        doc_title = normalize_ws(str(block.get("title") or "Related Document"))
        return f"- [{doc_title}]({target_slug}.md)" if target_slug else f"- {doc_title}"
    return ""


def _render_code_snippet(block: Block, ctx: RenderContext) -> str:
    raw_code = html_lib.unescape(str(block.get("code_preview") or ""))
    # Some snippets arrive wrapped in inline triple-backticks (e.g. ```RunUAT...```).
    stripped = raw_code.strip()
    m_outer = _OUTER_FENCE_RE.match(stripped)
    if m_outer and stripped.count("```") == 2:
        raw_code = m_outer.group(1)

    stype = str(block.get("snippet_type") or "")
    lang = SNIPPET_LANG.get(stype, stype or "")
    code_body = raw_code.strip("\r\n")
    preview_lines = code_body.count("\n") + 1 if code_body else 0
    loc = int(block.get("lines_of_code") or preview_lines)

    parts: list[str] = []
    title = normalize_ws(str(block.get("title") or ""))
    desc = html_to_markdown(block.get("description"))
    if title:
        parts.append(f"**{title}**")
    if desc:
        parts.append(desc)
    if stype == "blueprint":
        parts.append("_Blueprint graph snippet:_")

    parts.append(f"```{lang}\n{code_body}\n```")
    if loc > preview_lines > 0:
        src_hint = f" — see [source]({ctx.source_url})" if ctx.source_url else ""
        parts.append(f"<!-- truncated: {preview_lines} of {loc} lines -->{src_hint}")
    return "\n\n".join(parts)


def _render_callout(block: Block, ctx: RenderContext) -> str:
    ctype = str(block.get("callout_type") or "info").lower()
    alert = _CALLOUT_ALERT.get(ctype, "NOTE")
    inner = render_blocks(block.get("blocks") or [], ctx)
    if not inner:
        return ""
    quoted = [f"> [!{alert}]"]
    for line in inner.splitlines():
        quoted.append(f"> {line}" if line.strip() else ">")
    return "\n".join(quoted)


def _render_switch(block: Block, ctx: RenderContext) -> str:
    switchable = block.get("switchable_blocks") or {}
    if not isinstance(switchable, dict):
        return ""
    tab_level = min(6, 3 + ctx.heading_offset)
    inner_ctx = ctx.with_heading_offset(max(ctx.heading_offset + 1, tab_level - 1))
    sections: list[str] = []
    for key, tab_blocks in switchable.items():
        if not isinstance(tab_blocks, list):
            continue
        rendered = render_blocks(tab_blocks, inner_ctx)
        if not rendered:
            continue
        label = _SWITCH_LABELS.get(str(key).lower(), str(key).replace("_", " ").title())
        sections.append(f"{'#' * tab_level} {label}\n\n{rendered}")
    return "\n\n".join(sections)


def _render_comparison_slider(block: Block) -> str:
    out: list[str] = []
    for side, default_label in (("_left", "Before"), ("_right", "After")):
        url = make_image_url(block, prefix=side)
        caption = normalize_ws(str(block.get(f"caption{side}") or default_label))
        if url:
            out.append(f"![{caption}]({url})\n\n_{caption}_")
    return "\n\n".join(out)


def _render_sequence_slider(block: Block) -> str:
    out: list[str] = []
    caption = normalize_ws(str(block.get("caption") or ""))
    if caption:
        out.append(f"_{caption}_")
    imgs: list[str] = []
    for idx, img in enumerate(block.get("images") or [], start=1):
        if not isinstance(img, dict):
            continue
        url = make_image_url(img)
        alt = normalize_ws(str(img.get("alt_text") or img.get("caption") or f"Step {idx}"))
        if url:
            imgs.append(f"{idx}. ![{alt}]({url})")
    if imgs:
        out.append("\n".join(imgs))
    return "\n\n".join(out)


def _render_glossary(block: Block, ctx: RenderContext) -> str:
    out: list[str] = []
    for term in block.get("glossary_terms") or []:
        if not isinstance(term, dict):
            continue
        title = normalize_ws(str(term.get("title") or ""))
        body = render_blocks(term.get("blocks") or [], ctx)
        if title and body:
            out.append(f"- **{title}**: {normalize_ws(body)}")
        elif title:
            out.append(f"- **{title}**")
    return "\n".join(out)


def inline_from_blocks(
    blocks: Iterable[Block], hash_to_path: RenderContext | dict[str, str]
) -> str:
    ctx = _as_context(hash_to_path)
    parts: list[str] = []
    for b in blocks:
        if not isinstance(b, dict) or is_hidden(b):
            continue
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
            rendered = _render_document_list(b, ctx)
            if rendered:
                parts.append(normalize_ws(rendered))
        elif t == "enhanced_list":
            for item in b.get("items") or []:
                if isinstance(item, list):
                    text = inline_from_blocks(item, ctx)
                    if text:
                        parts.append(text)
        else:
            rendered = block_to_markdown(b, ctx)
            if rendered:
                parts.append(normalize_ws(rendered))
    return normalize_ws(" ".join(parts))


def _escape_table_pipes(text: str) -> str:
    return re.sub(r"(?<!\\)\|", r"\|", text)


def table_to_markdown(rows: list[Any], hash_to_path: RenderContext | dict[str, str]) -> str:
    ctx = _as_context(hash_to_path)
    rendered: list[list[str]] = []
    for row in rows or []:
        rendered.append(
            [
                _escape_table_pipes(
                    inline_from_blocks(cell or [], ctx).replace("\n", "<br>").strip()
                )
                or " "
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


def block_to_markdown(block: Block, hash_to_path: RenderContext | dict[str, str]) -> str:
    if not isinstance(block, dict) or is_hidden(block):
        return ""
    ctx = _as_context(hash_to_path)
    btype = block.get("type")

    if btype == "header":
        level = max(1, min(int(block.get("level") or 2) + ctx.heading_offset, 6))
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
    if btype == "external_video":
        url = str(block.get("original_url") or block.get("url") or "")
        caption = normalize_ws(str(block.get("caption") or "External Video"))
        return f"[Video: {caption}]({url})" if url else ""
    if btype == "enhanced_list":
        ordered = (block.get("style") or "unordered") == "ordered"
        list_lines: list[str] = []
        for idx, item in enumerate(block.get("items") or [], start=1):
            text = inline_from_blocks(item or [], ctx)
            if text:
                list_lines.append(f"{idx}. {text}" if ordered else f"- {text}")
        return "\n".join(list_lines)
    if btype == "document_list":
        return _render_document_list(block, ctx)
    if btype == "enhanced_table":
        return table_to_markdown(block.get("rows") or [], ctx)
    if btype == "enhanced_table_header":
        return normalize_ws(html_to_markdown(block.get("content") or ""))
    if btype == "callout":
        return _render_callout(block, ctx)
    if btype == "include":
        return render_blocks(block.get("blocks") or [], ctx)
    if btype == "switch":
        return _render_switch(block, ctx)
    if btype == "code_snippet":
        return _render_code_snippet(block, ctx)
    if btype == "comparison_slider":
        return _render_comparison_slider(block)
    if btype == "sequence_slider":
        return _render_sequence_slider(block)
    if btype == "attachment":
        att = block.get("attachment") or {}
        url = str(att.get("original_url") or "")
        name = str(att.get("file_name") or "Attachment")
        size = int(att.get("file_size") or 0)
        size_mb = f" ({size / (1024 * 1024):.1f} MB)" if size > 0 else ""
        caption = normalize_ws(str(block.get("caption") or ""))
        link = f"[Download: {name}{size_mb}]({url})" if url else f"{name}{size_mb}"
        return f"{link}\n\n_{caption}_" if caption else link
    if btype == "glossary":
        return _render_glossary(block, ctx)

    # Fallback for genuinely unknown block types.
    ctx.unknown_types[str(btype or "unknown")] += 1
    return f"```json\n{json.dumps(block, ensure_ascii=False, indent=2)}\n```"


def render_blocks(blocks: Iterable[Block], ctx: RenderContext) -> str:
    rendered = [block_to_markdown(block, ctx) for block in blocks]
    return "\n\n".join(b for b in rendered if b and b.strip())


def render_document(
    doc: dict[str, Any],
    *,
    page_path: str,
    app_version: str,
    ctx: RenderContext,
    fallback_title: str = "",
) -> str:
    """Render a full Epic ``document.json`` payload to a Markdown file string."""
    title = normalize_ws(str(doc.get("title") or fallback_title or "Untitled"))
    source_url = ctx.source_url or f"https://dev.epicgames.com/documentation/{page_path}"
    page_ctx = RenderContext(
        hash_to_slug=ctx.hash_to_slug,
        slug_set=ctx.slug_set,
        toc_children=ctx.toc_children,
        current_slug=ctx.current_slug,
        source_url=source_url,
        heading_offset=0,
        unknown_types=ctx.unknown_types,
    )

    body = render_blocks(doc.get("blocks") or [], page_ctx)
    desc = normalize_ws(html_to_markdown(doc.get("description")))
    if desc and desc.lower() not in body.lower():
        body = f"{desc}\n\n{body}" if body else desc

    body = localize_doc_links(body, ctx.slug_set)
    return (
        f"# {title}\n\n"
        f"> Source: {source_url}\n\n"
        f"> Application Version: {app_version or 'default'}\n\n"
        f"{body}\n"
    )
