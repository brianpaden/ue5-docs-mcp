"""Unified ``ue5-docs`` command-line interface.

Subcommands import their implementation lazily so that, e.g., ``serve`` never
loads the scraper dependencies and ``scrape`` never loads the ONNX embedder.
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import TYPE_CHECKING, TypeAlias

from ue5_docs_mcp import __version__

if TYPE_CHECKING:
    SubParsers: TypeAlias = argparse._SubParsersAction[argparse.ArgumentParser]

DEFAULT_START_PATH = "en-us/unreal-engine/understanding-the-basics-of-unreal-engine"


def _common_parent() -> argparse.ArgumentParser:
    """Options accepted both before and after the subcommand name."""
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument(
        "--docs-root",
        type=Path,
        default=argparse.SUPPRESS,
        help="Versioned docs root containing <version>/ folders (env: UE5_DOCS_ROOT)",
    )
    return common


_COMMON = _common_parent()


# ---------------------------------------------------------------------------
# Parser
# ---------------------------------------------------------------------------


def _add_serve_parser(sub: SubParsers) -> None:
    p = sub.add_parser("serve", parents=[_COMMON], help="Run the MCP server (stdio by default)")
    p.add_argument(
        "--docs-dir",
        type=Path,
        default=None,
        help="Explicit single docs directory (e.g. docs/5.8)",
    )
    p.add_argument(
        "--default-version",
        default="",
        help="Default UE version to serve (e.g. 5.8). Defaults to the highest discovered version.",
    )
    p.add_argument(
        "--transport",
        choices=["stdio", "streamable-http", "sse"],
        default="stdio",
        help="MCP transport protocol (default: stdio)",
    )
    p.add_argument("--host", default="127.0.0.1", help="Bind host for HTTP/SSE transports")
    p.add_argument("--port", type=int, default=8080, help="Bind port for HTTP/SSE transports")


def _add_index_parser(sub: SubParsers) -> None:
    from ue5_docs_mcp.rag.embeddings import DEFAULT_EMBEDDING_MODEL

    p = sub.add_parser(
        "index", parents=[_COMMON], help="Build or incrementally update the hybrid RAG index"
    )
    target = p.add_mutually_exclusive_group()
    target.add_argument(
        "--docs-dir", type=Path, default=None, help="Explicit docs directory (e.g. docs/5.8)"
    )
    target.add_argument(
        "--version",
        default="",
        help="UE version to index (e.g. 5.8). Defaults to the highest discovered version.",
    )
    target.add_argument("--all", action="store_true", help="Index all discovered UE versions")
    p.add_argument("--model", default=DEFAULT_EMBEDDING_MODEL, help="fastembed model name")
    p.add_argument("--batch-size", type=int, default=64, help="Embedding batch size")
    p.add_argument("--max-chars", type=int, default=1600, help="Target max characters per chunk")
    p.add_argument(
        "--overlap-chars", type=int, default=180, help="Overlap characters between split chunks"
    )
    p.add_argument(
        "--max-files", type=int, default=0, help="Limit files to index (0 = all; for testing)"
    )
    p.add_argument("--force", action="store_true", help="Rebuild the RAG index from scratch")


def _add_scrape_parser(sub: SubParsers) -> None:
    p = sub.add_parser(
        "scrape",
        parents=[_COMMON],
        help="Scrape docs from dev.epicgames.com (requires the 'scrape' extra)",
    )
    p.add_argument(
        "--start-path", default=DEFAULT_START_PATH, help="Path in format locale/application/slug"
    )
    p.add_argument("--application-version", default="", help="UE version to scrape (e.g. 5.8)")
    p.add_argument(
        "--out-dir",
        type=Path,
        default=None,
        help="Output directory (default: <docs-root>/<application-version>)",
    )
    p.add_argument("--max-pages", type=int, default=0, help="0 = all")
    p.add_argument(
        "--delay",
        type=float,
        default=0.5,
        help="Minimum seconds between requests, globally across workers (default: 0.5)",
    )
    p.add_argument(
        "--retries", type=int, default=4, help="Retries per request on 429/transient errors"
    )
    p.add_argument(
        "--retry-backoff", type=float, default=2.0, help="Base seconds for exponential backoff"
    )
    p.add_argument(
        "--max-backoff", type=float, default=120.0, help="Maximum seconds to sleep during backoff"
    )
    p.add_argument(
        "--pending-json",
        default="pending-routes.json",
        help="File name for the pending routes report inside out-dir",
    )
    p.add_argument(
        "--retry-failures-from",
        default="",
        help="Path to FAILURES.md to retry only pending routes (incremental mode)",
    )
    p.add_argument(
        "--skip-existing",
        action="store_true",
        default=True,
        help="Skip pages that already have a local .md file (default: True)",
    )
    p.add_argument(
        "--force", action="store_true", help="Overwrite existing .md files (disables skipping)"
    )
    p.add_argument(
        "--workers", type=int, default=1, help="Parallel download workers (default: 1 = serial)"
    )
    p.add_argument(
        "--save-toc",
        action="store_true",
        default=True,
        help="Save the hierarchical ToC tree to toc-tree.json (default: True)",
    )
    p.add_argument(
        "--save-raw",
        action="store_true",
        default=False,
        help="Also save raw document.json payloads under <out-dir>/raw/",
    )
    p.add_argument(
        "--raw-only",
        action="store_true",
        default=False,
        help="Fetch and cache raw JSON under <out-dir>/raw/ without writing Markdown",
    )


def _add_guide_parser(sub: SubParsers) -> None:
    p = sub.add_parser(
        "guide", parents=[_COMMON], help="Generate GUIDE_INDEX.md, GUIDE_BOOK.md, or mkdocs.yml"
    )
    p.add_argument(
        "--mode",
        choices=["index", "book", "mkdocs"],
        default="index",
        help="Output type (default: index)",
    )
    target = p.add_mutually_exclusive_group()
    target.add_argument("--docs-dir", type=Path, default=None, help="Explicit docs directory")
    target.add_argument(
        "--version", default="", help="UE version to use (defaults to the highest discovered)"
    )
    p.add_argument("--start-path", default="", help="Override the ToC start path")
    p.add_argument("--application-version", default="", help="Override the reported UE version")
    p.add_argument("--toc-file", type=Path, default=None, help="Path to a saved toc-tree.json")
    p.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Output file (default: <docs-dir>/GUIDE_*.md, or ./mkdocs.yml for mkdocs)",
    )
    p.add_argument("--site-name", default="Unreal Engine Docs", help="Site name for mkdocs mode")
    p.add_argument(
        "--verbose", "-v", action="store_true", help="Print missing files while building the book"
    )


def _add_audit_parser(sub: SubParsers) -> None:
    p = sub.add_parser(
        "audit",
        parents=[_COMMON],
        help="Audit scraped Markdown fidelity against raw JSON and optional live browser pages",
    )
    target = p.add_mutually_exclusive_group()
    target.add_argument("--docs-dir", type=Path, default=None, help="Explicit docs directory")
    target.add_argument(
        "--version", default="", help="UE version to audit (defaults to highest discovered)"
    )
    p.add_argument(
        "--live-sample",
        type=int,
        default=0,
        help="Also inspect N live pages with Playwright (requires the 'browser' extra)",
    )
    p.add_argument(
        "--out-dir",
        type=Path,
        default=Path("reports"),
        help="Directory to write audit reports (default: reports)",
    )
    p.add_argument("--seed", type=int, default=42, help="Random seed for live sample selection")


def _add_eval_parser(sub: SubParsers) -> None:
    ep = sub.add_parser(
        "eval", parents=[_COMMON], help="Generate query sets and evaluate RAG/MCP accuracy & speed"
    )
    esub = ep.add_subparsers(dest="eval_command", metavar="<eval-command>")

    gen = esub.add_parser(
        "generate", parents=[_COMMON], help="Generate known-item eval queries from corpus Markdown"
    )
    g_target = gen.add_mutually_exclusive_group()
    g_target.add_argument("--docs-dir", type=Path, default=None, help="Explicit docs directory")
    g_target.add_argument(
        "--version", default="", help="UE version (defaults to highest discovered)"
    )
    gen.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Output JSONL path (default: evals/<version>/known_items.jsonl)",
    )
    gen.add_argument("--seed", type=int, default=42, help="Deterministic sampling seed")

    run_p = esub.add_parser(
        "run", parents=[_COMMON], help="Run RAG accuracy, noise, latency, and MCP stdio benchmarks"
    )
    r_target = run_p.add_mutually_exclusive_group()
    r_target.add_argument("--docs-dir", type=Path, default=None, help="Explicit docs directory")
    r_target.add_argument(
        "--version", default="", help="UE version (defaults to highest discovered)"
    )
    run_p.add_argument(
        "--db",
        type=Path,
        default=None,
        help="Override rag-index.db path for in-process A/B comparison",
    )
    run_p.add_argument(
        "--modes",
        default="hybrid,semantic,keyword",
        help="Comma-separated retrieval modes (default: hybrid,semantic,keyword)",
    )
    run_p.add_argument(
        "--skip-mcp",
        action="store_true",
        default=False,
        help="Skip spawning the MCP stdio server benchmark",
    )
    run_p.add_argument(
        "--out-dir",
        type=Path,
        default=Path("reports"),
        help="Directory to write eval reports (default: reports)",
    )

    cmp_p = esub.add_parser(
        "compare", parents=[_COMMON], help="Compare two eval JSON reports side by side"
    )
    cmp_p.add_argument("report_a", type=Path, help="Baseline eval JSON report")
    cmp_p.add_argument("report_b", type=Path, help="Candidate eval JSON report")
    cmp_p.add_argument("--out", type=Path, default=None, help="Optional Markdown output path")


def _add_render_parser(sub: SubParsers) -> None:
    p = sub.add_parser(
        "render",
        parents=[_COMMON],
        help="Re-render Markdown files offline from cached <docs-dir>/raw/*.json",
    )
    target = p.add_mutually_exclusive_group()
    target.add_argument("--docs-dir", type=Path, default=None, help="Explicit docs directory")
    target.add_argument(
        "--version", default="", help="UE version to re-render (defaults to highest discovered)"
    )
    p.add_argument(
        "--slug",
        action="append",
        default=[],
        help="Optional slug(s) to re-render (repeatable; defaults to all cached raw JSONs)",
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ue5-docs",
        description="Versioned Unreal Engine documentation: hybrid RAG MCP server and tooling.",
    )
    parser.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument(
        "--docs-root",
        type=Path,
        default=None,
        help="Versioned docs root containing <version>/ folders (env: UE5_DOCS_ROOT)",
    )
    sub = parser.add_subparsers(dest="command", metavar="<command>")
    _add_serve_parser(sub)
    _add_index_parser(sub)
    _add_scrape_parser(sub)
    _add_guide_parser(sub)
    _add_render_parser(sub)
    _add_audit_parser(sub)
    _add_eval_parser(sub)
    sub.add_parser(
        "versions", parents=[_COMMON], help="List discovered UE doc versions and RAG index status"
    )
    return parser


# ---------------------------------------------------------------------------
# Command handlers
# ---------------------------------------------------------------------------


def _cmd_serve(args: argparse.Namespace) -> int:
    from ue5_docs_mcp.server import app

    app.configure(
        docs_root=args.docs_root,
        explicit_docs_dir=args.docs_dir,
        default_version=args.default_version or None,
    )
    app.run(transport=args.transport, host=args.host, port=args.port)
    return 0


def _resolve_single_docs_dir(
    docs_root: Path | None, docs_dir: Path | None, version: str
) -> Path | None:
    """Return the docs dir for ``--docs-dir`` / ``--version`` (or the newest version)."""
    if docs_dir is not None:
        return docs_dir.resolve()

    from ue5_docs_mcp.paths import resolve_docs_root
    from ue5_docs_mcp.versions import discover_versions, select_default_version

    root = resolve_docs_root(docs_root)
    versions = discover_versions(root)
    if not versions:
        print(f"error: no UE documentation versions found under {root}", file=sys.stderr)
        return None
    if version and version not in versions:
        print(
            f"error: version '{version}' not found under {root}. "
            f"Available: {', '.join(sorted(versions))}",
            file=sys.stderr,
        )
        return None
    chosen = select_default_version(versions, preferred=version or None)
    assert chosen is not None
    return versions[chosen].docs_dir


def _cmd_index(args: argparse.Namespace) -> int:
    from ue5_docs_mcp.rag.indexer import build_index_for_dir

    targets: list[Path]
    if args.all:
        from ue5_docs_mcp.paths import resolve_docs_root
        from ue5_docs_mcp.versions import discover_versions

        root = resolve_docs_root(args.docs_root)
        targets = [info.docs_dir for info in discover_versions(root).values()]
        if not targets:
            print(f"error: no UE documentation versions found under {root}", file=sys.stderr)
            return 1
    else:
        single = _resolve_single_docs_dir(args.docs_root, args.docs_dir, args.version)
        if single is None:
            return 1
        targets = [single]

    for target in targets:
        build_index_for_dir(
            target,
            model_name=args.model,
            batch_size=args.batch_size,
            max_chars=args.max_chars,
            overlap_chars=args.overlap_chars,
            force=args.force,
            max_files=args.max_files,
        )
    return 0


def _cmd_scrape(args: argparse.Namespace) -> int:
    from ue5_docs_mcp.scraper.deps import MissingScrapeDependencies, require_scrape_deps

    try:
        require_scrape_deps()
    except MissingScrapeDependencies as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    from ue5_docs_mcp.paths import resolve_docs_root
    from ue5_docs_mcp.scraper.scrape import ScrapeOptions, run_scrape

    out_dir = args.out_dir
    if out_dir is None:
        root = resolve_docs_root(args.docs_root, must_exist=False)
        out_dir = root / (args.application_version or "latest")

    run_scrape(
        ScrapeOptions(
            out_dir=out_dir,
            start_path=args.start_path,
            application_version=args.application_version,
            max_pages=args.max_pages,
            delay=args.delay,
            retries=args.retries,
            retry_backoff=args.retry_backoff,
            max_backoff=args.max_backoff,
            pending_json=args.pending_json,
            retry_failures_from=args.retry_failures_from,
            skip_existing=args.skip_existing and not args.force,
            workers=args.workers,
            save_toc=args.save_toc,
            save_raw=args.save_raw,
            raw_only=args.raw_only,
        )
    )
    return 0


def _cmd_guide(args: argparse.Namespace) -> int:
    from ue5_docs_mcp.guide.builder import build_guide

    docs_dir = _resolve_single_docs_dir(args.docs_root, args.docs_dir, args.version)
    if docs_dir is None:
        return 1
    build_guide(
        mode=args.mode,
        docs_dir=docs_dir,
        out_path=args.out,
        toc_file=args.toc_file,
        app_version=args.application_version,
        start_path=args.start_path,
        site_name=args.site_name,
        verbose=args.verbose,
    )
    return 0


def _cmd_versions(args: argparse.Namespace) -> int:
    from ue5_docs_mcp.server import app

    app.configure(docs_root=args.docs_root)
    print(app.list_versions())
    return 0


def _cmd_audit(args: argparse.Namespace) -> int:
    from ue5_docs_mcp.quality.fidelity import run_audit
    from ue5_docs_mcp.versions import detect_version_for_dir

    docs_dir = _resolve_single_docs_dir(args.docs_root, args.docs_dir, args.version)
    if docs_dir is None:
        return 1

    ver = args.version or detect_version_for_dir(docs_dir)
    try:
        json_path, md_path = run_audit(
            docs_dir=docs_dir,
            out_dir=args.out_dir,
            live_sample=args.live_sample,
            version=ver,
            seed=args.seed,
        )
    except RuntimeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    print(f"Audit report written:\n  JSON: {json_path}\n  Markdown: {md_path}")
    return 0


def _cmd_eval(args: argparse.Namespace) -> int:
    subcmd = getattr(args, "eval_command", None)
    if not subcmd:
        print("error: specify an eval subcommand: generate, run, or compare", file=sys.stderr)
        return 1

    if subcmd == "generate":
        from ue5_docs_mcp.paths import source_checkout_root
        from ue5_docs_mcp.quality.queries import generate_known_items
        from ue5_docs_mcp.versions import detect_version_for_dir

        docs_dir = _resolve_single_docs_dir(args.docs_root, args.docs_dir, args.version)
        if docs_dir is None:
            return 1
        ver = args.version or detect_version_for_dir(docs_dir)
        base = source_checkout_root() or Path.cwd()
        out_path = args.out or (base / "evals" / ver / "known_items.jsonl")
        count = generate_known_items(docs_dir, out_path, seed=args.seed)
        print(f"Generated {count} known-item queries -> {out_path}")
        return 0

    if subcmd == "run":
        from ue5_docs_mcp.quality.evaluate import run_eval
        from ue5_docs_mcp.versions import detect_version_for_dir

        docs_dir = _resolve_single_docs_dir(args.docs_root, args.docs_dir, args.version)
        if docs_dir is None:
            return 1
        ver = args.version or detect_version_for_dir(docs_dir)
        modes = [m.strip() for m in args.modes.split(",") if m.strip()]
        json_path, md_path = run_eval(
            docs_dir=docs_dir,
            version=ver,
            out_dir=args.out_dir,
            db_path=args.db,
            modes=modes,
            skip_mcp=args.skip_mcp,
        )
        print(f"Eval report written:\n  JSON: {json_path}\n  Markdown: {md_path}")
        return 0

    if subcmd == "compare":
        from ue5_docs_mcp.quality.evaluate import compare_evals

        md = compare_evals(args.report_a, args.report_b, out_path=args.out)
        print(md)
        return 0

    return 1


def _cmd_render(args: argparse.Namespace) -> int:
    from ue5_docs_mcp.scraper.deps import MissingScrapeDependencies, require_scrape_deps

    try:
        require_scrape_deps()
    except MissingScrapeDependencies as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    from ue5_docs_mcp.scraper.scrape import render_from_raw

    docs_dir = _resolve_single_docs_dir(args.docs_root, args.docs_dir, args.version)
    if docs_dir is None:
        return 1
    render_from_raw(docs_dir, slugs=args.slug or None)
    return 0


_HANDLERS = {
    "serve": _cmd_serve,
    "index": _cmd_index,
    "scrape": _cmd_scrape,
    "guide": _cmd_guide,
    "render": _cmd_render,
    "audit": _cmd_audit,
    "eval": _cmd_eval,
    "versions": _cmd_versions,
}


# ---------------------------------------------------------------------------
# Entry points
# ---------------------------------------------------------------------------


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not args.command:
        parser.print_help()
        return 1
    return _HANDLERS[args.command](args)


def serve_main() -> int:
    """Entry point for the ``ue5-docs-mcp`` alias: ``ue5-docs serve [args...]``."""
    return main(["serve", *sys.argv[1:]])


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
