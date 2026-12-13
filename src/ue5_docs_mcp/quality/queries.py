"""Deterministic known-item query generation from scraped Markdown corpora."""

from __future__ import annotations

import json
import random
import re
from collections import defaultdict
from pathlib import Path
from typing import Any

from ue5_docs_mcp.rag.chunker import extract_headings, parse_doc_metadata

_TITLE_SUFFIX_RE = re.compile(r"\s+(?:in|for)\s+Unreal\s+Engine(?:\s+\d+\.\d+)?\s*$", re.IGNORECASE)
_CPP_IDENT_RE = re.compile(
    r"\b(?:[UAFIE][A-Z][A-Za-z0-9_]{3,}|[A-Z][A-Za-z0-9_]+::[A-Za-z0-9_]+)\b"
)

_GENERIC_HEADINGS = {
    "overview",
    "setup",
    "getting started",
    "prerequisites",
    "summary",
    "introduction",
    "references",
    "next steps",
    "further reading",
    "example",
    "examples",
    "properties",
    "parameters",
    "variables",
    "functions",
    "notes",
    "see also",
    "related topics",
    "troubleshooting",
    "conclusion",
}


def _clean_title(title: str) -> str:
    return _TITLE_SUFFIX_RE.sub("", title).strip()


def generate_known_items(
    docs_dir: Path,
    out_path: Path,
    *,
    seed: int = 42,
    n_title: int = 300,
    n_heading: int = 300,
    n_identifier: int = 150,
) -> int:
    """Generate ``known_items.jsonl`` from titles, H2/H3 headings, and C++ identifiers."""
    ue_dir = docs_dir.resolve() / "en-us" / "unreal-engine"
    if not ue_dir.is_dir():
        raise FileNotFoundError(f"Markdown corpus directory not found: {ue_dir}")

    md_files = sorted(ue_dir.glob("*.md"))
    rng = random.Random(seed)

    title_candidates: list[dict[str, Any]] = []
    heading_to_pages: dict[str, list[tuple[str, str]]] = defaultdict(list)
    ident_to_pages: dict[str, set[str]] = defaultdict(set)

    for md_file in md_files:
        slug = md_file.stem
        text = md_file.read_text(encoding="utf-8")
        meta = parse_doc_metadata(text, fallback_title=slug)
        clean_title = _clean_title(meta.title)
        if clean_title and len(clean_title.split()) >= 2:
            title_candidates.append(
                {
                    "category": "title",
                    "query": clean_title,
                    "relevant": {slug: 2},
                    "expected_heading": "",
                }
            )
        for ident in _CPP_IDENT_RE.findall(meta.title):
            ident_to_pages[ident].add(slug)

        for level, heading in extract_headings(text):
            if level in (2, 3):
                h_norm = heading.strip().lower()
                if len(heading.split()) >= 3 and h_norm not in _GENERIC_HEADINGS:
                    heading_to_pages[h_norm].append((slug, heading))
            for ident in _CPP_IDENT_RE.findall(heading):
                ident_to_pages[ident].add(slug)

    heading_candidates: list[dict[str, Any]] = []
    for h_norm in sorted(heading_to_pages):
        occurrences = heading_to_pages[h_norm]
        unique_slugs = {s for s, _ in occurrences}
        if 1 <= len(unique_slugs) <= 3:
            _, original_heading = occurrences[0]
            heading_candidates.append(
                {
                    "category": "heading",
                    "query": original_heading,
                    "relevant": dict.fromkeys(sorted(unique_slugs), 2),
                    "expected_heading": original_heading,
                }
            )

    ident_candidates: list[dict[str, Any]] = []
    for ident in sorted(ident_to_pages):
        slugs = sorted(ident_to_pages[ident])
        if 1 <= len(slugs) <= 3:
            ident_candidates.append(
                {
                    "category": "identifier",
                    "query": ident,
                    "relevant": dict.fromkeys(slugs, 2),
                    "expected_heading": "",
                }
            )

    rng.shuffle(title_candidates)
    rng.shuffle(heading_candidates)
    rng.shuffle(ident_candidates)

    chosen = (
        title_candidates[:n_title]
        + heading_candidates[:n_heading]
        + ident_candidates[:n_identifier]
    )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    lines: list[str] = []
    for idx, item in enumerate(chosen, start=1):
        record = {
            "id": f"ki-{item['category']}-{idx:04d}",
            **item,
        }
        lines.append(json.dumps(record, ensure_ascii=False))

    out_path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
    return len(lines)
