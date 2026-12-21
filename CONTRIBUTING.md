# Contributing

PRs welcome — especially new agent templates, translations, and installer
fixes.

## Ground rules

- **Verify agent config formats against official docs** and cite the URL
  in your PR. No guessing config shapes (see the version-dependent notes
  in `docs/AGENTS-GUIDE.md` for why).
- Keep `install.py` stdlib-only and Python 3.10+ compatible.
- Changes must be idempotent and backup-preserving: never clobber
  unrelated keys in a user's config.
- Keep the embedded OpenCode skill (`EMBEDDED_SKILL` in `install.py`) in
  sync with `templates/opencode/skills/rustxng/SKILL.md` — a unit test
  enforces this.

## Run the tests

```bash
python3 -m py_compile install.py
python3 -m unittest discover -s tests -v
HOME="$(mktemp -d)" python3 install.py --agents all --claude-json --dry-run
```

CI runs the same checks on Python 3.10/3.11/3.13.

## Adding an agent

1. Confirm the global + project config paths and JSON/TOML shape from the
   vendor's docs.
2. Add `templates/<agent>/…`, an `install_<agent>()` in `install.py`,
   registry entries (`agent_json_target`, `agent_instructions_path`,
   `agent_present`), project-mode support if applicable, and a section in
   `docs/AGENTS-GUIDE.md`.
3. Add/extend tests in `tests/test_install.py`.
