from __future__ import annotations

import math

from ue5_docs_mcp.quality.metrics import (
    dedupe_slugs,
    excerpt_hit_at_k,
    heading_hit_at_k,
    hit_at_k,
    mrr_at_k,
    ndcg_at_k,
    recall_at_k,
)


def test_dedupe_slugs_preserves_order() -> None:
    assert dedupe_slugs(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]


def test_hit_recall_mrr() -> None:
    rel = {"b": 2, "d": 1, "ignored": 0}
    ranked = ["a", "b", "c", "d"]
    assert hit_at_k(ranked, rel, 1) == 0.0
    assert hit_at_k(ranked, rel, 2) == 1.0
    assert recall_at_k(ranked, rel, 2) == 0.5
    assert recall_at_k(ranked, rel, 4) == 1.0
    assert mrr_at_k(ranked, rel, 10) == 0.5
    assert mrr_at_k(["x"], rel, 10) == 0.0


def test_ndcg_at_k_matches_hand_calculation() -> None:
    rel = {"p1": 2, "p2": 1}
    # Ideal at k=2: (2^2-1)/log2(2) + (2^1-1)/log2(3) = 3 + 1/log2(3)
    idcg = 3.0 + 1.0 / math.log2(3)
    # Actual ["x", "p1"]: 0 + 3/log2(3)
    expected = (3.0 / math.log2(3)) / idcg
    assert math.isclose(ndcg_at_k(["x", "p1"], rel, 2), expected, rel_tol=1e-9)
    assert ndcg_at_k(["p1", "p2"], rel, 2) == 1.0


def test_heading_and_excerpt_hit() -> None:
    assert heading_hit_at_k(["A > Overview", "A > Deferred Spawn"], "deferred spawn", 2) == 1.0
    assert heading_hit_at_k(["A > Overview"], "deferred spawn", 1) == 0.0

    long_prefix = "x" * 710 + "BindAction"
    assert excerpt_hit_at_k([long_prefix], ["BindAction"], 1, excerpt_limit=700) == 0.0
    assert excerpt_hit_at_k(["Call BindAction here"], ["BindAction"], 1, excerpt_limit=700) == 1.0
