from __future__ import annotations

import json
from pathlib import Path

from ue5_docs_mcp.quality.inventory import rendered_inventory, source_inventory
from ue5_docs_mcp.rag.chunker import chunk_markdown, extract_section
from ue5_docs_mcp.scraper.render import (
    RenderContext,
    block_to_markdown,
    inline_from_blocks,
    localize_doc_links,
    render_document,
    table_to_markdown,
)
from ue5_docs_mcp.scraper.scrape import render_from_raw


def test_renders_all_block_types_and_matches_inventory() -> None:
    doc = {
        "title": "All Blocks Demo",
        "description": "Intro description from top level.",
        "blocks": [
            {"type": "header", "level": 2, "content": "Overview"},
            {
                "type": "paragraph",
                "content": "Read <a href='https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite?application_version=5.8#mesh'>Nanite</a>.",
            },
            {"type": "paragraph", "content": "Hidden", "settings": {"is_hidden": True}},
            {
                "type": "callout",
                "callout_type": "warning",
                "blocks": [
                    {"type": "paragraph", "content": "Watch out for <b>latency</b>."},
                    {
                        "type": "include",
                        "blocks": [{"type": "image", "storage_key": "callout-img"}],
                    },
                ],
            },
            {
                "type": "switch",
                "switchable_blocks": {
                    "blueprint": [
                        {"type": "header", "level": 2, "content": "Direct Communication"},
                        {"type": "paragraph", "content": "Use Blueprint interface."},
                    ],
                    "cpp": [
                        {"type": "header", "level": 2, "content": "Direct Communication"},
                        {
                            "type": "code_snippet",
                            "snippet_type": "cpp_programming",
                            "lines_of_code": 20,
                            "code_preview": "UPROPERTY()\nint32 Count = 0;",
                        },
                    ],
                },
            },
            {
                "type": "comparison_slider",
                "image_left_storage_key": "left-key",
                "image_right_storage_key": "right-key",
                "caption_left": "Before Lumen",
                "caption_right": "After Lumen",
            },
            {
                "type": "sequence_slider",
                "caption": "Anti-aliasing steps",
                "images": [{"storage_key": "seq-1"}, {"storage_key": "seq-2"}],
            },
            {
                "type": "attachment",
                "caption": "Sample Project",
                "attachment": {
                    "file_name": "sample.zip",
                    "file_size": 2 * 1024 * 1024,
                    "original_url": "https://cdn.example.com/sample.zip",
                },
            },
            {
                "type": "external_video",
                "caption": "Unreal Fest Talk",
                "original_url": "https://www.youtube.com/watch?v=abc123",
            },
            {
                "type": "glossary",
                "glossary_terms": [
                    {
                        "title": "ADPCM",
                        "blocks": [{"type": "paragraph", "content": "Pulse-code modulation"}],
                    }
                ],
            },
            {
                "type": "markdown",
                "content_html": (
                    '<block-callout callout-type="tip"><p>Use Sequencer.</p></block-callout>'
                    '<block-lightbox src="https://d1iv7db44yhgxn.cloudfront.net/'
                    'documentation/images/lb-uuid-1/pic.png" alt="Sidebar" />'
                    '<block-dir-item page-name="Audio Overview" '
                    'href="https://dev.epicgames.com/documentation/unreal-engine/audio-overview" '
                    'description="Audio docs" />'
                    '<block-video video-id="kaltura-99"></block-video>'
                ),
            },
            {
                "type": "document_list",
                "document_hash_id": "self-hash",
                "items": [
                    {
                        "title": "Child Page",
                        "document_url": "https://dev.epicgames.com/documentation/unreal-engine/child-page?application_version=5.8",
                        "description": "Details here.",
                    }
                ],
            },
            {"type": "future_unknown_widget", "foo": "bar"},
        ],
    }

    ctx = RenderContext(
        hash_to_slug={"self-hash": "all-blocks-demo"},
        slug_set={"nanite", "audio-overview", "child-page", "all-blocks-demo"},
        current_slug="all-blocks-demo",
        source_url="https://dev.epicgames.com/documentation/en-us/unreal-engine/all-blocks-demo",
    )
    md = render_document(
        doc, page_path="en-us/unreal-engine/all-blocks-demo", app_version="5.8", ctx=ctx
    )

    assert "Intro description from top level." in md
    assert "Hidden" not in md
    assert "[Nanite](nanite.md#mesh)" in md
    assert "> [!WARNING]\n> Watch out for **latency**." in md
    assert "callout-img" in md
    assert "### Blueprint\n\n#### Direct Communication" in md
    assert "### C++\n\n#### Direct Communication" in md
    assert "```cpp\nUPROPERTY()\nint32 Count = 0;\n```" in md
    assert "<!-- truncated: 2 of 20 lines -->" in md
    assert "![Before Lumen]" in md and "![After Lumen]" in md
    assert "1. ![Step 1]" in md and "2. ![Step 2]" in md
    assert "[Download: sample.zip (2.0 MB)](https://cdn.example.com/sample.zip)" in md
    assert "[Video: Unreal Fest Talk](https://www.youtube.com/watch?v=abc123)" in md
    assert "- **ADPCM**: Pulse-code modulation" in md
    assert "> [!TIP]" in md and "> Use Sequencer." in md
    assert "![Sidebar]" in md
    assert "[Audio Overview](audio-overview.md) — Audio docs" in md
    assert "[Video: kaltura-99]" in md
    assert "- [Child Page](child-page.md) — Details here." in md
    assert '"type": "future_unknown_widget"' in md
    assert ctx.unknown_types["future_unknown_widget"] == 1

    # Heading shifting keeps chunker hierarchy and get_doc(section="Blueprint") intact
    bp_sec = extract_section(md, "Blueprint")
    assert bp_sec is not None
    assert "Direct Communication" in bp_sec
    assert "UPROPERTY" not in bp_sec
    chunks = chunk_markdown(md)
    assert any("Blueprint > Direct Communication" in c.heading_path for c in chunks)
    assert any("C++ > Direct Communication" in c.heading_path for c in chunks)

    # Inventory verification
    src_inv = source_inventory(doc)
    rnd_inv = rendered_inventory(md)
    assert src_inv.image_keys <= rnd_inv.image_keys
    assert src_inv.video_ids <= rnd_inv.video_ids
    assert rnd_inv.callouts == 2
    assert rnd_inv.raw_html_tags == 0


