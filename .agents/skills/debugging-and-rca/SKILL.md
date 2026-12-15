---
name: debugging-and-rca
description: >-
  Perform hypothesis-driven debugging and root-cause analysis (RCA), write a
  failing regression test, apply a minimal fix, and verify recovery. Use when
  investigating bugs, test failures, or runtime regressions.
---

# Debugging and Root-Cause Analysis (RCA)

Use this skill when diagnosing defects, failing tests, or production/local incidents.

## Procedure

1. **Reproduce Reliably:**
   - Capture exact error messages, stack traces, environment conditions, and a minimal deterministic reproduction command or test.
2. **Form & Test Hypotheses:**
   - Inspect the failing code path, recent diffs (`git log` / `git diff`), and boundary inputs. Narrow down where actual state diverges from expected state.
3. **Identify Root Cause:**
   - Distinguish root cause from downstream symptoms. Document the exact file, symbol, and condition causing the defect.
4. **Check Governance Gates:**
   - Obtain human approval per `uadf/core/governance.md` if the fix modifies database schemas, auth/security logic, or production state.
5. **Fix & Regression-Test:**
   - Write or update a test that fails before the fix and passes after.
   - Apply the minimal, clean fix and re-run the relevant test, lint, and build suite.
