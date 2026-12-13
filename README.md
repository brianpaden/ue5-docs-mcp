# UE5 Docs — Hybrid RAG MCP Server & Offline Docs for Unreal Engine

[![CI](https://github.com/CharlieCardenasToledo/ue5-docs-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/CharlieCardenasToledo/ue5-docs-mcp/actions/workflows/ci.yml)
[![Deploy MkDocs](https://github.com/CharlieCardenasToledo/ue5-docs-mcp/actions/workflows/deploy.yml/badge.svg)](https://github.com/CharlieCardenasToledo/ue5-docs-mcp/actions/workflows/deploy.yml)
[![Docs Version](https://img.shields.io/badge/Unreal%20Engine-5.8%20%7C%205.7-blue)](https://dev.epicgames.com/documentation/en-us/unreal-engine)
[![License](https://img.shields.io/badge/license-MIT-orange)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-yellow)](https://python.org)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)

> **Versioned Unreal Engine documentation in clean Markdown, served to LLMs and coding agents through a hybrid (keyword + semantic) RAG MCP server that runs 100% offline.**

---

## Why this project?

Official Unreal Engine documentation lives behind a JavaScript-heavy web interface. This project scrapes the whole corpus per engine version, renders all 18 Epic CMS block types (callouts, Blueprint/C++ switches, code snippets, transclusions, sliders, tables) into clean Markdown, and serves it over the [Model Context Protocol](https://modelcontextprotocol.io).

| Format | Use case |
| ------ | -------- |
| `docs/<version>/` Markdown (~3,600 pages per version) | RAG pipelines, AI code assistants, offline reading |
| **MCP server** (`ue5-docs serve`) | Hybrid BM25 + vector search, resources, and prompts for Antigravity, Gemini CLI, Claude Code, Copilot, Cursor, Windsurf, Codex |
| `rag-index.db` (per version, built locally) | Single-file SQLite FTS5 + `sqlite-vec` index (`BAAI/bge-small-en-v1.5` ONNX, ~169 MB for 5.8) |
| `GUIDE_INDEX.md` / `GUIDE_BOOK.md` / MkDocs site | Hierarchical index, single-file book, browsable site |

---

## Quick Start

Requires [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/CharlieCardenasToledo/ue5-docs-mcp.git
cd ue5-docs-mcp
uv sync

# Build the hybrid RAG index for UE 5.8 (first run downloads the ~130 MB embedding model once)
uv run ue5-docs index --version 5.8

# Check what's available
uv run ue5-docs versions
```

### Register the MCP server (works from any project)

Standard `stdio` server block for most MCP clients (replace `/path/to/ue5-docs-mcp`):

```json
{
  "mcpServers": {
    "ue5-docs": {
      "command": "uv",
      "args": ["run", "--directory", "/path/to/ue5-docs-mcp", "ue5-docs", "serve"]
    }
  }
}
```

| Agent / Client | Config location (see [`LLM_INTEGRATION.md`](LLM_INTEGRATION.md) for full snippets) |
| -------------- | ------------------------------------------------------------------------------------- |
| **Antigravity** | `~/.gemini/config/mcp_config.json` (global) or install [`plugins/ue5-docs/`](plugins/ue5-docs/) |
| **Gemini CLI** | `~/.gemini/settings.json` (global) or `.gemini/settings.json` (per repo) |
| **Claude Code** | `claude mcp add --scope user ue5-docs -- uv run --directory /path/to/ue5-docs-mcp ue5-docs serve` or `.mcp.json` |
| **GitHub Copilot (VS Code)** | `.vscode/mcp.json` (uses `"servers"` schema instead of `"mcpServers"`) |
| **Cursor** | `~/.cursor/mcp.json` (global) or `.cursor/mcp.json` (per repo) |
| **Windsurf** | `~/.codeium/windsurf/mcp_config.json` |
| **OpenAI Codex CLI** | `~/.codex/config.toml` (`[mcp_servers.ue5-docs]`) |

Prefer a single shared server (keeps the ONNX model warm in RAM across clients)?

```bash
uv run ue5-docs serve --transport streamable-http --port 8080
# Configure clients with: { "url": "http://127.0.0.1:8080/mcp" }
```

---

## MCP Capabilities

All 5 tools carry read-only `ToolAnnotations` (`read_only_hint=True`, `idempotent_hint=True`) so clients can auto-approve documentation lookups.

### Tools

| Tool | Description |
| ---- | ----------- |
| `search_docs(query, max_results, section, mode, version)` | Hybrid RRF search over FTS5 BM25 + `sqlite-vec` cosine vectors (`mode="hybrid" \| "semantic" \| "keyword"`), with optional ToC `section` filter |
| `get_doc(slug, section, offset, max_chars, version)` | Full page, jump straight to a heading (`section="..."`), or paginate long pages |
| `list_sections(parent, depth, version)` | Browse the official `toc-tree.json` hierarchy |
| `list_versions()` | Show local UE versions, page counts, and RAG index status |
| `compare_doc_versions(slug, version_a, version_b, max_lines)` | Unified diff of a documentation page between two local UE releases (e.g. `5.7` vs `5.8`) |

### Resources & Prompts

- **Resources:** `ue5://versions` · `ue5://toc/{version}` · `ue5://docs/{version}/{slug}`
- **Prompts:** `explain_ue_topic(topic, version)` · `compare_ue_versions(topic_or_slug, version_a, version_b)` · `ue_cpp_api_lookup(symbol, version)`

Every version-aware tool defaults to the newest local release under `docs/<version>/` (or `--default-version` passed to `ue5-docs serve`).

---

## Agent Instructions & Portable Skills

This repository ships cross-agent instructions and skills out of the box:

- [`AGENTS.md`](AGENTS.md) — single source of truth for AI coding agents working on this repo (with pointers in [`CLAUDE.md`](CLAUDE.md), [`GEMINI.md`](GEMINI.md), and [`.github/copilot-instructions.md`](.github/copilot-instructions.md))
- [`.agents/skills/ue5-docs/SKILL.md`](.agents/skills/ue5-docs/SKILL.md) — portable skill teaching any compatible agent how to query `ue5-docs` effectively and combine it with UE 5.8+'s Unreal Editor MCP
- [`plugins/ue5-docs/`](plugins/ue5-docs/) — ready-to-install Antigravity plugin bundle (`plugin.json` + `mcp_config.json` + `SKILL.md`)

---

## CLI Reference

```text
ue5-docs [-V] [--docs-root PATH] <command> ...

  serve     Run the MCP server         [--default-version] [--docs-dir] [--transport stdio|streamable-http|sse] [--host] [--port]
  index     Build/update RAG index     [--version X | --all | --docs-dir] [--model] [--force] [--max-files] ...
  scrape    Scrape dev.epicgames.com   [--application-version X] [--save-raw] [--raw-only] [--workers] [--delay] ...
  render    Re-render from raw JSON    [--version X | --docs-dir] [--slug SLUG ...]
  guide     Build guide outputs        [--mode index|book|mkdocs] [--version X | --docs-dir] [--out] [--site-name]
  audit     Audit scrape fidelity      [--version X | --docs-dir] [--live-sample N] [--out-dir]
  eval      RAG & MCP eval harness     {generate | run | compare}
  versions  List versions + index status
```

`ue5-docs-mcp` is an alias for `ue5-docs serve`, so `uvx ue5-docs-mcp` / `uv tool run ue5-docs-mcp` work as one-liners.

### Optional Extras

| Extra | Packages | Used by |
| ----- | -------- | ------- |
| *(core)* | `mcp`, `fastembed`, `sqlite-vec`, `platformdirs` | `serve`, `index`, `guide`, `eval`, `versions`, offline `audit` |
| `scrape` | `cloudscraper`, `markdownify` | `scrape`, `render` |
| `browser` | `playwright` | `audit --live-sample N` |

### Where docs are found

The docs root (the folder containing `<version>/` sub-folders) is resolved in this order:

1. `--docs-root PATH`
2. `UE5_DOCS_ROOT` environment variable
3. The nearest `docs/` folder with a `<version>/` corpus, walking up from the current directory
4. This repository's `docs/` (when running from a source checkout)
5. The per-user data dir (`%LOCALAPPDATA%\ue5-docs\docs` on Windows, `~/.local/share/ue5-docs/docs` on Linux)

---

## Example: Adding a New Unreal Engine Version (e.g. 5.9)

See [`CONTRIBUTING.md`](CONTRIBUTING.md#adding-a-new-ue-version-example-59) for the complete walkthrough including CI/Pages deployment. Quick runbook:

```bash
uv sync --extra scrape

# 1. Scrape UE 5.9 into docs/5.9/ while caching raw document.json payloads
uv run ue5-docs scrape --application-version 5.9 --save-raw --workers 2 --delay 0.75

# 2. Retry any transient/429 failures if FAILURES.md was generated
uv run ue5-docs scrape --application-version 5.9 --save-raw --retry-failures-from docs/5.9/FAILURES.md

# 3. Audit scrape fidelity against the raw JSON cache
uv run ue5-docs audit --version 5.9

# 4. Build the hybrid RAG index (SQLite FTS5 + sqlite-vec)
uv run ue5-docs index --version 5.9

# 5. Generate known-item queries and benchmark retrieval + MCP latency
uv run ue5-docs eval generate --version 5.9
uv run ue5-docs eval run --version 5.9

# 6. Verify 5.9 is discovered and set as the new default
uv run ue5-docs versions
```

> [!NOTE]
> `docs/5.7` currently contains some 5.8 pages from an earlier mixed scrape. For a clean 5.7 corpus, run:
> `uv run ue5-docs scrape --application-version 5.7 --save-raw --force --workers 2 --delay 0.75` and `uv run ue5-docs index --version 5.7 --force`.

---

## Guide Outputs

```bash
uv run ue5-docs guide --mode index --version 5.8                 # docs/5.8/GUIDE_INDEX.md
uv run ue5-docs guide --mode book  --version 5.8                 # docs/5.8/GUIDE_BOOK.md (~30 MB)
uv run ue5-docs guide --mode mkdocs --version 5.8 --out mkdocs.yml
uv run --group site mkdocs serve                                 # http://127.0.0.1:8000
```

---

## Repository Structure

```text
ue5-docs-mcp/
├── docs/
│   ├── 5.7/                       ← scraped corpus (committed)
│   └── 5.8/
│       ├── en-us/unreal-engine/   ← 3,603 Markdown pages
│       ├── toc-tree.json          ← official ToC hierarchy
│       ├── INDEX.md / FAILURES.md
│       ├── raw/                   ← cached document.json payloads (gitignored)
│       └── rag-index.db           ← local hybrid RAG index (gitignored)
├── evals/5.8/                     ← known_items.jsonl + curated.json benchmarks
├── src/ue5_docs_mcp/
│   ├── cli.py                     ← `ue5-docs` / `ue5-docs-mcp` entry points
│   ├── paths.py / versions.py     ← docs-root resolution & version discovery
│   ├── server/                    ← MCP server (tools, resources, prompts, state)
│   ├── rag/                       ← chunker, embeddings, SQLite store, indexer
│   ├── scraper/                   ← Epic API client + 18-block Markdown renderer
│   ├── guide/                     ← index / book / mkdocs builder
│   └── quality/                   ← fidelity audit, Playwright check, RAG eval
├── tests/                         ← offline pytest suite
├── .agents/skills/ue5-docs/       ← portable Agent Skill
├── plugins/ue5-docs/              ← Antigravity plugin bundle
├── .github/                       ← workflows (ci.yml, deploy.yml), copilot-instructions.md
├── AGENTS.md / CLAUDE.md / GEMINI.md
├── LLM_INTEGRATION.md / CONTRIBUTING.md / CHANGELOG.md / llms.txt
├── pyproject.toml / uv.lock
└── .mcp.json.template
```

Scraped Markdown is committed so the repo works immediately after cloning. Derived/cache artifacts (`*.db`, `docs/*/raw/`, `reports/`, `GUIDE_*.md`, `mkdocs.yml`) are gitignored.

---

## Versioning

Each Unreal Engine release lives side by side under `docs/<version>/`, and the MCP server serves all of them at once.

| UE Version | Pages | Status |
| ---------- | ----- | ------ |
| 5.8 | 3,603 | Current (default; 39,718 RAG chunks) |
| 5.7 | 3,693 | Available (see note above about the mixed scrape) |

---

## Development

```bash
uv sync --all-extras          # core + scrape + browser + dev tools
uv run ruff check
uv run ruff format --check
uv run mypy
uv run pytest
```

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for contributor guidelines and [`LLM_INTEGRATION.md`](LLM_INTEGRATION.md) for agent setup recipes.

---

## Legal Notice

The documentation content in `docs/` is the intellectual property of **Epic Games, Inc.** and is subject to Epic Games' terms of use and copyright. This repository provides open-source tooling (scraper, indexer, MCP server, guide builder, quality harnesses) for offline access and personal/educational use only. It does not distribute commercial content or claim authorship of the original documentation.

---

## License

The **tooling** in this repository (everything except the content in `docs/`) is licensed under the [MIT License](LICENSE).

The **documentation content** in `docs/` remains the property of Epic Games, Inc.
