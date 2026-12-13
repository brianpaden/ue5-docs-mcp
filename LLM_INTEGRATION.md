# LLM & Agent Integration Guide — UE5 Docs

This guide covers configuring the `ue5-docs` MCP server, agent skills, and repository instructions across every major AI coding agent, plus dual-MCP setups with Unreal Engine 5.8+ and standalone RAG pipelines.

> Replace `/path/to/ue5-docs-mcp` (e.g. `C:/repos/ue5-docs-mcp` on Windows) with the path to your local clone. Make sure you have run `uv sync && uv run ue5-docs index --version 5.8` first.

---

## 1. Agent & Editor MCP Configurations

Because `uv run --directory /path/to/ue5-docs-mcp ue5-docs serve` runs inside this repo's virtual environment and automatically locates `docs/<version>/`, you can use `ue5-docs` from **any** Unreal Engine project or workspace on your machine.

To pin a specific UE release for a project, append `"--default-version", "5.8"` (or `"5.7"`, `"5.9"`) to `args`.

### Antigravity

- **Option A — Global MCP config** (`~/.gemini/config/mcp_config.json`, `%USERPROFILE%\.gemini\config\mcp_config.json` on Windows):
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
- **Option B — Plugin bundle** (bundles MCP + the `ue5-docs` skill as one toggleable unit):
  Copy [`plugins/ue5-docs/`](plugins/ue5-docs/) to `~/.gemini/config/plugins/ue5-docs/`, update the `--directory` path in `mcp_config.json`, and inspect under **Additional Options (...) > MCP Servers** / Customizations.
