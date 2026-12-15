# Workflow 05: Review & Harden (`Review` Phase)

**Goal:** Perform a rigorous final audit before presenting work to the user.

## Steps

1. **Diff Inspection:**
   - Review `git status` and `git diff` for unintended edits, dead code, debug logs, or duplicated logic.
2. **Security & Governance Check:**
   - Verify no secrets were introduced, inputs are validated, authz is enforced, and no unapproved critical actions occurred.
3. **Documentation Sync:**
   - Confirm `docs/requirements.md`, `docs/architecture.md`, `docs/api-spec.md`, `docs/database.md`, and `docs/runbook.md` reflect the final code.
   - If UADF framework files were updated, run `py scripts/verify_framework.py`.
4. **Final Report:**
   - Summarize changes with clickable file links, exact commands/tests executed after the last edit, and any remaining human actions.
