---
name: test-engineering
description: >-
  Design, write, and execute unit, integration, and end-to-end tests along with
  linters, typechecks, and builds. Use during the Test phase or whenever verifying
  code changes.
---

# Test Engineering

Use this skill for the **Test** phase of `Plan -> Implement -> Test -> Review`.

## Procedure

1. **Map Test Strategy to Project Type:**
   - Consult `uadf/core/project-types.md` and `docs/project-brief.md` for the project's test runner, linter, typechecker, and build command.
2. **Cover Critical Scenarios:**
   - Test happy paths, boundary values, malformed inputs, error paths, and authorization/permission checks.
   - Mock external network/payment boundaries cleanly without masking real business logic.
3. **Execute After Final Edit:**
   - Run all relevant test, lint, typecheck, and build commands **after** the final code edit.
   - Never relax or skip failing assertions to force a green run.
4. **Report Observed Results:**
   - Record exact commands executed, pass/fail counts, and any skipped or unrun checks due to environment limits.
