"""Corpus-wide scrape fidelity audit: raw JSON vs. rendered Markdown."""

from __future__ import annotations

import json
import re
import time
from collections import Counter
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from ue5_docs_mcp.quality.inventory import Inventory, rendered_inventory, source_inventory

_EPIC_DOC_URL_RE = re.compile(
    r"https?://dev\.epicgames\.com/documentation/[^/]+/unreal-engine/([^#?/\s]+)",
    re.IGNORECASE,
)


@dataclass
class PageFidelity:
    slug: str
    has_raw: bool
    word_recall: float
    agnostic_word_recall: float
    heading_recall: float
    image_recall: float
    video_recall: float
    src_code_blocks: int
    rnd_code_blocks: int
    tagged_code_blocks: int
    truncated_snippets: int
    src_tables: int
    rnd_tables: int
    broken_table_rows: int
    src_callouts: int
    rnd_callouts: int
    src_tabs: int
    src_attachments: int
    src_glossary_terms: int
    json_fallback_blocks: int
    raw_html_tags: int
    local_links_ok: int
    local_links_broken: int
    abs_localizable_links: int
    external_links: int
    near_empty_class: str  # "", "empty-upstream", "lost-in-render", "no-raw"
    top_level_fields: list[str] = field(default_factory=list)
    unknown_types: dict[str, int] = field(default_factory=dict)


def _multiset_recall(src: Counter[str], rnd: Counter[str]) -> float:
    total = sum(src.values())
    if total == 0:
        return 1.0
    return sum((src & rnd).values()) / total


def _heading_recall(src_headings: list[str], rnd_headings: list[str]) -> float:
    if not src_headings:
        return 1.0
    rnd_norm = {re.sub(r"\s+", " ", h.lower()).strip() for h in rnd_headings}
    matched = sum(1 for h in src_headings if re.sub(r"\s+", " ", h.lower()).strip() in rnd_norm)
    return matched / len(src_headings)


def _classify_links(links: set[str], existing_slugs: set[str]) -> tuple[int, int, int, int]:
    """Return ``(local_ok, local_broken, abs_localizable, external)``."""
    local_ok = local_broken = abs_localizable = external = 0
    for href in links:
        clean = href.split("#", 1)[0].split("?", 1)[0].strip()
        if not clean:
            continue
        if clean.startswith(("http://", "https://")):
            m = _EPIC_DOC_URL_RE.match(clean)
            if m and m.group(1).lower() in existing_slugs:
                abs_localizable += 1
            else:
                external += 1
        elif clean.endswith(".md"):
            target_slug = Path(clean).stem.lower()
            if target_slug in existing_slugs:
                local_ok += 1
            else:
                local_broken += 1
        else:
            parsed = urlparse(clean)
            if parsed.scheme:
                external += 1
            else:
                local_broken += 1
    return local_ok, local_broken, abs_localizable, external


