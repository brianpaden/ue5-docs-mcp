# UE5 Docs Antigravity Plugin

Bundles the `ue5-docs` MCP server configuration and the `ue5-docs` skill so they can be installed and toggled as a single plugin in Antigravity.

## Installation

1. Copy (or symlink) this directory to `~/.gemini/config/plugins/ue5-docs/`:
   - **Windows PowerShell:**
     ```powershell
     Copy-Item -Recurse plugins\ue5-docs "$env:USERPROFILE\.gemini\config\plugins\ue5-docs"
     ```
   - **macOS / Linux:**
     ```bash
     cp -r plugins/ue5-docs ~/.gemini/config/plugins/ue5-docs
     ```
2. Edit `~/.gemini/config/plugins/ue5-docs/mcp_config.json` and replace `/REPLACE/WITH/PATH/TO/ue5-docs-mcp` with the absolute path to your local `ue5-docs-mcp` checkout (e.g. `C:/repos/ue5-docs-mcp`).
3. Ensure you have already synced and indexed at least one UE version in that checkout (`uv sync && uv run ue5-docs index --version 5.8`).

> **Note:** If `ue5-docs` is already configured directly in `~/.gemini/config/mcp_config.json`, remove the duplicate entry from one of the two files so the server isn't launched twice.
