"""RAG & MCP accuracy, noise, latency, and comparison harness."""

from __future__ import annotations

import json
import os
import re
import statistics
import subprocess
import sys
import time
from collections import defaultdict
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from ue5_docs_mcp.paths import source_checkout_root
from ue5_docs_mcp.quality.metrics import (
    dedupe_slugs,
    excerpt_hit_at_k,
    heading_hit_at_k,
    hit_at_k,
    mrr_at_k,
    ndcg_at_k,
    recall_at_k,
)
from ue5_docs_mcp.rag.chunker import extract_section
from ue5_docs_mcp.rag.store import RagStore, SearchHit

_JSON_FALLBACK_RE = re.compile(r"```json\s*\{\s*\"type\"\s*:", re.IGNORECASE)
_HTML_TAG_RE = re.compile(r"<(?!br\s*/?>)(/?[a-zA-Z][a-zA-Z0-9]*)\b[^>]*>")


def _percentile(sorted_vals: list[float], pct: float) -> float:
    if not sorted_vals:
        return 0.0
    idx = min(len(sorted_vals) - 1, max(0, int(len(sorted_vals) * pct) - 1))
    return sorted_vals[idx]


def _chunk_has_noise(text: str) -> bool:
    return bool(_JSON_FALLBACK_RE.search(text) or _HTML_TAG_RE.search(text))


def _leaf_heading(heading_path: str) -> str:
    if ">" in heading_path:
        return heading_path.split(">")[-1].strip()
    return heading_path.strip()


def _load_curated(path: Path) -> list[dict[str, Any]]:
    if not path.is_file():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        return list(data.get("queries") or [])
    if isinstance(data, list):
        return list(data)
    return []


def _load_known_items(path: Path) -> list[dict[str, Any]]:
    if not path.is_file():
        return []
    items: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s:
            items.append(json.loads(s))
    return items


