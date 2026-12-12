# Changelog

All notable changes to this project are documented here.

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).
Version tags map to Unreal Engine versions (e.g. `v5.7` = UE 5.7 docs).

---

## [Unreleased]

### Planned
- Clean re-scrape of UE 5.7 (`docs/5.7` currently contains some 5.8 pages)
- Optional distribution of per-version corpora + prebuilt RAG indexes as release assets

---

## [3.0.0] — 2026-12-11

### Breaking
- Package renamed from `mcp_server` to **`ue5_docs_mcp`** (src layout, `src/ue5_docs_mcp/`). `python -m mcp_server.server` no longer exists. Use `ue5-docs serve` (or `uvx ue5-docs-mcp`).
- `scripts/scrape_epic_docs.py`, `scripts/build_guide.py`, and `scripts/build_rag_index.py` were replaced by `ue5-docs scrape`, `ue5-docs guide`, and `ue5-docs index`.
- `requirements.txt` was removed; dependencies live in `pyproject.toml` / `uv.lock`. Scraper deps are in the optional `scrape` extra.
- Legacy `docs-md-py/` (a duplicate of `docs/5.7`) and legacy-folder discovery were removed. Docs live in `docs/<version>/`.

### Added
- Unified `ue5-docs` CLI (`serve`, `index`, `scrape`, `guide`, `versions`) plus a `ue5-docs-mcp` alias for `serve`.
- Hybrid RAG MCP server: SQLite FTS5 BM25 + `sqlite-vec` cosine vectors fused with RRF, local ONNX embeddings (`BAAI/bge-small-en-v1.5` via fastembed), and an incremental hash-based indexer.
- MCP tools: `search_docs` (modes and section filter), `get_doc` (heading jump and pagination), `list_sections` (real ToC hierarchy), `list_versions`.
- Docs-root resolution: `--docs-root` → `UE5_DOCS_ROOT` → nearest `docs/` above CWD → source checkout → per-user data dir.
- Streamable HTTP / SSE transports (`ue5-docs serve --transport streamable-http`).
- Scraper rate-limit handling: global pacing across workers, a shared 429 cooldown, `Retry-After` support, and exponential backoff with jitter.
- CI workflow (ruff, ruff format, mypy, pytest on Linux and Windows, Python 3.10 and 3.13); the test suite was split into focused modules.

### Changed
- Build backend is now `uv_build`; requires `mcp>=2.3,<3`.
- The version folder name (`docs/5.7`) now takes precedence over `toc-tree.json` metadata. This fixes 5.7 being hidden behind 5.8.
- Guide builder translated to English. `mkdocs.yml` now writes `docs_dir` relative to the config file, and `GUIDE_*.md` default to inside the version folder.
- The indexer checkpoints and truncates the SQLite WAL when it finishes.
- GitHub Pages deploy uses uv and builds the site from UE 5.8.
- `GUIDE_BOOK.md` / `GUIDE_INDEX.md` are no longer tracked (regenerate with `ue5-docs guide`).

---

## [v5.7.0] — 2026-03-10

### Added
- Complete UE 5.7 documentation corpus (3,444 pages, 99.25% success rate)
- MCP server (`mcp_server/server.py`) for direct LLM integration
- `llms.txt` for LLM discovery
- `LLM_INTEGRATION.md` with 5 integration strategies including UE 5.8 dual-MCP setup
- `.mcp.json.template` for configuring both docs + Unreal Editor MCP servers
- `pyproject.toml` — installable as `pip install -e ".[mcp]"`
- `CONTRIBUTING.md`, `LICENSE` (MIT, tooling only)
- `.gitattributes` for consistent line endings

### Changed
- Rewrote `README.md` — developer-first, LLM-focused, English
- Improved `.gitignore` — excludes generated files and RTFM index

### Tooling
- `scrape_epic_docs.py` — multi-threaded scraper with resumable downloads
- `build_guide.py` — generates index, book, and MkDocs config
- GitHub Actions CI/CD for GitHub Pages deployment

---

## Versioning Policy

Each Unreal Engine version gets a **git tag** on the commit where that version's documentation was last updated.

| Tag | UE Version | Docs Date |
|-----|-----------|-----------|
| `v5.7` | Unreal Engine 5.7 | 2026-03-10 |
| `v5.8` | Unreal Engine 5.8 | TBD |

To access a specific version:

```bash
# UE 5.7 docs
git checkout v5.7

# Latest docs (main branch)
git checkout main
```

To scrape a new version yourself:

```bash
# UE 5.8 (when available)
python scripts/scrape_epic_docs.py \
  --out-dir docs-md-py \
  --application-version 5.8 \
  --workers 4
```
