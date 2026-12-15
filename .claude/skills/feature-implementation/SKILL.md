---
name: feature-implementation
description: >-
  Implement approved feature plans cleanly across any tech stack with modular code,
  strict boundary validation, and doc synchronization. Use during the Implement
  phase after a plan is approved.
---

# Feature Implementation

Use this skill for the **Implement** phase of `Plan -> Implement -> Test -> Review`.

## Procedure

1. **Confirm Approval & Scope:**
   - Verify the implementation plan is agreed upon and all critical-action gates in `uadf/core/governance.md` have human approval.
2. **Follow Code Quality Rules:**
   - Adhere to `uadf/core/coding-standards.md` and existing repository conventions.
   - Reuse existing utilities; avoid duplicating logic or introducing silent fallbacks.
   - Validate untrusted inputs at API, CLI, and UI boundaries.
3. **Keep Changes Minimal & Cohesive:**
   - Touch only files required by the approved plan; preserve unrelated comments and behavior.
4. **Update Contracts & Config:**
   - Update `docs/api-spec.md`, `docs/database.md`, `docs/runbook.md`, and `.env.example` if contracts or environment variables changed.
5. **Transition to Testing:**
   - Hand off directly to the `test-engineering` skill before concluding.
