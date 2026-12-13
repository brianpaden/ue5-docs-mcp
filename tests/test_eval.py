from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

from conftest import FakeEmbedder
from ue5_docs_mcp.quality.evaluate import compare_evals, run_eval
from ue5_docs_mcp.rag.indexer import build_index_for_dir


def test_eval_run_and_compare_offline(
    tmp_path: Path, sample_corpus: Callable[..., Path], fake_embedder: FakeEmbedder
) -> None:
    docs = sample_corpus(tmp_path / "docs" / "5.8", "5.8")
    idx_res = build_index_for_dir(docs)
    assert idx_res.documents == 2

    curated = tmp_path / "curated.json"
    curated.write_text(
        json.dumps(
            {
                "queries": [
                    {
                        "id": "c1",
                        "category": "section-filtered",
                        "query": "Lumen translucent reflections",
                        "section": "Rendering",
                        "relevant": {"lumen-global-illumination": 2},
                        "expected_heading": "Translucent Reflections",
                        "answer_keywords": ["front-layer"],
                    },
                    {
                        "id": "neg1",
                        "category": "negative",
                        "query": "Unity MonoBehaviour Start",
                        "section": "",
                        "relevant": {},
                    },
                ]
            }
        ),
        encoding="utf-8",
    )
    known = tmp_path / "known.jsonl"
    known.write_text(
        json.dumps(
            {
                "id": "k1",
                "category": "identifier",
                "query": "UCharacterMovementComponent",
                "relevant": {"actor-replication": 2},
                "expected_heading": "",
            }
        )
        + "\n",
        encoding="utf-8",
    )

    out_dir = tmp_path / "reports"
    json_path, md_path = run_eval(
        docs,
        "5.8",
        out_dir,
        modes=("hybrid", "keyword"),
        skip_mcp=True,
        curated_path=curated,
        known_items_path=known,
    )
    assert json_path.is_file()
    assert md_path.is_file()

    payload = json.loads(json_path.read_text(encoding="utf-8"))
    assert payload["index"]["build_seconds"] is not None
    assert "curated" in payload["suites"]
    assert "known_items" in payload["suites"]
    assert payload["suites"]["curated"]["hybrid"]["calibration"]["negative_count"] == 1

    cmp_md = compare_evals(json_path, json_path, out_path=out_dir / "cmp.md")
    assert "Eval Comparison" in cmp_md
    assert (out_dir / "cmp.md").is_file()
