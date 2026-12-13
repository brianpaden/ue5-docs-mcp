# GitHub Copilot Instructions

Follow [`AGENTS.md`](AGENTS.md) for repository architecture, conventions, and rules.

- **Environment:** Python 3.10+ managed with `uv` (`uv sync --all-extras`).
- **Verification:** Always ensure `uv run ruff check`, `uv run ruff format --check`, `uv run mypy`, and `uv run pytest` pass.
- **Style:** `from __future__ import annotations`, full type annotations (`mypy` strict), 100-char line length (`ruff`), `pathlib.Path` with explicit `encoding="utf-8"`.
- **Corpus protection:** Never edit `docs/<version>/` Markdown directly; update `src/ue5_docs_mcp/scraper/render.py` and re-render via `uv run ue5-docs render`.
