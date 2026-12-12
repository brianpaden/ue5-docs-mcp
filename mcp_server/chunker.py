"""Header-aware Markdown chunker and section extractor for UE5 docs."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import List, Optional, Tuple


_HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
_FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
_SOURCE_RE = re.compile(r"^>\s*Source:\s*(\S+)", re.IGNORECASE)
_VERSION_RE = re.compile(r"^>\s*Application Version:\s*(.+)", re.IGNORECASE)


@dataclass
class DocMetadata:
    title: str
    source_url: str
    app_version: str


@dataclass
class MarkdownChunk:
    chunk_index: int
    heading_path: str
    text: str


def parse_doc_metadata(markdown: str, fallback_title: str = "") -> DocMetadata:
    """Extract title, source URL, and application version from scraped doc header."""
    title = ""
    source_url = ""
    app_version = ""

    for line in markdown.splitlines()[:15]:
        stripped = line.strip()
        if not title and stripped.startswith("# "):
            title = stripped[2:].strip()
            continue
        m_src = _SOURCE_RE.match(stripped)
        if m_src and not source_url:
            source_url = m_src.group(1).strip()
            continue
        m_ver = _VERSION_RE.match(stripped)
        if m_ver and not app_version:
            app_version = m_ver.group(1).strip()
            continue

    return DocMetadata(
        title=title or fallback_title or "Untitled",
        source_url=source_url,
        app_version=app_version,
    )


def _split_into_sections(markdown: str) -> List[Tuple[str, str]]:
    """Split Markdown into (heading_path, body_text) sections, preserving code fences."""
    lines = markdown.splitlines()
    sections: List[Tuple[str, str]] = []
    heading_stack: List[Tuple[int, str]] = []
    current_lines: List[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0

    def flush() -> None:
        text = "\n".join(current_lines).strip()
        if not text:
            return
        # Drop boilerplate metadata blockquotes at top of file
        cleaned = []
        for ln in text.splitlines():
            if _SOURCE_RE.match(ln.strip()) or _VERSION_RE.match(ln.strip()):
                continue
            cleaned.append(ln)
        body = "\n".join(cleaned).strip()
        if body:
            path = " > ".join(h for _, h in heading_stack) if heading_stack else "Overview"
            sections.append((path, body))

    for line in lines:
        m_fence = _FENCE_RE.match(line)
        if m_fence:
            marker = m_fence.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False
            current_lines.append(line)
            continue

        if not in_fence:
            m_head = _HEADING_RE.match(line)
            if m_head:
                level = len(m_head.group(1))
                title = m_head.group(2).strip()
                flush()
                current_lines = []
                while heading_stack and heading_stack[-1][0] >= level:
                    heading_stack.pop()
                heading_stack.append((level, title))
                continue

        current_lines.append(line)

    flush()
    return sections


def _split_large_section(
    text: str,
    max_chars: int = 1600,
    overlap_chars: int = 180,
) -> List[str]:
    """Split a long section on paragraph/block boundaries while respecting code fences."""
    if len(text) <= max_chars:
        return [text]

    # Group into atomic blocks: paragraphs and complete fenced code blocks
    blocks: List[str] = []
    buf: List[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0

    for line in text.splitlines():
        m_fence = _FENCE_RE.match(line)
        if m_fence:
            marker = m_fence.group(1)
            if not in_fence:
                if buf:
                    blocks.append("\n".join(buf).strip())
                    buf = []
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
                buf.append(line)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                buf.append(line)
                blocks.append("\n".join(buf).strip())
                buf = []
                in_fence = False
            else:
                buf.append(line)
            continue

        if in_fence:
            buf.append(line)
        elif not line.strip():
            if buf:
                blocks.append("\n".join(buf).strip())
                buf = []
        else:
            buf.append(line)

    if buf:
        blocks.append("\n".join(buf).strip())

    blocks = [b for b in blocks if b]
    if not blocks:
        return [text[:max_chars]]

    chunks: List[str] = []
    current: List[str] = []
    current_len = 0

    for block in blocks:
        # If a single block exceeds max_chars, hard-slice it cleanly on line boundaries
        if len(block) > max_chars:
            if current:
                chunks.append("\n\n".join(current))
                current = []
                current_len = 0
            start = 0
            step = max(200, max_chars - overlap_chars)
            while start < len(block):
                chunks.append(block[start : start + max_chars].strip())
                start += step
            continue

        added_len = len(block) + (2 if current else 0)
        if current and current_len + added_len > max_chars:
            chunk_text = "\n\n".join(current)
            chunks.append(chunk_text)
            # Carry a small tail overlap if possible
            if overlap_chars > 0 and len(current[-1]) <= overlap_chars:
                current = [current[-1], block]
                current_len = len(current[0]) + 2 + len(block)
            else:
                current = [block]
                current_len = len(block)
        else:
            current.append(block)
            current_len += added_len

    if current:
        chunks.append("\n\n".join(current))

    return [c for c in chunks if c.strip()]


def chunk_markdown(
    markdown: str,
    max_chars: int = 1600,
    overlap_chars: int = 180,
) -> List[MarkdownChunk]:
    """Chunk a Markdown document into header-aware chunks suitable for RAG."""
    sections = _split_into_sections(markdown)
    if not sections:
        stripped = markdown.strip()
        if not stripped:
            return []
        return [MarkdownChunk(chunk_index=0, heading_path="Overview", text=stripped[:max_chars])]

    result: List[MarkdownChunk] = []
    idx = 0
    for heading_path, body in sections:
        for piece in _split_large_section(body, max_chars=max_chars, overlap_chars=overlap_chars):
            result.append(
                MarkdownChunk(
                    chunk_index=idx,
                    heading_path=heading_path,
                    text=piece,
                )
            )
            idx += 1
    return result


def extract_headings(markdown: str) -> List[Tuple[int, str]]:
    """Return all Markdown headings (level, title) outside code fences."""
    headings: List[Tuple[int, str]] = []
    in_fence = False
    fence_char = ""
    fence_len = 0

    for line in markdown.splitlines():
        m_fence = _FENCE_RE.match(line)
        if m_fence:
            marker = m_fence.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False
            continue
        if not in_fence:
            m_head = _HEADING_RE.match(line)
            if m_head:
                headings.append((len(m_head.group(1)), m_head.group(2).strip()))
    return headings


def extract_section(markdown: str, section_query: str) -> Optional[str]:
    """Extract the Markdown content of a heading matching section_query (case-insensitive)."""
    query_lower = section_query.strip().lower()
    if not query_lower:
        return None

    lines = markdown.splitlines()
    in_fence = False
    fence_char = ""
    fence_len = 0

    match_start: Optional[int] = None
    match_level: Optional[int] = None
    match_end: int = len(lines)

    # Prefer exact heading match first, then substring match
    exact_start: Optional[Tuple[int, int]] = None
    partial_start: Optional[Tuple[int, int]] = None

    heading_positions: List[Tuple[int, int, str]] = []
    for idx, line in enumerate(lines):
        m_fence = _FENCE_RE.match(line)
        if m_fence:
            marker = m_fence.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False
            continue
        if not in_fence:
            m_head = _HEADING_RE.match(line)
            if m_head:
                lvl = len(m_head.group(1))
                title = m_head.group(2).strip()
                heading_positions.append((idx, lvl, title))
                title_lower = title.lower()
                if title_lower == query_lower and exact_start is None:
                    exact_start = (idx, lvl)
                elif query_lower in title_lower and partial_start is None:
                    partial_start = (idx, lvl)

    chosen = exact_start or partial_start
    if chosen is None:
        return None

    match_start, match_level = chosen
    for idx, lvl, _ in heading_positions:
        if idx > match_start and lvl <= match_level:
            match_end = idx
            break

    return "\n".join(lines[match_start:match_end]).strip()