def compare_page(
    slug: str,
    src: Inventory | None,
    rnd: Inventory,
    existing_slugs: set[str],
    *,
    body_chars: int = 0,
) -> PageFidelity:
    """Compute per-page fidelity metrics comparing ``src`` (optional) vs ``rnd``."""
    local_ok, local_broken, abs_loc, ext = _classify_links(rnd.links, existing_slugs)
    tagged = sum(1 for c in rnd.code_blocks if bool(c.snippet_type))

    if src is None:
        near_empty = "no-raw" if body_chars < 200 else ""
        return PageFidelity(
            slug=slug,
            has_raw=False,
            word_recall=1.0,
            agnostic_word_recall=1.0,
            heading_recall=1.0,
            image_recall=1.0,
            video_recall=1.0,
            src_code_blocks=0,
            rnd_code_blocks=len(rnd.code_blocks),
            tagged_code_blocks=tagged,
            truncated_snippets=sum(1 for c in rnd.code_blocks if c.truncated),
            src_tables=0,
            rnd_tables=rnd.tables,
            broken_table_rows=rnd.broken_table_rows,
            src_callouts=0,
            rnd_callouts=rnd.callouts,
            src_tabs=0,
            src_attachments=0,
            src_glossary_terms=0,
            json_fallback_blocks=rnd.json_fallback_blocks,
            raw_html_tags=rnd.raw_html_tags,
            local_links_ok=local_ok,
            local_links_broken=local_broken,
            abs_localizable_links=abs_loc,
            external_links=ext,
            near_empty_class=near_empty,
            unknown_types=dict(rnd.unknown_types),
        )

    img_recall = (
        len(src.image_keys & rnd.image_keys) / len(src.image_keys) if src.image_keys else 1.0
    )
    vid_recall = len(src.video_ids & rnd.video_ids) / len(src.video_ids) if src.video_ids else 1.0

    near_empty = ""
    if body_chars < 200:
        near_empty = "empty-upstream" if sum(src.text_words.values()) < 30 else "lost-in-render"

    return PageFidelity(
        slug=slug,
        has_raw=True,
        word_recall=round(_multiset_recall(src.text_words, rnd.text_words), 4),
        agnostic_word_recall=round(_multiset_recall(src.agnostic_words, rnd.text_words), 4),
        heading_recall=round(_heading_recall(src.headings, rnd.headings), 4),
        image_recall=round(img_recall, 4),
        video_recall=round(vid_recall, 4),
        src_code_blocks=len(src.code_blocks),
        rnd_code_blocks=len(rnd.code_blocks),
        tagged_code_blocks=tagged,
        truncated_snippets=sum(1 for c in src.code_blocks if c.truncated),
        src_tables=src.tables,
        rnd_tables=rnd.tables,
        broken_table_rows=rnd.broken_table_rows,
        src_callouts=src.callouts,
        rnd_callouts=rnd.callouts,
        src_tabs=src.tabs,
        src_attachments=src.attachments,
        src_glossary_terms=src.glossary_terms,
        json_fallback_blocks=rnd.json_fallback_blocks,
        raw_html_tags=rnd.raw_html_tags,
        local_links_ok=local_ok,
        local_links_broken=local_broken,
        abs_localizable_links=abs_loc,
        external_links=ext,
        near_empty_class=near_empty,
        top_level_fields=sorted(src.top_level_fields),
        unknown_types=dict(src.unknown_types | rnd.unknown_types),
    )


def _pct(num: float, den: float) -> float:
    return round((num / den) * 100.0, 2) if den > 0 else 100.0


