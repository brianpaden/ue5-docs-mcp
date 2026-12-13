# AGENTS.md — Repository Guide for AI Coding Agents

`ue5-docs-mcp` is a versioned Unreal Engine documentation corpus, scraper, guide builder, and hybrid RAG MCP server built with `uv` (`src/ue5_docs_mcp/`).

## Repository Layout

- `src/ue5_docs_mcp/` — installable Python 3.10+ package (`uv_build`, v3):
  - `cli.py` — unified `ue5-docs` CLI (`serve`, `index`, `scrape`, `render`, `guide`, `audit`, `eval`, `versions`) + `ue5-docs-mcp` alias for `serve`
  - `paths.py`, `versions.py` — docs-root resolution (`--docs-root` → `UE5_DOCS_ROOT` → CWD walk → checkout `docs/` → `platformdirs`) and semantic version discovery
  - `server/` (`app.py`, `state.py`) — MCP server exposing 5 read-only tools (`search_docs`, `get_doc`, `list_sections`, `list_versions`, `compare_doc_versions`), 3 resources (`ue5://versions`, `ue5://toc/{version}`, `ue5://docs/{version}/{slug}`), and 3 prompts
  - `rag/` (`chunker.py`, `embeddings.py`, `store.py`, `indexer.py`) — header-aware Markdown chunker, `fastembed` (`BAAI/bge-small-en-v1.5`), SQLite FTS5 + `sqlite-vec` hybrid RRF store, incremental SHA-256 indexer
  - `scraper/` (`client.py`, `render.py`, `scrape.py`, `deps.py`) — Epic Developer Community API client (global pacing + shared 429 cooldown) and recursive block renderer (`scrape` extra)
  - `guide/` (`builder.py`) — generates `GUIDE_INDEX.md`, `GUIDE_BOOK.md`, and `mkdocs.yml`
  - `quality/` (`inventory.py`, `fidelity.py`, `browser.py`, `metrics.py`, `queries.py`, `evaluate.py`) — raw-vs-Markdown fidelity audit, Playwright live check (`browser` extra), and RAG/MCP evaluation
- `docs/<version>/` — scraped Markdown per UE release (`docs/5.8/`, `docs/5.7/`)
- `evals/<version>/` — deterministic `known_items.jsonl` and curated `curated.json` benchmark sets
- `tests/` — offline `pytest` suite
- `.agents/skills/ue5-docs/SKILL.md` — portable skill for using the `ue5-docs` MCP server in Unreal projects
- `plugins/ue5-docs/` — Antigravity plugin bundle (`plugin.json`, `mcp_config.json`, `skills/`)

## Standard Commands

```bash
uv sync --all-extras          # install core + scrape + browser + dev (ruff, mypy, pytest)
uv run ruff check             # lint
uv run ruff format --check    # formatting (line length 100)
uv run mypy                   # type-check src/ and tests/
uv run pytest                 # offline test suite
```

## Rules & Conventions

1. **Never hand-edit scraped files under `docs/<version>/`.** Fix `src/ue5_docs_mcp/scraper/render.py` and re-render offline with `uv run ue5-docs render --version <ver>`.
2. **Never commit derived/cache artifacts.** `docs/*/raw/`, `*.db`, `reports/`, `GUIDE_BOOK.md`, `GUIDE_INDEX.md`, and `mkdocs.yml` are gitignored.
3. **Keep core dependencies lean.** Scraper deps (`cloudscraper`, `markdownify`) belong in the `scrape` extra; Playwright belongs in the `browser` extra. Import them lazily in subcommands so `ue5-docs serve` starts fast without extras.
4. **Always run `ruff check`, `ruff format --check`, `mypy`, and `pytest`** after code changes. Keep all tests offline (no network, no real ONNX downloads, no browser launches in unit tests).
5. **Preserve existing comments and docstrings** unless directly outdated by your change.
