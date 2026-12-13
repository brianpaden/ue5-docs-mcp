---
name: ue5-docs
description: >-
  Search and retrieve official versioned Unreal Engine documentation (5.7, 5.8, 5.9+)
  via the `ue5-docs` MCP server. Use whenever answering Unreal Engine C++, Blueprint,
  rendering, networking, Niagara, PCG, or editor workflow questions, or comparing
  features across UE versions.
---

# Unreal Engine Documentation Lookup (`ue5-docs`)

Use the `ue5-docs` MCP server instead of guessing Unreal Engine APIs, console variables,
or version-specific behavior from memory.

## Available Tools

1. `list_versions()` — Check which UE versions are available locally (defaults to newest).
2. `search_docs(query, max_results=8, section="", mode="hybrid", version="")` — Hybrid RAG
   (SQLite FTS5 BM25 + semantic embeddings) returning ranked chunks with `slug`, ToC
   `Section`, and `Heading`.
3. `get_doc(slug, section="", offset=0, max_chars=8000, version="")` — Read a full page,
   jump straight to a heading (`section="Heading Name"`), or paginate with `offset`.
4. `list_sections(parent="", depth=2, version="")` — Browse the official ToC hierarchy.
5. `compare_doc_versions(slug, version_a, version_b, max_lines=120)` — Unified diff of a
   documentation page across two UE versions (e.g. `"5.7"` vs `"5.8"`).

## Retrieval Strategy

- **Exact C++ symbols, macros, CVars (`UCharacterMovementComponent`, `SpawnActorDeferred`, `r.Lumen.*`):**
  Call `search_docs(query="SpawnActorDeferred", mode="keyword")` first for exact token
  matches, or `mode="hybrid"` when you also want surrounding context.
- **How-to, architectural, or paraphrased questions:**
  Use `search_docs(query="...", mode="hybrid")` (or `mode="semantic"` if wording differs
  from UE terminology).
- **Narrowing noisy topics:**
  Pass `section="..."` (e.g. `section="Niagara"`, `section="Networking"`, `section="Rendering"`).
- **Follow up on truncated snippets:**
  `search_docs` truncates chunk excerpts at 700 characters. Always call
  `get_doc(slug, section="<leaf heading>")` when you need full code samples, property
  tables, or step-by-step instructions.
- **Version awareness:**
  Confirm which UE version the user's project targets and pass `version="5.8"` (or `"5.7"`,
  `"5.9"`) explicitly if it differs from the default. Use `compare_doc_versions` when
  migrating or checking what changed between releases.
- **Always cite sources:**
  Include the `> Source: https://dev.epicgames.com/...` URL from `get_doc` when helpful.

## Dual-MCP Workflow (UE 5.8+ Unreal Editor)

When the `unreal-editor` MCP server (`http://127.0.0.1:8000/mcp`) is also connected:
1. Look up APIs, node names, or property semantics with `ue5-docs` (`search_docs` + `get_doc`).
2. Apply or inspect changes in the live Unreal Editor using `unreal-editor`.