def _eval_query_set(
    store: RagStore,
    queries: list[dict[str, Any]],
    mode: str,
    ue_dir: Path,
    *,
    measure_round_trip: bool = False,
) -> dict[str, Any]:
    in_scope = [q for q in queries if q.get("category") != "negative"]
    negatives = [q for q in queries if q.get("category") == "negative"]

    per_query: list[dict[str, Any]] = []
    latencies_ms: list[float] = []
    noise_chunks = 0
    total_chunks = 0
    rt_checks = 0
    rt_hits = 0

    for q in in_scope:
        section = str(q.get("section") or "") or None
        t0 = time.perf_counter()
        hits: list[SearchHit] = store.search(q["query"], max_results=10, section=section, mode=mode)
        latencies_ms.append((time.perf_counter() - t0) * 1000.0)

        for h in hits:
            total_chunks += 1
            if _chunk_has_noise(h.text):
                noise_chunks += 1
            if measure_round_trip and rt_checks < 200 and h.heading_path:
                leaf = _leaf_heading(h.heading_path)
                md_file = ue_dir / f"{h.slug}.md"
                if leaf and leaf.lower() != "overview" and md_file.is_file():
                    rt_checks += 1
                    if extract_section(md_file.read_text(encoding="utf-8"), leaf) is not None:
                        rt_hits += 1

        ranked = dedupe_slugs([h.slug for h in hits])
        relevant: dict[str, int] = {k: int(v) for k, v in (q.get("relevant") or {}).items()}
        expected_heading = str(q.get("expected_heading") or "")
        answer_keywords = list(q.get("answer_keywords") or [])

        rec: dict[str, Any] = {
            "id": q.get("id", ""),
            "category": q.get("category", ""),
            "query": q["query"],
            "hit@1": hit_at_k(ranked, relevant, 1),
            "recall@5": recall_at_k(ranked, relevant, 5),
            "recall@10": recall_at_k(ranked, relevant, 10),
            "mrr@10": mrr_at_k(ranked, relevant, 10),
            "ndcg@10": ndcg_at_k(ranked, relevant, 10),
            "heading_hit@5": heading_hit_at_k([h.heading_path for h in hits], expected_heading, 5)
            if expected_heading
            else None,
            "excerpt_hit@5": excerpt_hit_at_k([h.text for h in hits], answer_keywords, 5)
            if answer_keywords
            else None,
            "top1_score": hits[0].score if hits else 0.0,
            "top5": [
                {"slug": h.slug, "heading": h.heading_path, "score": round(h.score, 4)}
                for h in hits[:5]
            ],
        }
        per_query.append(rec)

    def summarize(items: list[dict[str, Any]]) -> dict[str, Any]:
        if not items:
            return {"count": 0}
        out: dict[str, Any] = {"count": len(items)}
        for metric in ("hit@1", "recall@5", "recall@10", "mrr@10", "ndcg@10"):
            out[metric] = round(sum(x[metric] for x in items) / len(items), 4)
        hh = [x["heading_hit@5"] for x in items if x["heading_hit@5"] is not None]
        if hh:
            out["heading_hit@5"] = round(sum(hh) / len(hh), 4)
        eh = [x["excerpt_hit@5"] for x in items if x["excerpt_hit@5"] is not None]
        if eh:
            out["excerpt_hit@5"] = round(sum(eh) / len(eh), 4)
        return out

    by_cat: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for rec in per_query:
        by_cat[str(rec["category"])].append(rec)

    neg_scores: list[float] = []
    for q in negatives:
        hits = store.search(q["query"], max_results=3, mode=mode)
        neg_scores.append(hits[0].score if hits else 0.0)

    in_scope_scores = sorted(x["top1_score"] for x in per_query)
    neg_sorted = sorted(neg_scores)

    worst = sorted(per_query, key=lambda x: (x["mrr@10"], x["ndcg@10"]))[:20]

    lat_sorted = sorted(latencies_ms)
    return {
        "overall": summarize(per_query),
        "by_category": {cat: summarize(items) for cat, items in sorted(by_cat.items())},
        "noise_rate": round(noise_chunks / total_chunks, 4) if total_chunks else 0.0,
        "noise_chunks": noise_chunks,
        "total_chunks_evaluated": total_chunks,
        "round_trip_heading_resolution": {
            "checked": rt_checks,
            "resolved": rt_hits,
            "rate": round(rt_hits / rt_checks, 4) if rt_checks else None,
        },
        "calibration": {
            "in_scope_mean_top1": round(statistics.mean(in_scope_scores), 4)
            if in_scope_scores
            else None,
            "negative_count": len(neg_sorted),
            "negative_mean_top1": round(statistics.mean(neg_sorted), 4) if neg_sorted else None,
            "negative_p95_top1": round(_percentile(neg_sorted, 0.95), 4) if neg_sorted else None,
        },
        "latency_ms": {
            "p50": round(statistics.median(lat_sorted), 2) if lat_sorted else 0.0,
            "p95": round(_percentile(lat_sorted, 0.95), 2) if lat_sorted else 0.0,
            "max": round(max(lat_sorted), 2) if lat_sorted else 0.0,
        },
        "worst_20": worst,
    }


def _measure_warm_latency(
    store: RagStore, queries: list[str], modes: Sequence[str]
) -> dict[str, dict[str, float]]:
    sample = queries[:12]
    if not sample:
        return {}
    # Warm up ONNX embedder once
    store.search(sample[0], mode="semantic")
    out: dict[str, dict[str, float]] = {}
    for mode in modes:
        times: list[float] = []
        for _ in range(3):
            for q in sample:
                t0 = time.perf_counter()
                store.search(q, max_results=8, mode=mode)
                times.append((time.perf_counter() - t0) * 1000.0)
        times.sort()
        out[mode] = {
            "p50_ms": round(statistics.median(times), 2),
            "p95_ms": round(_percentile(times, 0.95), 2),
            "max_ms": round(max(times), 2),
            "n": len(times),
        }
    return out


def _measure_cold_start(db_path: Path, query: str) -> float | None:
    code = (
        "import time; from pathlib import Path; "
        "t0 = time.perf_counter(); "
        "from ue5_docs_mcp.rag.store import RagStore; "
        f"s = RagStore(Path({str(db_path)!r})); "
        f"s.search({query!r}, mode='hybrid'); "
        "print(round((time.perf_counter() - t0) * 1000.0, 2))"
    )
    env = dict(os.environ)
    env.setdefault("HF_HUB_OFFLINE", "1")
    try:
        proc = subprocess.run(
            [sys.executable, "-c", code],
            capture_output=True,
            text=True,
            timeout=60,
            env=env,
            check=True,
        )
        return float(proc.stdout.strip().splitlines()[-1])
    except Exception:
        return None


