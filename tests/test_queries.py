from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

from ue5_docs_mcp.quality.queries import generate_known_items


def test_generate_known_items_is_deterministic_and_extracts_all_categories(
    tmp_path: Path, sample_corpus: Callable[..., Path]
) -> None:
    docs = sample_corpus(tmp_path / "docs" / "5.8", "5.8")
    extra = docs / "en-us" / "unreal-engine" / "actor-replication.md"
    extra.write_text(
        extra.read_text(encoding="utf-8")
        + "\n## Conditional Property Replication Rules\n\nBody.\n",
        encoding="utf-8",
    )
    out1 = tmp_path / "ki1.jsonl"
    out2 = tmp_path / "ki2.jsonl"

    n1 = generate_known_items(docs, out1, seed=42)
    n2 = generate_known_items(docs, out2, seed=42)
    assert n1 == n2 and n1 >= 4
    assert out1.read_text(encoding="utf-8") == out2.read_text(encoding="utf-8")

    records = [json.loads(ln) for ln in out1.read_text(encoding="utf-8").splitlines()]
    cats = {r["category"] for r in records}
    assert {"title", "heading", "identifier"} <= cats
    ident_queries = {r["query"] for r in records if r["category"] == "identifier"}
    assert "UCharacterMovementComponent" in ident_queries


def test_generate_known_items_filters_generic_headings(tmp_path: Path) -> None:
    ue = tmp_path / "docs" / "5.8" / "en-us" / "unreal-engine"
    ue.mkdir(parents=True)
    (ue / "sample-page.md").write_text(
        "# Sample Page\n\n## Overview\n\n## Custom Specific Workflow Title\n\nBody.\n",
        encoding="utf-8",
    )
    out = tmp_path / "ki.jsonl"
    generate_known_items(tmp_path / "docs" / "5.8", out)
    queries = [json.loads(ln)["query"] for ln in out.read_text(encoding="utf-8").splitlines()]
    assert "Overview" not in queries
    assert "Custom Specific Workflow Title" in queries
