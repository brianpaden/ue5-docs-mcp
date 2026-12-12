"""Scrape Unreal Engine docs from dev.epicgames.com into ``<docs-root>/<version>/`` Markdown."""

from __future__ import annotations

import json
import re
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from ue5_docs_mcp.scraper.client import (
    BASE_API_URL,
    BASE_DOC_URL,
    HttpSession,
    RateLimiter,
    fetch_document_with_retries,
    fetch_json_with_retries,
    make_scraper,
)
from ue5_docs_mcp.scraper.deps import require_scrape_deps
from ue5_docs_mcp.scraper.render import (
    block_to_markdown,
    normalize_ws,
    rel_markdown_path,
    safe_file_segment,
)

DEFAULT_START_PATH = "en-us/unreal-engine/understanding-the-basics-of-unreal-engine"

Entry = dict[str, Any]
Success = tuple[str, str, str]  # (title, source_url, rel_file)
Failure = dict[str, Any]


@dataclass
class ScrapeOptions:
    out_dir: Path
    start_path: str = DEFAULT_START_PATH
    application_version: str = ""
    max_pages: int = 0
    delay: float = 0.5
    retries: int = 4
    retry_backoff: float = 2.0
    max_backoff: float = 120.0
    pending_json: str = "pending-routes.json"
    retry_failures_from: str = ""
    skip_existing: bool = True
    workers: int = 1
    save_toc: bool = True


@dataclass
class ScrapeResult:
    out_dir: Path
    app_version: str
    total: int
    exported: int
    failures: int


# ---------------------------------------------------------------------------
# ToC helpers
# ---------------------------------------------------------------------------


def collect_entries(entries: list[Entry]) -> list[Entry]:
    """Flatten the ToC tree into an ordered list (DFS, preserving order)."""
    out: list[Entry] = []

    def walk(nodes: list[Entry]) -> None:
        for e in nodes or []:
            out.append(e)
            walk(e.get("sub_entries") or [])

    walk(entries)
    return out