def test_inline_and_table_pipe_escaping() -> None:
    rows = [
        [
            [{"type": "enhanced_table_header", "content": "Category"}],
            [{"type": "enhanced_table_header", "content": "Code"}],
        ],
        [
            [{"type": "paragraph", "content": "Lyra|Game Phase"}],
            [
                {"type": "paragraph", "content": "Hidden", "settings": {"is_hidden": True}},
                {
                    "type": "callout",
                    "callout_type": "info",
                    "blocks": [{"type": "paragraph", "content": "Inline note"}],
                },
            ],
        ],
    ]
    md = table_to_markdown(rows, {})
    assert "Lyra\\|Game Phase" in md
    assert "Hidden" not in md
    assert "Inline note" in md
    inv = rendered_inventory(md)
    assert inv.tables == 1
    assert inv.broken_table_rows == 0


def test_document_list_self_expansion_and_render_from_raw(tmp_path: Path) -> None:
    docs_dir = tmp_path / "docs" / "5.8"
    raw_dir = docs_dir / "raw"
    raw_dir.mkdir(parents=True)
    (docs_dir / "toc-tree.json").write_text(
        json.dumps(
            {
                "application_version": "5.8",
                "start_path": "en-us/unreal-engine/hub",
                "entries": [
                    {
                        "title": "Hub",
                        "slug": "hub",
                        "document_hash_id": "h-hub",
                        "sub_entries": [{"title": "Child One", "slug": "child-one"}],
                    }
                ],
            }
        ),
        encoding="utf-8",
    )
    (raw_dir / "hub.json").write_text(
        json.dumps(
            {
                "title": "Hub",
                "blocks": [{"type": "document_list", "document_hash_id": "h-hub"}],
            }
        ),
        encoding="utf-8",
    )
    (raw_dir / "child-one.json").write_text(
        json.dumps({"title": "Child One", "blocks": [{"type": "paragraph", "content": "Hi"}]}),
        encoding="utf-8",
    )

    count = render_from_raw(docs_dir)
    assert count == 2
    hub_md = (docs_dir / "en-us" / "unreal-engine" / "hub.md").read_text(encoding="utf-8")
    assert "- [Child One](child-one.md)" in hub_md
    assert (docs_dir / "INDEX.md").is_file()


def test_block_to_markdown_legacy_dict_compat_and_inline_list() -> None:
    out = block_to_markdown(
        {"type": "document_list", "document_hash_id": "h1", "title": "Target"},
        {"h1": "en-us/unreal-engine/target.md"},
    )
    assert out == "- [Target](target.md)"
    inline = inline_from_blocks([{"type": "paragraph", "content": "Hello"}], {})
    assert inline == "Hello"
    assert (
        localize_doc_links(
            "[X](https://dev.epicgames.com/documentation/en-us/unreal-engine/unknown)", {"known"}
        )
        == "[X](https://dev.epicgames.com/documentation/en-us/unreal-engine/unknown)"
    )
