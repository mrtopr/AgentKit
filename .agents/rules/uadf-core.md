---
description: UADF canonical core instruction pointer and Plan-Implement-Test-Review lifecycle rule for Antigravity.
---

# Antigravity UADF Core Rule

This project uses the **Universal Agentic Development Framework (UADF)**.

- **Canonical Instructions:** Always follow `AGENTS.md` and `uadf/core/` as the single source of truth.
- **Lifecycle:** Execute non-trivial work in four explicit phases: `Plan -> Implement -> Test -> Review`.
- **Knowledge First:** Read `docs/project-brief.md` and task-relevant files in `docs/` before proposing or making changes.
- **Verification:** Run stack-appropriate tests, linters, and `py scripts/verify_framework.py` (when framework files change) after your final edit before reporting success.