- **Standalone skill:** Copy [`.agents/skills/ue5-docs/`](.agents/skills/ue5-docs/) into `~/.gemini/config/skills/ue5-docs/` (or your Unreal project's `.agents/skills/ue5-docs/`).

### Gemini CLI

Add to `~/.gemini/settings.json` (global) or `.gemini/settings.json` (project-local):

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

Gemini CLI automatically reads [`GEMINI.md`](GEMINI.md) and discovers skills in `.agents/skills/`.

### Claude Code

- **CLI one-liner (global across all projects):**
  ```bash
  claude mcp add --scope user ue5-docs -- uv run --directory /path/to/ue5-docs-mcp ue5-docs serve
  ```
- **Per-repo `.mcp.json`** (see [`.mcp.json.template`](.mcp.json.template)):
  ```json
  {
    "mcpServers": {
      "ue5-docs": {
        "type": "stdio",
        "command": "uv",
        "args": ["run", "--directory", "/path/to/ue5-docs-mcp", "ue5-docs", "serve"]
      }
    }
  }
  ```
- **Skills & instructions:** Claude Code reads [`CLAUDE.md`](CLAUDE.md) (and [`AGENTS.md`](AGENTS.md) if referenced). To install the skill globally for Claude Code, copy [`.agents/skills/ue5-docs/`](.agents/skills/ue5-docs/) to `~/.claude/skills/ue5-docs/`.

### GitHub Copilot (VS Code)

VS Code's MCP configuration uses `.vscode/mcp.json` (or User Settings `mcp.json`) with the **`"servers"`** key (note the schema difference from `"mcpServers"`):

```json
{
  "servers": {
    "ue5-docs": {
      "type": "stdio",
      "command": "uv",
      "args": ["run", "--directory", "/path/to/ue5-docs-mcp", "ue5-docs", "serve"]
    }
  }
}
```

Copilot automatically picks up [`.github/copilot-instructions.md`](.github/copilot-instructions.md) and [`AGENTS.md`](AGENTS.md).

### Cursor

Add to `~/.cursor/mcp.json` (global) or `<project>/.cursor/mcp.json` (per-repo):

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

Cursor automatically reads [`AGENTS.md`](AGENTS.md) and discovers skills in `.agents/skills/`.

### Windsurf

Add to `~/.codeium/windsurf/mcp_config.json`:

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

### OpenAI Codex CLI

Add to `~/.codex/config.toml` (or `<project>/.codex/config.toml`):

```toml
[mcp_servers.ue5-docs]
command = "uv"
args = ["run", "--directory", "/path/to/ue5-docs-mcp", "ue5-docs", "serve"]
```

Codex CLI reads [`AGENTS.md`](AGENTS.md) and discovers skills in `.agents/skills/`.

---

## 2. Shared Streamable HTTP Mode (Optional)

If you run multiple IDEs/agents at once and want the ONNX embedding model loaded once in memory instead of per stdio process:

```bash
uv run --directory /path/to/ue5-docs-mcp ue5-docs serve --transport streamable-http --port 8080
```

Then configure your clients to connect to `http://127.0.0.1:8080/mcp`:

```json
{
  "mcpServers": {
    "ue5-docs": {
      "url": "http://127.0.0.1:8080/mcp"
    }
  }
}
```

*(For VS Code `.vscode/mcp.json`, place `"ue5-docs": { "type": "http", "url": "http://127.0.0.1:8080/mcp" }` under `"servers"`.)*

---

## 3. Using MCP Tools, Resources & Prompts

| Feature | How to use it |
| ------- | ------------- |
| **Hybrid search** | `search_docs(query="How does Lumen handle translucency?", mode="hybrid")` |
| **Exact C++ symbol lookup** | `search_docs(query="SpawnActorDeferred", mode="keyword")` |
| **Section-scoped search** | `search_docs(query="dormancy states", section="Networking")` |
| **Heading jump** | `get_doc(slug="unreal-engine-actor-lifecycle", section="Deferred Spawn")` |
| **Cross-version diff** | `compare_doc_versions(slug="lumen-global-illumination-and-reflections-in-unreal-engine", version_a="5.7", version_b="5.8")` |
| **Browse ToC** | `list_sections(parent="Rendering", depth=2)` |
| **Check installed versions** | `list_versions()` |
| **MCP Resources** | `ue5://versions`, `ue5://toc/{version}`, `ue5://docs/{version}/{slug}` |
| **MCP Prompts** | `explain_ue_topic`, `compare_ue_versions`, `ue_cpp_api_lookup` |

---

## 4. Dual Server Setup: Docs + Unreal Editor (UE 5.8+)

Epic Games added a built-in MCP server to the Unreal Editor (plugin: **Unreal MCP**). Combining it with `ue5-docs` lets an agent look up exact UE 5.8 APIs and then act in the live editor:

1. In Unreal Editor: *Edit → Plugins → search "MCP" → Enable "Unreal MCP" → Restart*.
2. In the Output Log: `ModelContextProtocol.GenerateClientConfig ClaudeCode` (creates `.mcp.json` in your UE project).
3. Add `ue5-docs` alongside `unreal-editor` (see [`.mcp.json.template`](.mcp.json.template)):
   ```json
   {
     "mcpServers": {
       "unreal-editor": {
         "url": "http://127.0.0.1:8000/mcp"
       },
       "ue5-docs": {
         "type": "stdio",
         "command": "uv",
         "args": ["run", "--directory", "/path/to/ue5-docs-mcp", "ue5-docs", "serve", "--default-version", "5.8"]
       }
     }
   }
   ```

---

## 5. Other Offline Workflows (No MCP Required)

- **Workspace Folder Indexing (Cursor / Copilot / Cline):** Add `ue5-docs-mcp/docs/5.8` as a secondary workspace folder and reference it with `@Folders`.
- **NotebookLM / Claude Projects / Custom GPTs:** Zip `docs/5.8/en-us/` (`zip -r ue5-docs-5.8.zip docs/5.8/en-us/`) and upload as knowledge, or generate a hierarchical overview with `uv run ue5-docs guide --mode index --version 5.8`.
- **Custom RAG Pipeline:** The built-in `ue5-docs index` already handles header-aware chunking (`rag/chunker.py`), `BAAI/bge-small-en-v1.5` ONNX embeddings, and SQLite FTS5 + `sqlite-vec` with zero API keys. If you prefer LangChain/LlamaIndex, load `./docs/5.8/en-us/unreal-engine/*.md` directly—every file includes `# Title`, `> Source: ...`, and `> Application Version: ...`.
