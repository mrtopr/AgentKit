# UADF Agent Compatibility Matrix

UADF follows a **Shared Core + Thin Adapters** architecture so every coding agent reads the same rules without conflicting overrides.

| Coding Agent | Root Instructions | Skills Directory | Additional Adapter Files | Canonical Source |
| --- | --- | --- | --- | --- |
| **OpenCode** | `AGENTS.md` | `.agents/skills/` | `.opencode/opencode.json`, `.opencode/README.md` | `AGENTS.md` + `uadf/core/` |
| **Claude Code** | `CLAUDE.md` (references `@AGENTS.md`) | `.claude/skills/` | Synced from `.agents/skills/` via `scripts/sync_adapters.py` | `AGENTS.md` + `uadf/core/` |
| **Antigravity** | `AGENTS.md` | `.agents/skills/` | `.agents/rules/uadf-core.md`, `.agents/rules/uadf-approval-gates.md` | `AGENTS.md` + `uadf/core/` |
| **Codex** | `AGENTS.md` | `.agents/skills/` | Uses root `AGENTS.md` and `.agents/skills/` natively | `AGENTS.md` + `uadf/core/` |

## Synchronization Rules

1. **Never edit `.claude/skills/` directly.** Update `.agents/skills/<skill>/SKILL.md` and run:
   ```powershell
   py scripts/sync_adapters.py
   ```
2. **Never put conflicting rules in `CLAUDE.md`, `.agents/rules/`, or `.opencode/`.** Those files only adapt discovery paths and reinforce `AGENTS.md` and `uadf/core/`.
3. **Verify parity before committing:**
   ```powershell
   py scripts/verify_framework.py
   ```