async def _benchmark_mcp_stdio(docs_root: Path, version: str, queries: list[str]) -> dict[str, Any]:
    import anyio
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client

    params = StdioServerParameters(
        command=sys.executable,
        args=[
            "-m",
            "ue5_docs_mcp",
            "--docs-root",
            str(docs_root),
            "serve",
            "--default-version",
            version,
        ],
    )
    search_times: list[float] = []
    get_doc_times: list[float] = []
    list_sec_times: list[float] = []
    list_ver_times: list[float] = []
    search_chars: list[int] = []
    get_doc_chars: list[int] = []

    sample = (queries * 20)[:20] if queries else ["Lumen reflections"] * 20

    with anyio.fail_after(120):
        async with stdio_client(params) as (read, write), ClientSession(read, write) as session:
            t_init = time.perf_counter()
            await session.initialize()
            init_ms = round((time.perf_counter() - t_init) * 1000.0, 2)

            slug_to_fetch = "lumen-global-illumination-and-reflections-in-unreal-engine"
            for q in sample:
                t0 = time.perf_counter()
                res = await session.call_tool(
                    "search_docs", {"query": q, "max_results": 8, "version": version}
                )
                search_times.append((time.perf_counter() - t0) * 1000.0)
                txt = str(getattr(res.content[0], "text", "")) if res.content else ""
                search_chars.append(len(txt))

            for _ in range(20):
                t0 = time.perf_counter()
                res = await session.call_tool(
                    "get_doc", {"slug": slug_to_fetch, "max_chars": 8000, "version": version}
                )
                get_doc_times.append((time.perf_counter() - t0) * 1000.0)
                txt = str(getattr(res.content[0], "text", "")) if res.content else ""
                get_doc_chars.append(len(txt))

                t0 = time.perf_counter()
                await session.call_tool("list_sections", {"depth": 1, "version": version})
                list_sec_times.append((time.perf_counter() - t0) * 1000.0)

                t0 = time.perf_counter()
                await session.call_tool("list_versions", {})
                list_ver_times.append((time.perf_counter() - t0) * 1000.0)

    def lat_stats(vals: list[float]) -> dict[str, float]:
        s = sorted(vals)
        return {
            "p50_ms": round(statistics.median(s), 2),
            "p95_ms": round(_percentile(s, 0.95), 2),
            "max_ms": round(max(s), 2),
        }

    return {
        "handshake_ms": init_ms,
        "tools": {
            "search_docs": {
                **lat_stats(search_times),
                "mean_chars": round(statistics.mean(search_chars), 1),
                "mean_est_tokens": round(statistics.mean(search_chars) / 4.0, 1),
            },
            "get_doc": {
                **lat_stats(get_doc_times),
                "mean_chars": round(statistics.mean(get_doc_chars), 1),
                "mean_est_tokens": round(statistics.mean(get_doc_chars) / 4.0, 1),
            },
            "list_sections": lat_stats(list_sec_times),
            "list_versions": lat_stats(list_ver_times),
        },
    }


def _index_stats(store: RagStore, db_path: Path) -> dict[str, Any]:
    st = store.stats()
    row = store._conn.execute("SELECT AVG(LENGTH(text)) FROM chunks").fetchone()
    avg_chunk_chars = round(float(row[0] or 0.0), 1)
    build_sec_raw = store.meta.get("build_seconds")
    return {
        "db_path": str(db_path),
        "db_size_mb": round(db_path.stat().st_size / (1024 * 1024), 2),
        "documents": st["documents"],
        "chunks": st["chunks"],
        "avg_chunk_chars": avg_chunk_chars,
        "embedding_model": st["embedding_model"],
        "build_seconds": float(build_sec_raw) if build_sec_raw else None,
    }


def _default_eval_dir(version: str) -> Path:
    checkout = source_checkout_root()
    base = checkout if checkout is not None else Path.cwd()
    return base / "evals" / version


