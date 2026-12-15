# CLAUDE.md — Claude Code Adapter

> This file is the **Claude Code** adapter for the Universal Agentic Development Framework (UADF).
> **Canonical instructions live in [`AGENTS.md`](./AGENTS.md).** Always read and follow `AGENTS.md` and `uadf/core/` first.

## Agent-Specific Discovery

- **Primary Instructions:** `@AGENTS.md`
- **Core Standards & Governance:** `uadf/core/`
- **Claude Skills Directory:** `.claude/skills/` (kept in sync with canonical `.agents/skills/` via `scripts/sync_adapters.py`)
- **Workflows:** `uadf/workflows/`
- **Project Knowledge:** `docs/`

## Operating Reminders for Claude Code

1. Follow `Plan -> Implement -> Test -> Review` strictly.
2. Respect all human-approval gates in `uadf/core/governance.md`.
3. Never edit `.claude/skills/` independently of `.agents/skills/` — edit `.agents/skills/` and run `py scripts/sync_adapters.py` (or `python3 scripts/sync_adapters.py`).
