# Workflow 04: Test & Verify (`Test` Phase)

**Goal:** Prove correctness through automated tests and static checks executed after the final edit.

## Steps

1. **Author / Update Tests:**
   - Cover happy paths, boundary conditions, invalid inputs, and authorization/failure modes.
2. **Run Verification Suite:**
   - Execute the stack's unit tests, integration tests, linter, typechecker, and build command from `docs/project-brief.md` / `docs/runbook.md`.
3. **Handle Failures Honestly:**
   - Fix root causes rather than relaxing assertions or skipping tests.
   - Re-run affected checks after every fix.
4. **Record Exact Results:**
   - Capture the exact commands run, pass/fail counts, and any unverified areas (e.g., external sandbox limits) for the Review phase.
