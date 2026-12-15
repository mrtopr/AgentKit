# Workflow 03: Implement Feature (`Implement` Phase)

**Goal:** Execute the approved plan cleanly while maintaining code quality and safety boundaries.

## Steps

1. **Verify Preconditions:**
   - Confirm the plan is approved and any critical-action gates in `uadf/core/governance.md` have explicit sign-off.
2. **Implement Incrementally:**
   - Follow `uadf/core/coding-standards.md` and the repo's existing idioms.
   - Reuse existing helpers/patterns; keep functions focused and error handling explicit.
3. **Maintain Scope:**
   - Avoid unrelated refactors or unrequested edits to existing comments/docs.
4. **Synchronize Contracts:**
   - Update `docs/api-spec.md`, `docs/database.md`, or `.env.example` if interfaces, schemas, or env vars changed.
5. **Hand Off to Test Phase:**
   - Proceed immediately to [04-test-and-verify.md](./04-test-and-verify.md).
