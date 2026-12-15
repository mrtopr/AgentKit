---
name: code-review-audit
description: >-
  Perform a structured code review auditing correctness, security, performance,
  maintainability, governance compliance, and documentation alignment. Use during
  the Review phase or when auditing a diff or pull request.
---

# Code Review Audit

Use this skill for the **Review** phase of `Plan -> Implement -> Test -> Review`.

## Audit Checklist

1. **Diff & Scope:**
   - Inspect `git status` and `git diff` for unintended edits, dead code, debug leftovers, or duplicated logic.
2. **Correctness & Edge Cases:**
   - Check null/empty handling, concurrency/race risks, error propagation, and resource cleanup.
3. **Security & Governance:**
   - Verify parameterized queries, server-side authz, input validation, and zero committed secrets per `uadf/core/governance.md`.
4. **Test & Verification Adequacy:**
   - Confirm tests actually validate the changed behavior and ran after the final edit.
5. **Knowledge Alignment:**
   - Check that `docs/` reflects any schema, API, architecture, or operational changes.
6. **Output Format:**
   - Report prioritized findings (`Critical`, `High`, `Medium`, `Low`) with exact file paths, line numbers, and concrete fixes.
