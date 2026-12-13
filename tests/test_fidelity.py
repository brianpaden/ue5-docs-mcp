from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

from ue5_docs_mcp.quality.fidelity import compare_page, run_audit
from ue5_docs_mcp.quality.inventory import rendered_inventory, source_inventory


def test_compare_page_classifies_near_empty_and_links() -> None:
    src = source_inventory(
        {
            "title": "Hub Page",
            "blocks": [
                {"type": "paragraph", "content": "Word " * 50},
                {"type": "image", "storage_key": "img-1"},
            ],
        }
    )
    rnd = rendered_inventory(
        "# Hub Page\n\n> Source: https://x\n\n> Application Version: 5.8\n\n"
        "[Doc](existing-doc.md) [Missing](nope.md) "
        "[Abs](https://dev.epicgames.com/documentation/en-us/unreal-engine/existing-doc) "
        "[Ext](https://example.org)\n"
    )
    fid = compare_page("hub-page", src, rnd, {"existing-doc"}, body_chars=120)
    assert fid.near_empty_class == "lost-in-render"
    assert fid.image_recall == 0.0
    assert fid.local_links_ok == 1
    assert fid.local_links_broken == 1
    assert fid.abs_localizable_links == 1
    assert fid.external_links == 1

    empty_src = source_inventory({"title": "Empty", "blocks": []})
    fid_empty = compare_page("empty", empty_src, rnd, {"existing-doc"}, body_chars=10)
    assert fid_empty.near_empty_class == "empty-upstream"


def test_run_audit_rendered_only_writes_reports(
    tmp_path: Path, sample_corpus: Callable[..., Path]
) -> None:
    docs = sample_corpus(tmp_path / "docs" / "5.8", "5.8")
    out = tmp_path / "reports"
    json_path, md_path = run_audit(docs, out, version="5.8")
    assert json_path.is_file()
    assert md_path.is_file()
    assert "Scrape Fidelity Audit" in md_path.read_text(encoding="utf-8")
