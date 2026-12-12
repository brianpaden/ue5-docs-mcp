"""Hybrid RAG + MCP server and tooling for versioned Unreal Engine documentation."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("ue5-docs-mcp")
except PackageNotFoundError:  # pragma: no cover - running from an uninstalled tree
    __version__ = "0.0.0+unknown"

__all__ = ["__version__"]
