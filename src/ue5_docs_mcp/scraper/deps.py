"""Helpers for the optional ``scrape`` extra dependencies."""

from __future__ import annotations

import importlib.util

SCRAPE_EXTRA_MODULES = ("cloudscraper", "markdownify")

INSTALL_HINT = (
    "Scraper dependencies are not installed. Install the 'scrape' extra:\n"
    "  uv sync --extra scrape            (in a source checkout)\n"
    "  uv tool install 'ue5-docs-mcp[scrape]'   (as a global tool)"
)


class MissingScrapeDependencies(RuntimeError):
    """Raised when the optional ``scrape`` extra is not installed."""


def missing_scrape_modules() -> list[str]:
    return [name for name in SCRAPE_EXTRA_MODULES if importlib.util.find_spec(name) is None]


def require_scrape_deps() -> None:
    missing = missing_scrape_modules()
    if missing:
        raise MissingScrapeDependencies(f"Missing: {', '.join(missing)}.\n{INSTALL_HINT}")