def format_eval_markdown(report: dict[str, Any]) -> str:
    """Format an evaluation report dict as Markdown."""
    idx = report["index"]
    lines = [
        f"# RAG / MCP Evaluation — UE {report['ue_version']}",
        "",
        f"- **Generated:** {report['generated_at']}",
        f"- **DB:** `{idx['db_path']}` ({idx['db_size_mb']} MB, "
        f"{idx['documents']:,} docs, {idx['chunks']:,} chunks, "
        f"avg {idx['avg_chunk_chars']} chars/chunk, model `{idx['embedding_model']}`)",
    ]
    if idx.get("build_seconds") is not None:
        lines.append(f"- **Index build time:** {idx['build_seconds']}s")
    if report.get("cold_start_ms") is not None:
        lines.append(
            f"- **Cold start (fresh process to first hybrid result):** {report['cold_start_ms']} ms"
        )
    lines.append("")

    for suite_key, suite_title in (
        ("curated", "Curated Benchmark (Primary)"),
        ("known_items", "Known-Item Benchmark (Exact Lookup / Regression Check)"),
    ):
        suite = report["suites"].get(suite_key)
        if not suite:
            continue
        lines.extend(
            [
                f"## {suite_title}",
                "",
                "| Mode | Queries | Hit@1 | Recall@5 | Recall@10 | MRR@10 | nDCG@10 | "
                "Noise | Excerpt@5 | RT Heading | p50 ms | p95 ms |",
                "| --- | ---: | ---: | ---: | ---: | ---: | ---: "
                "| ---: | ---: | ---: | ---: | ---: |",
            ]
        )
        for mode, data in suite.items():
            ov = data["overall"]
            eh = f"{ov['excerpt_hit@5']:.3f}" if "excerpt_hit@5" in ov else "-"
            rt = (
                f"{data['round_trip_heading_resolution']['rate']:.3f}"
                if data["round_trip_heading_resolution"]["rate"] is not None
                else "-"
            )
            lines.append(
                f"| {mode} | {ov['count']} | {ov.get('hit@1', 0):.3f} | "
                f"{ov.get('recall@5', 0):.3f} | {ov.get('recall@10', 0):.3f} | "
                f"{ov.get('mrr@10', 0):.3f} | {ov.get('ndcg@10', 0):.3f} | "
                f"{data['noise_rate'] * 100:.2f}% | {eh} | {rt} | "
                f"{data['latency_ms']['p50']} | {data['latency_ms']['p95']} |"
            )
        lines.append("")

        hybrid_data = suite.get("hybrid") or next(iter(suite.values()))
        if hybrid_data.get("by_category"):
            lines.extend(
                [
                    f"### {suite_title} — Breakdown by Category (hybrid)",
                    "",
                    "| Category | Count | Hit@1 | Recall@5 | Recall@10 | MRR@10 | nDCG@10 |",
                    "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
                ]
            )
            for cat, stats in hybrid_data["by_category"].items():
                lines.append(
                    f"| {cat} | {stats['count']} | {stats.get('hit@1', 0):.3f} | "
                    f"{stats.get('recall@5', 0):.3f} | {stats.get('recall@10', 0):.3f} | "
                    f"{stats.get('mrr@10', 0):.3f} | {stats.get('ndcg@10', 0):.3f} |"
                )
            lines.append("")

        cal = hybrid_data.get("calibration") or {}
        if cal.get("negative_count"):
            lines.extend(
                [
                    f"- **Score calibration (hybrid):** in-scope mean top-1 = "
                    f"`{cal['in_scope_mean_top1']}`, out-of-scope ({cal['negative_count']} "
                    f"negatives) mean = `{cal['negative_mean_top1']}`, "
                    f"p95 = `{cal['negative_p95_top1']}`",
                    "",
                ]
            )

    if report.get("warm_latency_ms"):
        lines.extend(
            [
                "## Warm Search Latency (3 passes)",
                "",
                "| Mode | p50 ms | p95 ms | max ms |",
                "| --- | ---: | ---: | ---: |",
            ]
        )
        for mode, st in report["warm_latency_ms"].items():
            lines.append(f"| {mode} | {st['p50_ms']} | {st['p95_ms']} | {st['max_ms']} |")
        lines.append("")

    mcp_bench = report.get("mcp_stdio")
    if mcp_bench:
        lines.extend(
            [
                f"## MCP End-to-End Stdio Benchmark (handshake: {mcp_bench['handshake_ms']} ms)",
                "",
                "| Tool | p50 ms | p95 ms | max ms | Mean chars | Est. tokens |",
                "| --- | ---: | ---: | ---: | ---: | ---: |",
            ]
        )
        for tool_name, st in mcp_bench["tools"].items():
            mc = st.get("mean_chars", "-")
            mt = st.get("mean_est_tokens", "-")
            lines.append(
                f"| `{tool_name}` | {st['p50_ms']} | {st['p95_ms']} | {st['max_ms']} "
                f"| {mc} | {mt} |"
            )
        lines.append("")

    return "\n".join(lines)


