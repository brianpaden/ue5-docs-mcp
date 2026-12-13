from __future__ import annotations

from ue5_docs_mcp.quality.inventory import rendered_inventory, source_inventory


def test_source_inventory_walks_nested_and_top_level_fields() -> None:
    doc = {
        "title": "Sample Doc",
        "description": "Summary outside blocks",
        "blocks": [
            {"type": "paragraph", "content": "<p>Hello <a href='https://x.test/a'>link</a></p>"},
            {"type": "paragraph", "content": "Hidden secret", "settings": {"is_hidden": True}},
            {
                "type": "callout",
                "callout_type": "info",
                "blocks": [
                    {
                        "type": "include",
                        "blocks": [
                            {"type": "image", "storage_key": "img-nested-1"},
                        ],
                    }
                ],
            },
            {
                "type": "switch",
                "switchable_blocks": {
                    "blueprint": [{"type": "header", "level": 2, "content": "BP Heading"}],
                    "cpp": [
                        {
                            "type": "code_snippet",
                            "snippet_type": "cpp_programming",
                            "lines_of_code": 20,
                            "code_preview": "int a = 1;\nint b = 2;",
                        }
                    ],
                },
            },
            {
                "type": "comparison_slider",
                "image_left_storage_key": "cmp-left",
                "image_right_storage_key": "cmp-right",
                "caption_left": "Before",
                "caption_right": "After",
            },
            {
                "type": "sequence_slider",
                "caption": "Steps",
                "images": [{"storage_key": "seq-1"}, {"storage_key": "seq-2"}],
            },
            {"type": "video", "video": {"identifier": "vid-123"}},
            {"type": "external_video", "original_url": "https://youtu.be/abc"},
            {"type": "attachment", "caption": "Download zip"},
            {
                "type": "glossary",
                "glossary_terms": [
                    {
                        "title": "ADPCM",
                        "blocks": [{"type": "paragraph", "content": "Audio codec"}],
                    }
                ],
            },
            {"type": "brand_new_block", "extra_text": "Unrecognized field text"},
        ],
    }

    inv = source_inventory(doc)
    assert "summary" in inv.text_words
    assert "hidden" not in inv.text_words
    assert "hidden" not in inv.agnostic_words
    assert "description" in inv.top_level_fields
    assert inv.image_keys == {"img-nested-1", "cmp-left", "cmp-right", "seq-1", "seq-2"}
    assert inv.video_ids == {"vid-123", "https://youtu.be/abc"}
    assert inv.callouts == 1
    assert inv.tabs == 2
    assert inv.attachments == 1
    assert inv.glossary_terms == 1
    assert len(inv.code_blocks) == 1
    assert inv.code_blocks[0].truncated is True
    assert inv.unknown_types["brand_new_block"] == 1
    # Schema-agnostic harvester catches text in unknown fields/blocks
    assert "unrecognized" in inv.agnostic_words


def test_source_inventory_catches_unknown_field_in_known_block() -> None:
    doc = {
        "title": "Known Block Extra Field",
        "blocks": [
            {
                "type": "video",
                "video": {"identifier": "v1"},
                "transcript_notes": "Secret transcript words",
            }
        ],
    }
    inv = source_inventory(doc)
    assert "transcript" not in inv.text_words
    assert "transcript" in inv.agnostic_words


def test_rendered_inventory_extracts_blocks_and_noise() -> None:
    md = """# Title

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/title

> Application Version: 5.8

## Heading One

Some prose with **raw** <strong>html</strong> and [Local](other-page.md).

> [!NOTE]
> Heads up!

```cpp
int x = 1;
int y = 2;
```
<!-- truncated: 2 of 10 lines -->

```json
{"type": "callout", "blocks": []}
```

| ColA | ColB |
| --- | --- |
| a | b |
| broken_only_one_col |

![Alt](https://dev.epicgames.com/community/api/documentation/image/key-123)
[Video: v99](https://dev.epicgames.com/community/api/cms/videos/v99/embed.html)
"""
    inv = rendered_inventory(md)
    assert inv.headings == ["Heading One"]
    assert inv.callouts == 1
    assert inv.json_fallback_blocks == 1
    assert inv.unknown_types["callout"] == 1
    assert inv.raw_html_tags == 2
    assert inv.tables == 1
    assert inv.broken_table_rows == 1
    assert inv.image_keys == {"key-123"}
    assert inv.video_ids == {"v99"}
    assert "other-page.md" in inv.links
    assert len(inv.code_blocks) == 1
    assert inv.code_blocks[0].snippet_type == "cpp"
    assert inv.code_blocks[0].truncated is True
