# Per-agent guide

Exact files, shapes, and verification for each supported agent. Templates
live in [`templates/`](../templates/); the installer writes the same shapes
with your absolute `rustxng` path. All entries assume:

```text
command: /absolute/path/to/rustxng     args: ["mcp", "--profile", "standard"]
```

(Replace `/absolute/path/to/rustxng` with `which rustxng`. The absolute path
matters for GUI agents whose PATH lacks `~/.cargo/bin`.)

## OpenCode (V2)

- Global: `~/.config/opencode/opencode.json` → `mcp.servers.rustxng`
  (`type: local`, `codemode: false`, `protocol: legacy`). An existing
  `opencode.jsonc` is used in preference and merged (JSONC comments are
  dropped on rewrite; a backup is saved).
- Instructions: global `~/.config/opencode/AGENTS.md` + skill
  `~/.config/opencode/skills/rustxng/SKILL.md`.
- Verify: `opencode mcp list` → `✓ rustxng connected`. Config reloads are
  hot; no restart needed.

## Cursor

- Global: `~/.cursor/mcp.json` → `mcpServers.rustxng` (`command`/`args`).
  Project: `.cursor/mcp.json`.
- Instructions: copy `templates/cursor/rules/rustxng.mdc` to the project's
  `.cursor/rules/` (or use `--project .` which installs both files).
- Verify: restart Cursor fully, open chat → Available Tools lists the
  `rustxng` tools.

## Codex (CLI / app / IDE share one config)

- Global: `~/.codex/config.toml` →
  `[mcp_servers.rustxng]` with `command` + `args`. Project (trusted only):
  `.codex/config.toml`.
- Instructions: `~/.codex/AGENTS.md`.
- Verify: `/mcp` in Codex, or `codex mcp list`.

## Claude Code

- User scope: `~/.claude.json` top-level `mcpServers.rustxng`
  (`type: stdio`, `command`, `args`, `env: {}`) — or let the installer use
  the CLI: `claude mcp add --scope user rustxng -- <bin> mcp --profile standard`.
- Project scope: `.mcp.json` at the project root (same shape).
- Instructions: `~/.claude/CLAUDE.md`.
- Verify: `claude mcp list`. Note: some versions mis-handle user-scope
  entries in `~/.claude.json`; project-scope `.mcp.json` always works.

## VS Code + Copilot

- User profile `mcp.json` → `servers.rustxng` (`type: stdio`). Note the
  top-level key is **`servers`**, not `mcpServers` — pasting a Cursor block
  unchanged is the #1 setup error here.
- Project: `.vscode/mcp.json` (same shape).
- Verify: reload window, Copilot Chat → agent mode → tools available.

## Cline

- VS Code global storage: `…/globalStorage/saoudrizwan.claude-dev/settings/cline_mcp_settings.json`
  → `mcpServers.rustxng` with `alwaysAllow` for the four read-only tools.
- The installer writes there only when that directory exists; otherwise use
  Cline → MCP Servers → Configure and paste `templates/cline/…`.

## Gemini CLI

- Global: `~/.gemini/settings.json` → `mcpServers.rustxng`. Project:
  `<project>/.gemini/settings.json`. Never put `_` in server names.
- Instructions: `~/.gemini/GEMINI.md`.
- Verify: `gemini mcp list` — stdio servers only report **Connected** in
  trusted folders (`gemini trust`). Add equivalent:
  `gemini mcp add -s user rustxng <bin> mcp --profile standard`
  (default scope of `add` is project).
- ⚠️ Gemini CLI was superseded by Antigravity CLI for some tiers in 2026;
  the documented settings shape above is per current Gemini docs.

## Windsurf / Devin

- ⚠️ Paths changed with the Devin rebrand and differ by build. Current:
  `~/.config/devin/mcp_config.json` (`$XDG_CONFIG_HOME/devin/…` if set;
  Windows `%APPDATA%/devin/…`). Classic editor discovery:
  `~/.codeium/windsurf/mcp_config.json`. The installer writes the current
  path, plus the classic one when that directory already exists.
- Project (Devin Local/CLI): `.devin/mcp_config.json`.
- Instructions: `~/.config/devin/AGENTS.md`.
- Verify: Cascade MCP panel → Refresh (green dot / tools expand), or open
  the config via “Open MCP config file” to confirm which file your build reads.

## Zed

- Global: `~/.config/zed/settings.json` (JSONC!) → `context_servers.rustxng`
  flat shape `{command, args, env}` — **no** `source` field on current
  builds (older Jun–Nov 2025 builds wanted `"source": "custom"`; Zed
  auto-migrates). Project: `.zed/settings.json`.
- Instructions: `~/.config/zed/AGENTS.md`.
- Verify: Settings → AI → MCP Servers → green dot / “Server is active”.
- ⚠️ Security: old Zed builds auto-ran project `.zed/settings.json` MCP
  commands on open — review configs from untrusted repos before trusting.

## Continue

- Global: `~/.continue/config.yaml` → `mcpServers:` **list** with
  `- name: rustxng`, `type: stdio`, `command`, `args`. Merge; don't
  overwrite `models:` etc. Project: `.continue/mcpServers/<name>.yaml`
  (newer builds also auto-detect `.continue/mcpServers/mcp.json`).
- Instructions: project `.continue/rules/*.md`; global
  `~/.continue/rules/*.md` is confirmed for the Continue CLI, version
  dependent in IDE extensions.
- Verify: Agent mode only — prompt a task that uses a `rustxng_*` tool;
  failures show as `Failed to connect to "rustxng"`.

## JetBrains Junie

- Global: `~/.junie/mcp/mcp.json` → `mcpServers.rustxng`
  (`command`/`args`/`env`). Older builds used `~/.junie/mcp.json` directly —
  the installer merges there too when that file exists. Project:
  `.junie/mcp/mcp.json`. (Don't confuse with JetBrains Air's
  `~/.jetbrains/mcp/mcp.json`.)
- Instructions: `~/.junie/AGENTS.md` (documented for Junie CLI).
- Verify: Settings → Tools → Junie → MCP Settings (Status column), or
  `/mcp` in Junie CLI.

## Any other MCP client

Paste into its stdio `mcpServers` block (`templates/generic/`):

```json
{"mcpServers": {"rustxng": {"command": "rustxng", "args": ["mcp", "--profile", "standard"]}}}
```

and drop `templates/instructions/rustxng-global.md` into its rules file.
