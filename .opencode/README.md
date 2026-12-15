# OpenCode Adapter (`.opencode/`)

OpenCode natively discovers:
- `AGENTS.md` at the repository root
- `.agents/skills/*/SKILL.md` for reusable agent skills
- `.opencode/opencode.json` for OpenCode-specific configuration

## Configuration Notes
- `opencode.json` explicitly loads `AGENTS.md`, `uadf/core/principles.md`, and `uadf/core/governance.md` so OpenCode shares the exact same canonical rules as Antigravity, Claude Code, and Codex.
- Do not duplicate rules here; edit `AGENTS.md` or `uadf/core/` instead.
