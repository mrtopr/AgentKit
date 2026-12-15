# UADF Core Principles

## 1. Single Canonical Source of Truth
- `AGENTS.md` and `uadf/core/` define all shared project rules.
- Agent-specific files (`CLAUDE.md`, `.agents/rules/`, `.opencode/`) exist solely as discovery adapters and MUST NOT introduce conflicting rules.

## 2. Development Model: `Plan -> Implement -> Test -> Review`
Every meaningful task progresses through four explicit phases:
1. **Plan:** Clarify scope, inspect relevant Knowledge docs and code, design the solution, and identify risks/approval gates.
2. **Implement:** Write clean, modular, reversible changes scoped strictly to the approved plan.
3. **Test:** Verify behavior with automated tests, linters, type checks, and build commands matching the project's tech stack.
4. **Review:** Audit diffs for correctness, security, edge cases, and documentation drift before marking work complete.

## 3. Adaptive Stack & Project Agnosticism
- Never hardcode assumptions about language, package manager, or framework.
- Inspect `docs/project-brief.md` and repository manifests (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `pubspec.yaml`, etc.) to adapt commands and conventions.

## 4. Semi-Automated Collaboration
- Agents handle exploration, planning drafts, implementation, test authoring, and verification autonomously within safe boundaries.
- Humans retain final authority over architecture direction, ambiguous product trade-offs, and all critical actions defined in `governance.md`.

## 5. Markdown-First Documentation
- Architecture, requirements, API contracts, schemas, and operational runbooks live alongside code in `docs/` as plain Markdown.
- Undocumented architectural changes are incomplete work.
