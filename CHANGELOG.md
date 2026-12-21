# Changelog

All notable changes to this project are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/).

## [0.2.1] - 2026-12-21

### Fixed
- CI matrix: Python 3.9 is unavailable on current Ubuntu runners; minimum
  supported version is now 3.10 (docs updated accordingly).

## [0.2.0] - 2026-12-21

### Added
- Agents: Gemini CLI, Windsurf/Devin, Zed, Continue, JetBrains Junie
  (11 agents total), each with templates and per-agent guide entries.
- `--status`: per-agent presence/configuration report.
- `--uninstall`: clean removal of entries, instruction blocks and the
  OpenCode skill (backups kept).
- `--doctor`: binary version, update check, MCP probe and agent-CLI
  connection probes.
- `--only-installed`: restrict `--agents all` to agents detected locally.
- `--interactive`: TTY prompts for agents/profile.
- `--project DIR`: project-scoped installs (Cursor rules included).
- JSONC support (OpenCode `.jsonc`, Zed settings): comments/trailing
  commas parse correctly; warned before any comment-dropping rewrite.
- `--dry-run` now prints unified diffs of intended changes.
- OpenCode skill embedded in `install.py` (single-file installs work).
- `install.ps1` for Windows; HTTP-mode templates + guide
  (`docs/HTTP-MODE.md`).
- Demo (`demo/demo.sh`, transcript + rendered PNG), social-preview
  image, comparison table, community-post drafts.
- Unit tests (`tests/`) and GitHub Actions CI.

### Fixed
- VS Code user `mcp.json` path construction on Windows.

## [0.1.0] - 2026-12-21

### Added
- Initial wiring kit: stdlib-only installer + templates for OpenCode,
  Cursor, Codex, Claude Code, VS Code Copilot and Cline; global
  instructions block and OpenCode `rustxng` skill; backup-on-write and
  idempotent merges; English + Arabic READMEs.
