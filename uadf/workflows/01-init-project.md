# Workflow 01: Initialize Project

**Goal:** Adopt UADF into a new or existing repository with accurate stack detection and zero destructive overwrites.

## Steps

1. **Run Initializer (if not yet adopted):**
   ```powershell
   py scripts/init_project.py --root "<target-project-path>"
   ```
2. **Inspect Repository & Stack:**
   - Read `AGENTS.md`, `uadf.config.json`, and `docs/project-brief.md`.
   - Inspect existing manifests (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, etc.) or run `py scripts/stack_detector.py --root "."`.
3. **Complete Knowledge Baseline:**
   - Update `docs/project-brief.md` with project goals, non-goals, project type, and verified test/lint/build commands.
   - Record initial architecture and constraints in `docs/architecture.md` and `docs/runbook.md`.
4. **Verify Framework Integrity:**
   - Run `py scripts/verify_framework.py --root "."` and confirm all checks pass.
5. **Human Checkpoint:**
   - Present the detected stack, baseline commands, and any missing docs/config to the user for confirmation.
