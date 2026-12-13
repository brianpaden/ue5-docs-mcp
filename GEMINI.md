# GEMINI.md

Follow [`AGENTS.md`](AGENTS.md) for project layout, `uv` workflows, and coding standards.

## Gemini CLI & Antigravity Notes

- **Checks:** Run `uv run ruff check`, `uv run ruff format --check`, `uv run mypy`, and `uv run pytest` after changes.
- **MCP & Skills:** Portable skill lives at [`.agents/skills/ue5-docs/SKILL.md`](.agents/skills/ue5-docs/SKILL.md); the Antigravity plugin bundle lives at [`plugins/ue5-docs/`](plugins/ue5-docs/).
- **Generated files:** Do not manually edit `docs/<version>/` Markdown or commit `*.db`, `docs/*/raw/`, or `reports/`.