def aggregate_audit(
    pages: list[PageFidelity],
    version: str,
    docs_dir: Path,
    *,
    raw_count: int,
    live_sample: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Aggregate per-page fidelity records into a corpus summary dict."""
    with_raw = [p for p in pages if p.has_raw]
    unknown_totals: Counter[str] = Counter()
    near_empty_counts: Counter[str] = Counter()
    top_level_counts: Counter[str] = Counter()

    for p in pages:
        unknown_totals.update(p.unknown_types)
        if p.near_empty_class:
            near_empty_counts[p.near_empty_class] += 1
        top_level_counts.update(p.top_level_fields)

    def avg(attr: str, items: list[PageFidelity]) -> float:
        return round(sum(getattr(p, attr) for p in items) / len(items) * 100.0, 2) if items else 0.0

    totals = {
        "pages_audited": len(pages),
        "pages_with_raw_json": raw_count,
        "mean_word_recall_pct": avg("word_recall", with_raw) if with_raw else None,
        "mean_agnostic_word_recall_pct": avg("agnostic_word_recall", with_raw)
        if with_raw
        else None,
        "mean_heading_recall_pct": avg("heading_recall", with_raw) if with_raw else None,
        "mean_image_recall_pct": avg("image_recall", with_raw) if with_raw else None,
        "mean_video_recall_pct": avg("video_recall", with_raw) if with_raw else None,
        "src_code_blocks": sum(p.src_code_blocks for p in pages),
        "rnd_code_blocks": sum(p.rnd_code_blocks for p in pages),
        "tagged_code_blocks": sum(p.tagged_code_blocks for p in pages),
        "truncated_snippets": sum(p.truncated_snippets for p in pages),
        "src_tables": sum(p.src_tables for p in pages),
        "rnd_tables": sum(p.rnd_tables for p in pages),
        "broken_table_rows": sum(p.broken_table_rows for p in pages),
        "src_callouts": sum(p.src_callouts for p in pages),
        "rnd_callouts": sum(p.rnd_callouts for p in pages),
        "src_tabs": sum(p.src_tabs for p in pages),
        "src_attachments": sum(p.src_attachments for p in pages),
        "src_glossary_terms": sum(p.src_glossary_terms for p in pages),
        "pages_with_json_fallback": sum(1 for p in pages if p.json_fallback_blocks > 0),
        "json_fallback_blocks": sum(p.json_fallback_blocks for p in pages),
        "raw_html_tags": sum(p.raw_html_tags for p in pages),
        "local_links_ok": sum(p.local_links_ok for p in pages),
        "local_links_broken": sum(p.local_links_broken for p in pages),
        "abs_localizable_links": sum(p.abs_localizable_links for p in pages),
        "external_links": sum(p.external_links for p in pages),
        "near_empty_classification": dict(near_empty_counts),
        "top_level_fields": dict(top_level_counts),
        "unknown_or_fallback_block_types": dict(unknown_totals.most_common()),
    }

    # Worst 25 pages: rank by lowest word_recall (with raw) or highest json_fallback count
    if with_raw:
        worst = sorted(
            with_raw,
            key=lambda p: (p.word_recall, p.image_recall, -p.json_fallback_blocks),
        )[:25]
    else:
        worst = sorted(pages, key=lambda p: (-p.json_fallback_blocks, -p.raw_html_tags))[:25]

    return {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "ue_version": version,
        "docs_dir": str(docs_dir),
        "mode": "full-raw-vs-markdown" if with_raw else "rendered-only (no raw/*.json)",
        "totals": totals,
        "worst_pages": [asdict(p) for p in worst],
        "near_empty_pages": [
            {"slug": p.slug, "classification": p.near_empty_class}
            for p in pages
            if p.near_empty_class
        ][:150],
        "live_sample": live_sample,
    }


def format_audit_markdown(report: dict[str, Any]) -> str:
    """Format an audit report dict as human-readable Markdown."""
    t = report["totals"]
    lines = [
        f"# Scrape Fidelity Audit — UE {report['ue_version']}",
        "",
        f"- **Mode:** `{report['mode']}`",
        f"- **Generated:** {report['generated_at']}",
        f"- **Docs dir:** `{report['docs_dir']}`",
        "",
        "## Corpus Summary",
        "",
        "| Metric | Value |",
        "| --- | ---: |",
        f"| Pages audited | {t['pages_audited']:,} |",
        f"| Pages with raw JSON | {t['pages_with_raw_json']:,} |",
    ]

    if t["mean_word_recall_pct"] is not None:
        lines.extend(
            [
                f"| Mean text word recall | {t['mean_word_recall_pct']:.2f}% |",
                f"| Mean schema-agnostic word recall | {t['mean_agnostic_word_recall_pct']:.2f}% |",
                f"| Mean heading recall | {t['mean_heading_recall_pct']:.2f}% |",
                f"| Mean image key recall | {t['mean_image_recall_pct']:.2f}% |",
                f"| Mean video recall | {t['mean_video_recall_pct']:.2f}% |",
            ]
        )

    lines.extend(
        [
            f"| Pages with JSON fallback blobs | {t['pages_with_json_fallback']:,} |",
            f"| JSON fallback blocks (total) | {t['json_fallback_blocks']:,} |",
            f"| Raw HTML tags outside code fences | {t['raw_html_tags']:,} |",
            f"| Code blocks (source / rendered / tagged) | "
            f"{t['src_code_blocks']:,} / {t['rnd_code_blocks']:,} / {t['tagged_code_blocks']:,} |",
            f"| Truncated code snippets | {t['truncated_snippets']:,} |",
            f"| Tables (source / rendered / broken rows) | "
            f"{t['src_tables']:,} / {t['rnd_tables']:,} / {t['broken_table_rows']:,} |",
            f"| Callouts (source / rendered) | {t['src_callouts']:,} / {t['rnd_callouts']:,} |",
            f"| Local links OK / broken | {t['local_links_ok']:,} / {t['local_links_broken']:,} |",
            f"| Localizable absolute Epic links | {t['abs_localizable_links']:,} |",
            f"| External links | {t['external_links']:,} |",
            "",
        ]
    )

    if t["unknown_or_fallback_block_types"]:
        lines.extend(
            ["## Block Types in JSON Fallback / Unknown", "", "| Type | Count |", "| --- | ---: |"]
        )
        for btype, cnt in t["unknown_or_fallback_block_types"].items():
            lines.append(f"| `{btype}` | {cnt:,} |")
        lines.append("")

    if t["near_empty_classification"]:
        lines.extend(
            [
                "## Near-Empty Pages (<200 body chars)",
                "",
                "| Classification | Count |",
                "| --- | ---: |",
            ]
        )
        for cls, cnt in t["near_empty_classification"].items():
            lines.append(f"| `{cls}` | {cnt:,} |")
        lines.append("")

    if t["top_level_fields"]:
        lines.extend(
            ["## Top-Level `document.json` Extra Fields", "", "| Field | Pages |", "| --- | ---: |"]
        )
        for field_name, cnt in sorted(t["top_level_fields"].items(), key=lambda x: -x[1]):
            lines.append(f"| `{field_name}` | {cnt:,} |")
        lines.append("")

    lines.extend(
        [
            "## Worst 25 Pages",
            "",
            "| Slug | Word Recall | Agnostic | Img Recall | JSON Blobs | HTML Tags |",
            "| --- | ---: | ---: | ---: | ---: | ---: |",
        ]
    )
    for p in report["worst_pages"]:
        wr = f"{p['word_recall'] * 100:.1f}%" if p["has_raw"] else "n/a"
        ar = f"{p['agnostic_word_recall'] * 100:.1f}%" if p["has_raw"] else "n/a"
        ir = f"{p['image_recall'] * 100:.1f}%" if p["has_raw"] else "n/a"
        lines.append(
            f"| `{p['slug']}` | {wr} | {ar} | {ir} | "
            f"{p['json_fallback_blocks']} | {p['raw_html_tags']} |"
        )
    lines.append("")

    live = report.get("live_sample")
    if live:
        lines.extend(
            [
                "## Live Browser Sample",
                "",
                f"- Sampled: {live['sampled']} | OK: {live['ok']} "
                f"| Blocked: {len(live['blocked'])}",
            ]
        )
        if live.get("aborted_reason"):
            lines.append(f"- **Aborted:** {live['aborted_reason']}")
        if live.get("snippet_endpoints_observed"):
            lines.append(
                "- **Observed snippet endpoints:** "
                + ", ".join(f"`{u}`" for u in live["snippet_endpoints_observed"])
            )
        lines.append("")

    return "\n".join(lines)


def run_audit(
    docs_dir: Path,
    out_dir: Path,
    *,
    live_sample: int = 0,
    version: str = "",
    seed: int = 42,
) -> tuple[Path, Path]:
    """Run the fidelity audit on ``docs_dir`` and write JSON + Markdown reports to ``out_dir``."""
    docs_dir = docs_dir.resolve()
    ue_dir = docs_dir / "en-us" / "unreal-engine"
    if not ue_dir.is_dir():
        raise FileNotFoundError(f"Markdown corpus directory not found: {ue_dir}")

    md_files = sorted(ue_dir.glob("*.md"))
    existing_slugs = {p.stem.lower() for p in md_files}
    raw_dir = docs_dir / "raw"

    pages: list[PageFidelity] = []
    raw_count = 0

    for md_path in md_files:
        slug = md_path.stem
        md_text = md_path.read_text(encoding="utf-8")
        body = md_text.split("\n", 6)[-1].strip()
        rnd_inv = rendered_inventory(md_text)

        raw_path = raw_dir / f"{slug}.json"
        src_inv: Inventory | None = None
        if raw_path.is_file():
            raw_count += 1
            try:
                src_inv = source_inventory(json.loads(raw_path.read_text(encoding="utf-8")))
            except (OSError, ValueError):
                src_inv = None

        pages.append(compare_page(slug, src_inv, rnd_inv, existing_slugs, body_chars=len(body)))

    live_report: dict[str, Any] | None = None
    if live_sample > 0:
        from ue5_docs_mcp.quality.browser import run_live_sample

        live_report = run_live_sample(
            docs_dir=docs_dir,
            version=version or docs_dir.name,
            n=live_sample,
            cache_dir=out_dir / "browser-cache",
            seed=seed,
        )

    ver_label = version or docs_dir.name
    report = aggregate_audit(
        pages,
        version=ver_label,
        docs_dir=docs_dir,
        raw_count=raw_count,
        live_sample=live_report,
    )

    out_dir.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y%m%d-%H%M%S", time.gmtime())
    json_path = out_dir / f"audit-{ver_label}-{stamp}.json"
    md_path = out_dir / f"audit-{ver_label}-{stamp}.md"

    json_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    md_path.write_text(format_audit_markdown(report), encoding="utf-8")
    return json_path, md_path
