# AGENTS.md — Canonical UADF Instructions

> **Canonical Source of Truth.** All coding agents (OpenCode, Claude Code, Antigravity, Codex) MUST treat this file and `uadf/core/` as the authoritative engineering specification for this repository. Agent-specific files (`CLAUDE.md`, `.agents/rules/`, `.opencode/`) are thin adapters and MUST NOT contradict this file.

## 1. Mission & Operating Model

This project follows the **Universal Agentic Development Framework (UADF)**:

- **Lifecycle:** `Plan -> Implement -> Test -> Review`
- **Automation Mode:** Semi-automated (agents propose, execute scoped tasks, and verify; humans approve critical actions)
- **Tech Stack:** Adaptive — inspect repository manifests (`docs/project-brief.md`, `package.json`, `pyproject.toml`, etc.) before choosing tools or patterns.
- **Documentation:** Markdown-first — architecture, decisions, and API/database changes live in `docs/`.

## 2. Mandatory Lifecycle (`Plan -> Implement -> Test -> Review`)

1. **Plan:** Read `docs/project-brief.md`, `docs/requirements.md`, and `docs/architecture.md`. For non-trivial changes, write or update a plan/ADR and obtain human confirmation before editing code.
2. **Implement:** Make minimal, cohesive, well-typed changes adhering to `uadf/core/coding-standards.md`. Never duplicate logic or leave dead code.
3. **Test:** Run automated unit/integration/lint/type checks appropriate for the detected stack. Never report checks as passing unless executed after your final edit.
4. **Review:** Self-audit diffs against `uadf/core/governance.md`, update affected `docs/` files, and summarize verification results clearly.

## 3. Human Approval Policy (Critical Actions)

Agents MUST pause and ask for explicit human approval before executing any critical action listed in `uadf/core/governance.md`, including:

- Destructive data or schema operations (`DROP`, `TRUNCATE`, mass `DELETE`, irreversible migrations)
- Production deployments, infrastructure provisioning/deletion, or DNS/secret changes
- Authentication, authorization, encryption, or permission-model changes
- Adding paid external services, third-party APIs, or new runtime dependencies with major license/security impact
- Force-pushing git history or deleting branches/repositories

## 4. Framework Map

- **Core Standards:** `uadf/core/principles.md`, `uadf/core/governance.md`, `uadf/core/coding-standards.md`, `uadf/core/project-types.md`, `uadf/core/context-protocol.md`
- **Knowledge Base:** `docs/README.md` (Brief, Requirements, Architecture, DB, API, ADRs, Runbook, Security)
- **Skills:** `.agents/skills/` (mirrored to `.claude/skills/` for Claude Code)
- **Workflows:** `uadf/workflows/README.md` (`01-init-project` through `06-bugfix-and-hotfix`)
- **Prompts:** `prompts/README.md` (`01-initialize-uadf` through `07-sync-documentation`)
- **Adapters:** `uadf/adapters/compatibility-matrix.md`

## 5. Verification Baseline

Before declaring a task complete:
1. Run the stack's test/lint/build checks.
2. If framework files were modified, run `py scripts/verify_framework.py` (or `python3 scripts/verify_framework.py`).
3. Keep Knowledge docs (`docs/`) synchronized with code changes.
