---
name: architecture-planning
description: >-
  Analyze requirements, inspect affected codebase boundaries, evaluate trade-offs,
  draft Architecture Decision Records (ADRs), and produce an approval-ready plan.
  Use during the Plan phase before implementing non-trivial features or refactors.
---

# Architecture Planning

Use this skill for the **Plan** phase of `Plan -> Implement -> Test -> Review`.

## Procedure

1. **Gather Context:**
   - Read `docs/project-brief.md`, `docs/requirements.md`, `docs/architecture.md`, and relevant `docs/adr/` files.
   - Locate existing modules, data models, APIs, and tests that interact with the requested change.
2. **Identify Boundaries & Risks:**
   - Check `docs/database.md` and `docs/api-spec.md` for contract impacts.
   - Check `uadf/core/governance.md` for any critical actions requiring explicit human approval.
3. **Design Options & ADRs:**
   - If choosing between architectural patterns, storage engines, or major dependencies, draft `docs/adr/ADR-NNN-<slug>.md` from `docs/adr/ADR-000-template.md`.
4. **Produce Concrete Plan:**
   - List exact files to create/modify, ordered steps, edge cases, rollback notes, and verification commands.
   - Wait for human approval before modifying production code when non-trivial or critical actions apply.