def run_eval(
    docs_dir: Path,
    version: str,
    out_dir: Path,
    *,
    db_path: Path | None = None,
    modes: Sequence[str] = ("hybrid", "semantic", "keyword"),
    skip_mcp: bool = False,
    curated_path: Path | None = None,
    known_items_path: Path | None = None,
) -> tuple[Path, Path]:
    """Evaluate RAG accuracy, noise, latency, and MCP stdio overhead."""
    docs_dir = docs_dir.resolve()
    target_db = (db_path or (docs_dir / "rag-index.db")).resolve()
    if not target_db.is_file():
        raise FileNotFoundError(
            f"RAG database not found: {target_db}. Run `ue5-docs index --version {version}` first."
        )

    eval_dir = _default_eval_dir(version)
    curated = _load_curated(curated_path or (eval_dir / "curated.json"))
    known_items = _load_known_items(known_items_path or (eval_dir / "known_items.jsonl"))
    if not curated and not known_items:
        raise FileNotFoundError(
            f"No query sets found in {eval_dir}. "
            f"Run `ue5-docs eval generate --version {version}` first."
        )

    ue_dir = docs_dir / "en-us" / "unreal-engine"
    store = RagStore(target_db)
    try:
        suites: dict[str, dict[str, Any]] = {}
        if curated:
            suites["curated"] = {
                mode: _eval_query_set(store, curated, mode, ue_dir, measure_round_trip=True)
                for mode in modes
            }
        if known_items:
            suites["known_items"] = {
                mode: _eval_query_set(store, known_items, mode, ue_dir) for mode in modes
            }

        sample_queries = [
            q["query"] for q in (curated or known_items) if q.get("category") != "negative"
        ]
        warm_latency = _measure_warm_latency(store, sample_queries, modes)
        idx_stats = _index_stats(store, target_db)
    finally:
        store.close()

    cold_start_ms = _measure_cold_start(
        target_db, sample_queries[0] if sample_queries else "Lumen reflections"
    )

    mcp_stdio: dict[str, Any] | None = None
    if not skip_mcp and db_path is None:
        import anyio

        mcp_stdio = anyio.run(_benchmark_mcp_stdio, docs_dir.parent, version, sample_queries)

    report: dict[str, Any] = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "ue_version": version,
        "index": idx_stats,
        "cold_start_ms": cold_start_ms,
        "warm_latency_ms": warm_latency,
        "suites": suites,
        "mcp_stdio": mcp_stdio,
    }

    out_dir.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y%m%d-%H%M%S", time.gmtime())
    json_path = out_dir / f"eval-{version}-{stamp}.json"
    md_path = out_dir / f"eval-{version}-{stamp}.md"
    json_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    md_path.write_text(format_eval_markdown(report), encoding="utf-8")
    return json_path, md_path


def compare_evals(path_a: Path, path_b: Path, out_path: Path | None = None) -> str:
    """Compare two eval JSON reports (baseline vs. candidate) and return Markdown deltas."""
    a = json.loads(path_a.read_text(encoding="utf-8"))
    b = json.loads(path_b.read_text(encoding="utf-8"))

    lines = [
        f"# Eval Comparison: `{path_a.name}` → `{path_b.name}`",
        "",
        "| Suite | Mode | Metric | Baseline | Candidate | Delta |",
        "| --- | --- | --- | ---: | ---: | ---: |",
    ]

    for suite in ("curated", "known_items"):
        sa = (a.get("suites") or {}).get(suite) or {}
        sb = (b.get("suites") or {}).get(suite) or {}
        for mode in sorted(set(sa) & set(sb)):
            oa = sa[mode]["overall"]
            ob = sb[mode]["overall"]
            for metric in ("hit@1", "recall@5", "recall@10", "mrr@10", "ndcg@10", "excerpt_hit@5"):
                if metric in oa and metric in ob:
                    va, vb = float(oa[metric]), float(ob[metric])
                    lines.append(
                        f"| {suite} | {mode} | {metric} | {va:.4f} | {vb:.4f} | {vb - va:+.4f} |"
                    )
            na, nb = float(sa[mode]["noise_rate"]), float(sb[mode]["noise_rate"])
            lines.append(
                f"| {suite} | {mode} | noise_rate | {na * 100:.2f}% | {nb * 100:.2f}% | "
                f"{(nb - na) * 100:+.2f}% |"
            )

    md = "\n".join(lines) + "\n"
    if out_path is not None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(md, encoding="utf-8")
    return md
