from __future__ import annotations

from ue5_docs_mcp.rag.chunker import (
    chunk_markdown,
    extract_headings,
    extract_section,
    parse_doc_metadata,
)

SAMPLE_MD = """# Title

> Source: https://example.com/doc
> Application Version: 5.8

Intro paragraph.

## Section A

```cpp
// ## Fake Heading Inside Fence
void Foo() {}
```

## Section B

Details for B.
"""


def test_parse_doc_metadata_prefers_h1_over_fallback() -> None:
    meta = parse_doc_metadata(SAMPLE_MD, fallback_title="fallback-slug")
    assert meta.title == "Title"
    assert meta.app_version == "5.8"
    assert meta.source_url == "https://example.com/doc"


def test_parse_doc_metadata_uses_fallback_without_h1() -> None:
    assert parse_doc_metadata("no heading here", fallback_title="slug").title == "slug"


def test_extract_headings_skips_code_fences() -> None:
    assert extract_headings(SAMPLE_MD) == [(1, "Title"), (2, "Section A"), (2, "Section B")]


def test_chunks_carry_heading_paths() -> None:
    paths = [c.heading_path for c in chunk_markdown(SAMPLE_MD, max_chars=1600)]
    assert "Title > Section A" in paths
    assert "Title > Section B" in paths
    assert all("Fake Heading" not in p for p in paths)


def test_metadata_lines_are_not_chunked() -> None:
    assert all("Source:" not in c.text for c in chunk_markdown(SAMPLE_MD))


def test_large_sections_split_without_breaking_fences() -> None:
    paragraphs = "\n\n".join(f"Paragraph {i} " + ("word " * 60) for i in range(12))
    md = f"# Big\n\n## Body\n\n{paragraphs}\n\n```cpp\nint x = 1;\n```\n"
    chunks = chunk_markdown(md, max_chars=600, overlap_chars=100)
    assert len(chunks) > 1
    assert all(len(c.text) <= 600 for c in chunks)
    fenced = [c for c in chunks if "```cpp" in c.text]
    assert fenced and fenced[0].text.count("```") == 2


def test_extract_section_case_insensitive() -> None:
    sec = extract_section(SAMPLE_MD, "section b")
    assert sec is not None
    assert "Details for B." in sec
    assert "Section A" not in sec
    assert extract_section(SAMPLE_MD, "missing") is None
