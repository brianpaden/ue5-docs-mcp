# CLAUDE.md

See [`AGENTS.md`](AGENTS.md) for the full repository architecture, `uv` commands, and coding conventions.

## Claude Code Quick Reference

- **Run checks after edits:** `uv run ruff check && uv run ruff format --check && uv run mypy && uv run pytest`
- **Register this repo's MCP server globally:**
  ```bash
  claude mcp add --scope user ue5-docs -- uv run --directory /path/to/ue5-docs-mcp ue5-docs serve
  ```
- **Use the `ue5-docs` MCP tools** when researching Unreal Engine APIs (prefer `search_docs(..., mode="keyword")` for C++ symbols, `mode="hybrid"` for workflows, and `get_doc(slug, section=...)` for targeted reading).
- **Never manually edit files in `docs/`** — modify `src/ue5_docs_mcp/scraper/render.py` and run `uv run ue5-docs render`.
