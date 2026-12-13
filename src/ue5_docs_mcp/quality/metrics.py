"""Pure information-retrieval and MCP-layer evaluation metrics."""

from __future__ import annotations

import math
from collections.abc import Mapping, Sequence


def dedupe_slugs(ranked_slugs: Sequence[str]) -> list[str]:
    """Preserve first-seen order while removing duplicate slugs across chunks."""
    seen: set[str] = set()
    out: list[str] = []
    for slug in ranked_slugs:
        if slug and slug not in seen:
            seen.add(slug)
            out.append(slug)
    return out


def hit_at_k(ranked: Sequence[str], relevant: Mapping[str, int], k: int) -> float:
    """Return 1.0 if any relevant item (grade > 0) appears in ``ranked[:k]``, else 0.0."""
    if k <= 0:
        return 0.0
    pos = {slug for slug, grade in relevant.items() if grade > 0}
    return 1.0 if any(slug in pos for slug in ranked[:k]) else 0.0


def recall_at_k(ranked: Sequence[str], relevant: Mapping[str, int], k: int) -> float:
    """Return fraction of all relevant items (grade > 0) retrieved in ``ranked[:k]``."""
    pos = {slug for slug, grade in relevant.items() if grade > 0}
    if not pos or k <= 0:
        return 0.0
    found = sum(1 for slug in ranked[:k] if slug in pos)
    return found / len(pos)


def mrr_at_k(ranked: Sequence[str], relevant: Mapping[str, int], k: int) -> float:
    """Return reciprocal rank (1/rank) of the first relevant item in ``ranked[:k]``."""
    if k <= 0:
        return 0.0
    pos = {slug for slug, grade in relevant.items() if grade > 0}
    for idx, slug in enumerate(ranked[:k], start=1):
        if slug in pos:
            return 1.0 / idx
    return 0.0


def ndcg_at_k(ranked: Sequence[str], relevant: Mapping[str, int], k: int) -> float:
    """Return normalized Discounted Cumulative Gain at ``k`` using ``2**rel - 1`` gain."""
    if k <= 0:
        return 0.0
    ideal_grades = sorted((g for g in relevant.values() if g > 0), reverse=True)[:k]
    if not ideal_grades:
        return 0.0
    idcg = float(sum(((2**g) - 1) / math.log2(i + 2) for i, g in enumerate(ideal_grades)))
    if idcg <= 0.0:
        return 0.0
    dcg = 0.0
    for i, slug in enumerate(ranked[:k]):
        rel = relevant.get(slug, 0)
        if rel > 0:
            dcg += float(((2**rel) - 1) / math.log2(i + 2))
    return float(dcg / idcg)


def heading_hit_at_k(heading_paths: Sequence[str], expected_heading: str, k: int) -> float:
    """Return 1.0 if ``expected_heading`` matches any chunk heading path in top ``k``."""
    target = expected_heading.strip().lower()
    if not target or k <= 0:
        return 0.0
    for path in heading_paths[:k]:
        if target in path.lower():
            return 1.0
    return 0.0


def excerpt_hit_at_k(
    texts: Sequence[str],
    answer_keywords: Sequence[str],
    k: int,
    excerpt_limit: int = 700,
) -> float:
    """Return 1.0 if any keyword appears within the ``excerpt_limit`` prefix of top ``k`` chunks."""
    kws = [kw.strip().lower() for kw in answer_keywords if kw.strip()]
    if not kws or k <= 0:
        return 0.0
    for text in texts[:k]:
        excerpt = text.strip()[:excerpt_limit].lower()
        if any(kw in excerpt for kw in kws):
            return 1.0
    return 0.0
