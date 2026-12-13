"""Optional Playwright live-browser verification and snippet-endpoint discovery.

Uses stock Playwright Chromium with polite pacing (>= 3s between pages) and no
anti-bot bypasses. If a Cloudflare / human-verification challenge appears, the
page is recorded as ``blocked`` and the run aborts after 3 consecutive blocks.
"""

from __future__ import annotations

import json
import random
import re
import time
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from ue5_docs_mcp.quality.inventory import (
    Inventory,
    rendered_inventory,
    source_inventory,
    tokenize_words,
)

BASE_DOC_URL = "https://dev.epicgames.com/documentation/en-us/unreal-engine"

# Selectors discovered during the live pilot can be adjusted in one place here.
SELECTORS: dict[str, str] = {
    "article": "main, article, [class*='documentation'], [class*='document']",
    "tab_buttons": "[role='tab'], [class*='switch'] button, [class*='tab'] button",
    "images": "img[src], img[data-src]",
    "videos": "iframe[src]",
    "code_blocks": "pre code, pre",
    "tables": "table",
}

CHALLENGE_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"just a moment", re.IGNORECASE),
    re.compile(r"verify you are human", re.IGNORECASE),
    re.compile(r"checking your browser", re.IGNORECASE),
    re.compile(r"attention required!\s*\|\s*cloudflare", re.IGNORECASE),
    re.compile(r"cf-browser-verification|challenge-platform", re.IGNORECASE),
)

_STORAGE_KEY_RE = re.compile(r"/images?/([A-Za-z0-9-]+)")
_CMS_VIDEO_RE = re.compile(r"/cms/videos/([^/]+)/")


def is_challenge_page(title: str, body_text: str) -> bool:
    """Return True if the page looks like an anti-bot or Cloudflare challenge."""
    combined = f"{title}\n{body_text[:2000]}"
    return any(pat.search(combined) for pat in CHALLENGE_PATTERNS)


class _DomHtmlExtractor(HTMLParser):
    """Extract article text, headings, images, videos, code blocks, tables, links from HTML."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.text_parts: list[str] = []
        self.headings: list[str] = []
        self.image_keys: set[str] = set()
        self.video_ids: set[str] = set()
        self.code_blocks: list[int] = []
        self.tables: int = 0
        self.links: set[str] = set()

        self._skip_depth = 0
        self._in_heading = False
        self._heading_buf: list[str] = []
        self._in_pre = False
        self._pre_buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        attr_map = {k.lower(): (v or "").strip() for k, v in attrs}
        if t in {"script", "style", "noscript", "svg"}:
            self._skip_depth += 1
            return
        if self._skip_depth > 0:
            return

        if t in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self._in_heading = True
            self._heading_buf = []
        elif t == "pre":
            self._in_pre = True
            self._pre_buf = []
        elif t == "table":
            self.tables += 1
        elif t == "img":
            src = attr_map.get("src") or attr_map.get("data-src") or ""
            if src:
                m = _STORAGE_KEY_RE.search(src)
                self.image_keys.add(m.group(1) if m else src)
        elif t == "iframe":
            src = attr_map.get("src") or ""
            if src:
                m = _CMS_VIDEO_RE.search(src)
                self.video_ids.add(m.group(1) if m else src)
        elif t == "a":
            href = attr_map.get("href") or ""
            if href and not href.startswith("#"):
                self.links.add(href)
        elif t in {"p", "div", "li", "br", "td", "th"}:
            self.text_parts.append(" ")

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in {"script", "style", "noscript", "svg"}:
            self._skip_depth = max(0, self._skip_depth - 1)
            return
        if self._skip_depth > 0:
            return
        if t in {"h1", "h2", "h3", "h4", "h5", "h6"} and self._in_heading:
            self._in_heading = False
            heading = " ".join("".join(self._heading_buf).split())
            if heading:
                self.headings.append(heading)
        elif t == "pre" and self._in_pre:
            self._in_pre = False
            code = "".join(self._pre_buf).strip("\n")
            if code:
                self.code_blocks.append(code.count("\n") + 1)

    def handle_data(self, data: str) -> None:
        if self._skip_depth > 0:
            return
        if self._in_heading:
            self._heading_buf.append(data)
        if self._in_pre:
            self._pre_buf.append(data)
        else:
            self.text_parts.append(data)


def extract_dom_inventory_from_html(html: str) -> dict[str, Any]:
    """Parse an article's rendered DOM HTML into a structured inventory dict."""
    parser = _DomHtmlExtractor()
    parser.feed(html)
    parser.close()
    words = Counter(tokenize_words(" ".join(parser.text_parts)))
    return {
        "word_count": sum(words.values()),
        "words": dict(words),
        "headings": parser.headings,
        "image_keys": sorted(parser.image_keys),
        "video_ids": sorted(parser.video_ids),
        "code_block_lines": parser.code_blocks,
        "tables": parser.tables,
        "links": sorted(parser.links),
    }


