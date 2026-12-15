# Workflow 06: Bugfix & Hotfix

**Goal:** Resolve defects systematically with minimal blast radius and permanent regression coverage.

## Steps

1. **Reproduce & Scope:**
   - Confirm expected vs. actual behavior and identify a minimal reproduction test or command.
2. **Root Cause Analysis:**
   - Trace the failure to its source rather than patching symptoms.
3. **Human Gate Check:**
   - If the fix touches production data, auth, or migrations, obtain human approval per `uadf/core/governance.md`.
4. **Minimal Fix & Regression Test:**
   - Apply the smallest clean fix and add a regression test that fails before the fix and passes after.
5. **Verify & Document:**
   - Run the test suite, lint/type checks, and document any operational lessons in `docs/runbook.md` if relevant.
