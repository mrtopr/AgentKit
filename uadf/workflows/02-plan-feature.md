# Workflow 02: Plan Feature (`Plan` Phase)

**Goal:** Produce a clear, risk-aware implementation plan before modifying production code.

## Steps

1. **Load Context:**
   - Read `docs/project-brief.md`, `docs/requirements.md`, and `docs/architecture.md`.
   - Inspect existing code paths and tests relevant to the request.
2. **Clarify Ambiguities:**
   - List assumptions, edge cases, and non-goals. Ask the user if product/UX trade-offs are ambiguous.
3. **Design & Impact Analysis:**
   - Identify affected modules, database migrations (`docs/database.md`), API contracts (`docs/api-spec.md`), and security implications (`docs/security-and-compliance.md`).
   - Draft an ADR in `docs/adr/` if introducing a new dependency, pattern, or structural boundary.
4. **Check Approval Gates:**
   - Flag any critical actions per `uadf/core/governance.md`.
5. **Deliver Plan for Human Approval:**
   - Present ordered implementation steps, file targets, and verification criteria. Wait for approval before coding non-trivial changes.