def parse_failures_markdown(path: Path) -> list[str]:
    if not path.exists():
        return []
    routes: list[str] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^- `([^`]+)`: ", line.strip())
        if m:
            routes.append(m.group(1))
    return routes


# ---------------------------------------------------------------------------
# Per-page processing
# ---------------------------------------------------------------------------


@dataclass
class _PageContext:
    locale: str
    app_slug: str
    app_version: str
    out_dir: Path
    hash_to_relpath: dict[str, str]
    rate_limiter: RateLimiter
    opts: ScrapeOptions


def process_entry(
    scraper: HttpSession, entry: Entry, ctx: _PageContext
) -> tuple[bool, bool, Success | None, Failure | None]:
    """Fetch and render one page. Returns ``(ok, skipped, success, failure)``."""
    slug = entry.get("slug") or ""
    if not slug:
        return False, False, None, None

    page_path = entry.get("page_path") or f"{ctx.locale}/{ctx.app_slug}/{slug}"
    rel_file = rel_markdown_path(page_path, ctx.locale, ctx.app_slug, slug)
    source_url = f"{BASE_DOC_URL}/{page_path}"

    dest = ctx.out_dir / rel_file
    if ctx.opts.skip_existing and dest.exists():
        lines = dest.read_text(encoding="utf-8").splitlines()
        first_line = lines[0] if lines else ""
        title = first_line.lstrip("# ").strip() if first_line.startswith("#") else slug
        return True, True, (title, source_url, rel_file), None

    doc, err, attempts = fetch_document_with_retries(
        scraper=scraper,
        page_path=page_path,
        app_version=ctx.app_version,
        retries=max(0, ctx.opts.retries),
        retry_backoff=ctx.opts.retry_backoff,
        rate_limiter=ctx.rate_limiter,
        max_backoff=ctx.opts.max_backoff,
    )
    if doc is None:
        failure = {"path": page_path, "error": err or "Unknown error", "attempts": attempts}
        return False, False, None, failure

    title = normalize_ws(doc.get("title") or entry.get("title") or slug)
    rendered = [block_to_markdown(block, ctx.hash_to_relpath) for block in doc.get("blocks") or []]
    body = "\n\n".join(b for b in rendered if b and b.strip())
    md_content = (
        f"# {title}\n\n"
        f"> Source: {source_url}\n\n"
        f"> Application Version: {ctx.app_version or 'default'}\n\n"
        f"{body}\n"
    )
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(md_content, encoding="utf-8")
    return True, False, (title, source_url, rel_file), None


# ---------------------------------------------------------------------------
# Orchestration
# ---------------------------------------------------------------------------


def _load_or_fetch_toc(
    opts: ScrapeOptions, scraper: HttpSession, rate_limiter: RateLimiter, toc_tree_path: Path
) -> dict[str, Any]:
    if opts.skip_existing and toc_tree_path.exists():
        try:
            cached = json.loads(toc_tree_path.read_text(encoding="utf-8"))
            cached_ver = cached.get("application_version") or ""
            if (
                cached.get("start_path") == opts.start_path
                and cached.get("entries")
                and (not opts.application_version or cached_ver == opts.application_version)
            ):
                print(f"Loaded cached Table of Contents from {toc_tree_path}")
                return dict(cached)
        except (OSError, ValueError):
            pass

    params: dict[str, str] = {"path": opts.start_path}
    if opts.application_version:
        params["application_version"] = opts.application_version

    print("Fetching Table of Contents...")
    toc, err, attempts = fetch_json_with_retries(
        scraper=scraper,
        url=f"{BASE_API_URL}/table_of_content.json",
        params=params,
        rate_limiter=rate_limiter,
        retries=max(0, opts.retries),
        retry_backoff=opts.retry_backoff,
        max_backoff=opts.max_backoff,
        label="table_of_content.json",
    )
    if toc is None:
        raise RuntimeError(f"Failed to fetch Table of Contents after {attempts} attempt(s): {err}")
    return toc


def _build_hash_map(all_entries: list[Entry], locale: str, app_slug: str) -> dict[str, str]:
    hash_to_relpath: dict[str, str] = {}
    for e in all_entries:
        slug = safe_file_segment(e.get("slug") or "")
        page_path = e.get("page_path") or f"{locale}/{app_slug}/{slug}"
        if e.get("document_hash_id"):
            hash_to_relpath[e["document_hash_id"]] = rel_markdown_path(
                page_path, locale, app_slug, slug
            )
    return hash_to_relpath


def _write_reports(
    opts: ScrapeOptions,
    out_dir: Path,
    app_version: str,
    total: int,
    successes: list[Success],
    failures: list[Failure],
) -> Path:
    retry_mode = bool(opts.retry_failures_from)
    if not retry_mode:
        index_lines = [
            "# Unreal Engine Docs Export",
            "",
            f"- Start path: `{opts.start_path}`",
            f"- Application version: `{app_version}`",
            f"- Pages exported: `{len(successes)}`",
            f"- Failures: `{len(failures)}`",
            "",
            "## Pages",
            "",
        ]
        index_lines.extend(f"- [{t}]({rel.replace(chr(92), '/')})" for t, _, rel in successes)
        (out_dir / "INDEX.md").write_text("\n".join(index_lines), encoding="utf-8")
    else:
        retry_lines = [
            "# Incremental Retry Report",
            "",
            f"- Source failures file: `{opts.retry_failures_from}`",
            f"- Application version: `{app_version}`",
            f"- Recovered in this run: `{len(successes)}`",
            f"- Still pending: `{len(failures)}`",
            "",
        ]
        if successes:
            retry_lines += ["## Recovered", ""]
            retry_lines.extend(f"- [{t}]({rel.replace(chr(92), '/')})" for t, _, rel in successes)
            retry_lines.append("")
        (out_dir / "RETRY-REPORT.md").write_text("\n".join(retry_lines), encoding="utf-8")

    pending_path = out_dir / opts.pending_json
    pending_path.write_text(
        json.dumps(
            {
                "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "mode": "retry" if retry_mode else "full",
                "start_path": opts.start_path,
                "application_version": app_version,
                "total_entries": total,
                "exported": len(successes),
                "pending_count": len(failures),
                "pending": failures,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    failures_md = out_dir / "FAILURES.md"
    if failures:
        fail_lines = ["# Failures", ""]
        fail_lines.extend(
            f"- `{f['path']}`: {f['error']} (attempts={f.get('attempts', '?')})" for f in failures
        )
        failures_md.write_text("\n".join(fail_lines), encoding="utf-8")
    else:
        failures_md.unlink(missing_ok=True)
    return pending_path


def run_scrape(opts: ScrapeOptions) -> ScrapeResult:
    """Scrape the documentation tree described by ``opts``."""
    require_scrape_deps()

    start_parts = [p for p in opts.start_path.strip("/").split("/") if p]
    if len(start_parts) < 3:
        raise ValueError("start-path must look like: en-us/unreal-engine/some-page")
    locale, app_slug = start_parts[0], start_parts[1]

    out_dir = opts.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    scraper = make_scraper()
    rate_limiter = RateLimiter(min_interval=max(0.0, opts.delay))
    toc_tree_path = out_dir / "toc-tree.json"
    retry_mode = bool(opts.retry_failures_from)

    toc = _load_or_fetch_toc(opts, scraper, rate_limiter, toc_tree_path)
    app_version = str(
        opts.application_version
        or toc.get("application_version")
        or (toc.get("all_versions") or [""])[0]
    )

    # Save the full hierarchical ToC tree (used by the guide builder and the indexer)
    if opts.save_toc and not retry_mode:
        toc_tree_path.write_text(
            json.dumps(
                {
                    "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                    "start_path": opts.start_path,
                    "application_version": app_version,
                    "entries": toc.get("entries") or [],
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )
        print(f"ToC tree saved to {toc_tree_path}")

    all_entries = collect_entries(toc.get("entries") or [])
    entries = all_entries

    if retry_mode:
        retry_path = Path(opts.retry_failures_from)
        entries = [
            {
                "slug": r.split("/")[-1],
                "page_path": r,
                # Preserve document_hash_id from the original ToC so links still resolve
                "document_hash_id": next(
                    (
                        e.get("document_hash_id")
                        for e in all_entries
                        if e.get("page_path") == r or e.get("slug") == r.split("/")[-1]
                    ),
                    None,
                ),
            }
            for r in parse_failures_markdown(retry_path)
        ]
        print(f"Retry mode enabled. Routes loaded from {retry_path}: {len(entries)}")
    elif opts.max_pages > 0:
        entries = entries[: opts.max_pages]

    ctx = _PageContext(
        locale=locale,
        app_slug=app_slug,
        app_version=app_version,
        out_dir=out_dir,
        hash_to_relpath=_build_hash_map(all_entries, locale, app_slug),
        rate_limiter=rate_limiter,
        opts=opts,
    )

    successes: list[Success] = []
    failures: list[Failure] = []
    total = len(entries)
    workers = max(1, opts.workers)
    print(f"Processing {total} pages with {workers} worker(s). skip_existing={opts.skip_existing}")

    def record(idx: int, page_path: str, result: tuple[bool, bool, Any, Any]) -> None:
        ok, skipped, success, failure = result
        if ok and success:
            successes.append(success)
            print(f"[{idx}/{total}] {'SKIP' if skipped else 'OK  '} {page_path}")
        elif failure:
            failures.append(failure)
            print(
                f"[{idx}/{total}] FAIL {page_path}: {failure['error']} "
                f"(attempts={failure['attempts']})"
            )

    def safe_process(session: HttpSession, entry: Entry) -> tuple[bool, bool, Any, Any]:
        try:
            return process_entry(session, entry, ctx)
        except Exception as exc:
            return (
                False,
                False,
                None,
                {
                    "path": entry.get("page_path") or entry.get("slug") or "",
                    "error": str(exc),
                    "attempts": 1,
                },
            )

    if workers == 1:
        for idx, entry in enumerate(entries, start=1):
            page_path = entry.get("page_path") or entry.get("slug") or ""
            record(idx, page_path, safe_process(scraper, entry))
    else:
        # cloudscraper sessions are not thread-safe: one session per worker thread
        local = threading.local()

        def worker_fn(entry: Entry) -> tuple[bool, bool, Any, Any]:
            if not hasattr(local, "scraper"):
                local.scraper = make_scraper()
            return safe_process(local.scraper, entry)

        with ThreadPoolExecutor(max_workers=workers) as executor:
            future_map = {
                executor.submit(worker_fn, entry): (idx, entry)
                for idx, entry in enumerate(entries, start=1)
            }
            for future in as_completed(future_map):
                idx, entry = future_map[future]
                record(idx, entry.get("page_path") or entry.get("slug") or "", future.result())

    pending_path = _write_reports(opts, out_dir, app_version, total, successes, failures)
    print(
        f"Done. Exported {len(successes)} pages to {out_dir}. "
        f"Failures: {len(failures)}. Pending report: {pending_path}"
    )
    return ScrapeResult(
        out_dir=out_dir,
        app_version=app_version,
        total=total,
        exported=len(successes),
        failures=len(failures),
    )
