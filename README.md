# UE5 Docs — Hybrid RAG MCP Server & Offline Docs for Unreal Engine

[![CI](https://github.com/CharlieCardenasToledo/ue5-docs-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/CharlieCardenasToledo/ue5-docs-mcp/actions/workflows/ci.yml)
[![Deploy MkDocs](https://github.com/CharlieCardenasToledo/ue5-docs-mcp/actions/workflows/deploy.yml/badge.svg)](https://github.com/CharlieCardenasToledo/ue5-docs-mcp/actions/workflows/deploy.yml)
[![Docs Version](https://img.shields.io/badge/Unreal%20Engine-5.8%20%7C%205.7-blue)](https://dev.epicgames.com/documentation/en-us/unreal-engine)
[![License](https://img.shields.io/badge/license-MIT-orange)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-yellow)](https://python.org)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)

> **Versioned Unreal Engine documentation in clean Markdown, served to LLMs through an MCP server with hybrid (keyword + semantic) RAG search that runs entirely offline.**

---

## Why this project?

Official Unreal Engine documentation lives behind a JavaScript-heavy web interface. This project scrapes the whole corpus per engine version, converts it to clean Markdown, and serves it to AI assistants via the [Model Context Protocol](https://modelcontextprotocol.io).

| Format | Use case |
| ------ | -------- |
| `docs/<version>/` Markdown (~3,600 pages per version) | RAG pipelines, AI code assistants, offline reading |
| **MCP server** (`ue5-docs serve`) | Hybrid BM25 + vector search for Claude, Antigravity, Cursor, any MCP client |
| `rag-index.db` (per version, built locally) | Single-file SQLite FTS5 + `sqlite-vec` index, local ONNX embeddings |
| `GUIDE_INDEX.md` / `GUIDE_BOOK.md` / MkDocs site | Hierarchical index, single-file book, browsable site |

---

## Quick Start

Requires [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/CharlieCardenasToledo/ue5-docs-mcp.git
cd ue5-docs-mcp
uv sync

# Build the hybrid RAG index for UE 5.8 (first run downloads a ~130 MB embedding model once)
uv run ue5-docs index --version 5.8

# Check what's available
uv run ue5-docs versions
```

### Register the MCP server

Point any MCP client at the checkout. This works from **any** project or repo on your machine:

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

| Client | Where the config goes |
| ------ | --------------------- |
| Antigravity | `~/.gemini/config/mcp_config.json` (global) |
| Claude Code | `.mcp.json` in a repo, or `claude mcp add --scope user ue5-docs -- uv run --directory /path/to/ue5-docs-mcp ue5-docs serve` |
| Cursor | `.cursor/mcp.json` (per repo) or `~/.cursor/mcp.json` (global) |

Prefer a single shared server (keeps the embedding model warm across clients)?

```bash
uv run ue5-docs serve --transport streamable-http --port 8080
# then configure clients with: { "url": "http://127.0.0.1:8080/mcp" }
```

---

## MCP Tools

| Tool | Description |
| ---- | ----------- |
| `search_docs(query, max_results, section, mode, version)` | Hybrid RRF search over FTS5 BM25 + `sqlite-vec` cosine vectors (`mode="hybrid" \| "semantic" \| "keyword"`), with optional ToC section filter |
| `get_doc(slug, section, offset, max_chars, version)` | Full page, jump straight to a heading, or paginate long pages |
| `list_sections(parent, depth, version)` | Browse the official ToC hierarchy (`toc-tree.json`) |
| `list_versions()` | Show local UE versions, page counts, and RAG index status |

Every tool takes an optional `version` (e.g. `"5.7"`). The default is the newest version on disk, or the one set with `ue5-docs serve --default-version`.

---

## CLI Reference

```text
ue5-docs [-V] [--docs-root PATH] <command> ...

  serve     Run the MCP server        [--default-version] [--docs-dir] [--transport stdio|streamable-http|sse] [--host] [--port]
  index     Build/update RAG index    [--version X | --all | --docs-dir] [--model] [--force] [--max-files] ...
  scrape    Scrape dev.epicgames.com  [--application-version X] [--workers] [--delay] [--retries] [--force] ...
  guide     Build guide outputs       [--mode index|book|mkdocs] [--version X | --docs-dir] [--out] [--site-name]
  versions  List versions + index status
```

`ue5-docs-mcp` is an alias for `ue5-docs serve`, so `uvx ue5-docs-mcp` / `uv tool run ue5-docs-mcp` also work.

### Where docs are found

The docs root (the folder containing `<version>/` sub-folders) is resolved in this order:

1. `--docs-root PATH`
2. `UE5_DOCS_ROOT` environment variable
3. The nearest `docs/` folder with a `<version>/` corpus, walking up from the current directory
4. This repository's `docs/` (when running from a source checkout)
5. The per-user data dir (`%LOCALAPPDATA%\ue5-docs\docs` on Windows, `~/.local/share/ue5-docs/docs` on Linux)

---

## Scraping a New Version

Scraper dependencies are an optional extra:

```bash
uv sync --extra scrape

# Scrape UE 5.9 into docs/5.9 (resumable; rate-limit aware with Retry-After + shared 429 cooldown)
uv run ue5-docs scrape --application-version 5.9 --workers 2 --delay 0.75

# Retry only failed pages
uv run ue5-docs scrape --application-version 5.9 --retry-failures-from docs/5.9/FAILURES.md

# Index it for the MCP server
uv run ue5-docs index --version 5.9
```

> [!NOTE]
> `docs/5.7` currently contains some 5.8 pages from an earlier mixed scrape. For a clean 5.7 corpus, run
> `uv run ue5-docs scrape --application-version 5.7 --force` and then `uv run ue5-docs index --version 5.7 --force`.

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
│       ├── en-us/unreal-engine/   ← ~3,600 Markdown pages
│       ├── toc-tree.json          ← official ToC hierarchy
│       ├── INDEX.md / FAILURES.md
│       └── rag-index.db           ← local hybrid RAG index (gitignored)
├── src/ue5_docs_mcp/
│   ├── cli.py                     ← `ue5-docs` entry point
│   ├── paths.py / versions.py     ← docs-root resolution & version discovery
│   ├── server/                    ← MCP server (tools + runtime state)
│   ├── rag/                       ← chunker, embeddings, SQLite store, indexer
│   ├── scraper/                   ← Epic docs API client + Markdown renderer
│   └── guide/                     ← index / book / mkdocs builder
├── tests/
├── .github/workflows/             ← ci.yml (ruff, mypy, pytest), deploy.yml (Pages)
├── pyproject.toml / uv.lock
└── .mcp.json.template
```

Scraped Markdown is committed so the repo works right after cloning. Derived artifacts (`rag-index.db`, `GUIDE_*.md`, `mkdocs.yml`) are gitignored.

---

## Versioning

Each Unreal Engine release lives side by side under `docs/<version>/`, and the MCP server serves all of them at once.

| UE Version | Pages | Status |
| ---------- | ----- | ------ |
| 5.8 | 3,603 | Current (default) |
| 5.7 | 3,693 | Available (see note above about the mixed scrape) |

---

## Development

```bash
uv sync --all-extras          # runtime + scrape extra + dev tools
uv run ruff check
uv run ruff format --check
uv run mypy
uv run pytest
```

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for guidelines and [`LLM_INTEGRATION.md`](LLM_INTEGRATION.md) for more integration strategies (dual MCP with the Unreal Editor, Cursor, NotebookLM, custom RAG).

---

## Legal Notice

The documentation content in `docs/` is the intellectual property of **Epic Games, Inc.** and is subject to Epic Games' terms of use and copyright. This repository provides open-source tooling (scraper, indexer, MCP server, guide builder) for offline access and personal/educational use only. It does not distribute commercial content or claim authorship of the original documentation.

---

## License

The **tooling** in this repository (everything except the content in `docs/`) is licensed under the [MIT License](LICENSE).

The **documentation content** in `docs/` remains the property of Epic Games, Inc.
