---
name: project-bootstrap
description: >-
  Inspect a repository, detect its tech stack and project type, initialize or
  verify UADF documentation, and establish baseline test/lint/build commands.
  Use when onboarding UADF to a new or existing project or setting up project context.
---

# Project Bootstrap

Use this skill when starting work in a newly initialized UADF repository or onboarding UADF onto an existing codebase.

## Procedure

1. **Read Canonical Core:**
   - Read `AGENTS.md`, `uadf.config.json`, and `uadf/core/project-types.md`.
2. **Inspect Stack & Manifests:**
   - Run `py scripts/stack_detector.py --root .` (or `python3 scripts/stack_detector.py --root .`) if available, or inspect manifests (`package.json`, `pyproject.toml`, `requirements.txt`, `go.mod`, `Cargo.toml`, `pubspec.yaml`, `pom.xml`, etc.).
3. **Populate Knowledge Baseline:**
   - Update `docs/project-brief.md` with project name, project type (`web-app`, `backend-system`, `mobile-app`, `desktop-app`, `ai-ml-app`, or `api-service`), goals, non-goals, and verified commands.
   - Update `docs/runbook.md` with setup steps and environment variable placeholders (never real secrets).
4. **Verify Framework Integrity:**
   - Run `py scripts/verify_framework.py --root .` and confirm structural verification passes.
5. **Summarize Findings:**
   - Report detected stack, active agent adapters, baseline commands, and any missing project documentation to the user.
