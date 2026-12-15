---
name: release-and-docs
description: >-
  Synchronize Knowledge docs, ADRs, runbooks, and release notes, and run final
  pre-release verification checks. Use before shipping releases, creating PRs,
  or updating UADF adapters.
---

# Release and Documentation Sync

Use this skill to keep Markdown documentation accurate and prepare changes for review or release.

## Procedure

1. **Sync Knowledge Layer (`docs/`):**
   - Check `docs/project-brief.md`, `docs/requirements.md`, `docs/architecture.md`, `docs/database.md`, `docs/api-spec.md`, `docs/runbook.md`, and `docs/security-and-compliance.md` against current code.
   - Add an ADR in `docs/adr/` for any significant architectural decision made during the change.
2. **Sync Framework Adapters (if UADF files changed):**
   - Run `py scripts/sync_adapters.py` to keep `.claude/skills/` identical to `.agents/skills/`.
   - Run `py scripts/verify_framework.py` to validate repository structure and hygiene.
3. **Pre-Release Gate:**
   - Confirm all tests, linters, and builds pass after the final edit.
   - Request explicit human approval before tagging releases, deploying, or pushing protected branches.