def _classify_md_page(md_path: Path) -> set[str]:
    text = md_path.read_text(encoding="utf-8")
    tags: set[str] = set()
    if '"type": "callout"' in text or "> [!NOTE]" in text:
        tags.add("callout")
    if '"type": "switch"' in text:
        tags.add("switch")
    if '"type": "comparison_slider"' in text or '"type": "sequence_slider"' in text:
        tags.add("slider")
    if '"type": "code_snippet"' in text or "```cpp" in text:
        tags.add("code")
    if "[Video:" in text or '"type": "external_video"' in text:
        tags.add("video")
    if '"type": "include"' in text:
        tags.add("include")
    if '"type": "attachment"' in text:
        tags.add("attachment")
    if re.search(r"^\| .+ \|$", text, re.M):
        tags.add("table")
    body = text.split("\n", 6)[-1].strip()
    if len(body) < 200:
        tags.add("near_empty")
    if not tags:
        tags.add("plain")
    return tags


def select_stratified_sample(docs_dir: Path, n: int, seed: int = 42) -> list[str]:
    """Select a deterministic stratified sample of ``n`` slugs covering all block features."""
    rng = random.Random(seed)
    buckets: dict[str, list[str]] = {}
    all_slugs: list[str] = []

    raw_dir = docs_dir / "raw"
    ue_dir = docs_dir / "en-us" / "unreal-engine"

    if raw_dir.is_dir() and any(raw_dir.glob("*.json")):
        for raw_file in sorted(raw_dir.glob("*.json")):
            slug = raw_file.stem
            all_slugs.append(slug)
            try:
                inv = source_inventory(json.loads(raw_file.read_text(encoding="utf-8")))
            except (OSError, ValueError):
                continue
            tags: set[str] = set()
            if inv.callouts:
                tags.add("callout")
            if inv.tabs:
                tags.add("switch")
            if inv.code_blocks:
                tags.add("code")
            if inv.video_ids:
                tags.add("video")
            if inv.tables:
                tags.add("table")
            if inv.attachments:
                tags.add("attachment")
            if inv.glossary_terms:
                tags.add("glossary")
            if sum(inv.text_words.values()) < 30:
                tags.add("near_empty")
            if not tags:
                tags.add("plain")
            for tag in tags:
                buckets.setdefault(tag, []).append(slug)
    elif ue_dir.is_dir():
        for md_file in sorted(ue_dir.glob("*.md")):
            slug = md_file.stem
            all_slugs.append(slug)
            for tag in _classify_md_page(md_file):
                buckets.setdefault(tag, []).append(slug)

    if not all_slugs:
        return []

    chosen: list[str] = []
    chosen_set: set[str] = set()

    # Pick up to 3 pages from each feature bucket first (1+ for tiny pilots like n=5)
    per_bucket = 1 if n <= 10 else 3
    for bucket_name in sorted(buckets):
        candidates = list(buckets[bucket_name])
        rng.shuffle(candidates)
        added = 0
        for slug in candidates:
            if slug not in chosen_set:
                chosen.append(slug)
                chosen_set.add(slug)
                added += 1
                if added >= per_bucket or len(chosen) >= n:
                    break
        if len(chosen) >= n:
            return chosen[:n]

    remaining = [s for s in all_slugs if s not in chosen_set]
    rng.shuffle(remaining)
    chosen.extend(remaining[: max(0, n - len(chosen))])
    return chosen[:n]


def _dom_vs_inventory(dom: dict[str, Any], inv: Inventory) -> dict[str, float]:
    dom_words = Counter(dom.get("words") or {})
    dom_total = sum(dom_words.values())
    word_recall = sum((dom_words & inv.text_words).values()) / dom_total if dom_total > 0 else 1.0
    dom_imgs = set(dom.get("image_keys") or [])
    img_recall = len(dom_imgs & inv.image_keys) / len(dom_imgs) if dom_imgs else 1.0
    dom_vids = set(dom.get("video_ids") or [])
    vid_recall = len(dom_vids & inv.video_ids) / len(dom_vids) if dom_vids else 1.0
    return {
        "word_recall_vs_dom": round(word_recall, 4),
        "image_recall_vs_dom": round(img_recall, 4),
        "video_recall_vs_dom": round(vid_recall, 4),
        "dom_code_blocks": float(len(dom.get("code_block_lines") or [])),
        "inv_code_blocks": float(len(inv.code_blocks)),
    }


def run_live_sample(
    docs_dir: Path,
    version: str,
    n: int,
    cache_dir: Path,
    *,
    seed: int = 42,
    delay: float = 3.0,
) -> dict[str, Any]:
    """Run Playwright against a stratified sample of ``n`` live documentation pages."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:
        raise RuntimeError(
            "Playwright is not installed. Run:\n"
            "  uv sync --extra browser\n"
            "  uv run playwright install chromium"
        ) from exc

    slugs = select_stratified_sample(docs_dir, n=n, seed=seed)
    ver_cache = cache_dir / (version or "default")
    ver_cache.mkdir(parents=True, exist_ok=True)

    results: list[dict[str, Any]] = []
    snippet_endpoints: set[str] = set()
    consecutive_blocks = 0
    aborted_reason = ""

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        def on_response(resp: Any) -> None:
            url = str(resp.url)
            if resp.status == 200 and any(
                tok in url.lower() for tok in ("snippet", "code_snippet", "code-snippet")
            ):
                parsed = urlparse(url)
                snippet_endpoints.add(f"{parsed.scheme}://{parsed.netloc}{parsed.path}")

        page.on("response", on_response)

        try:
            for idx, slug in enumerate(slugs, start=1):
                cache_file = ver_cache / f"{slug}.json"
                if cache_file.is_file():
                    cached = json.loads(cache_file.read_text(encoding="utf-8"))
                    results.append(cached)
                    continue

                if idx > 1 and delay > 0:
                    time.sleep(delay)

                url = f"{BASE_DOC_URL}/{slug}"
                if version and version != "default":
                    url += f"?application_version={version}"

                print(f"[browser {idx}/{len(slugs)}] {url}")
                try:
                    page.goto(url, wait_until="domcontentloaded", timeout=45000)
                    page.wait_for_timeout(1500)
                    title = page.title()
                    body_text = page.inner_text("body")
                except Exception as exc:
                    results.append({"slug": slug, "url": url, "status": f"error: {exc}"})
                    continue

                if is_challenge_page(title, body_text):
                    consecutive_blocks += 1
                    entry = {"slug": slug, "url": url, "status": "blocked", "title": title}
                    results.append(entry)
                    if consecutive_blocks >= 3:
                        aborted_reason = "Stopped after 3 consecutive anti-bot challenge pages."
                        break
                    continue

                consecutive_blocks = 0

                # Scroll to trigger lazy-loaded images, then collect HTML across tabs
                page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                page.wait_for_timeout(500)

                html_snapshots: list[str] = []
                article = page.locator(SELECTORS["article"]).first
                base_html = article.inner_html() if article.count() > 0 else page.content()
                html_snapshots.append(base_html)

                tabs = page.locator(SELECTORS["tab_buttons"])
                tab_count = min(tabs.count(), 12)
                for tab_i in range(tab_count):
                    try:
                        tabs.nth(tab_i).click(timeout=2000)
                        page.wait_for_timeout(300)
                        snap = article.inner_html() if article.count() > 0 else page.content()
                        html_snapshots.append(snap)
                    except Exception:
                        continue

                dom_inv = extract_dom_inventory_from_html("\n".join(html_snapshots))
                raw_path = docs_dir / "raw" / f"{slug}.json"
                md_path = docs_dir / "en-us" / "unreal-engine" / f"{slug}.md"

                record: dict[str, Any] = {
                    "slug": slug,
                    "url": url,
                    "status": "ok",
                    "dom_summary": {
                        "word_count": dom_inv["word_count"],
                        "headings": len(dom_inv["headings"]),
                        "images": len(dom_inv["image_keys"]),
                        "videos": len(dom_inv["video_ids"]),
                        "code_blocks": len(dom_inv["code_block_lines"]),
                        "tables": dom_inv["tables"],
                    },
                }
                if raw_path.is_file():
                    src = source_inventory(json.loads(raw_path.read_text(encoding="utf-8")))
                    record["vs_raw_json"] = _dom_vs_inventory(dom_inv, src)
                if md_path.is_file():
                    rnd = rendered_inventory(md_path.read_text(encoding="utf-8"))
                    record["vs_markdown"] = _dom_vs_inventory(dom_inv, rnd)

                cache_file.write_text(json.dumps(record, indent=2), encoding="utf-8")
                results.append(record)
        finally:
            browser.close()

    ok_pages = [r for r in results if r.get("status") == "ok"]
    blocked_pages = [r["slug"] for r in results if r.get("status") == "blocked"]
    return {
        "sampled": len(slugs),
        "ok": len(ok_pages),
        "blocked": blocked_pages,
        "aborted_reason": aborted_reason,
        "snippet_endpoints_observed": sorted(snippet_endpoints),
        "pages": results,
    }
