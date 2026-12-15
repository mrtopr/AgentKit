# Universal Agentic Development Framework (UADF)

**UADF v1.0** is an agent-independent, Markdown-first software engineering framework designed to initialize and govern any software project—whether you use **OpenCode**, **Claude Code**, **Antigravity**, or **Codex**.

It provides **one canonical source of truth** for project instructions, paired with thin agent-specific adapters so multiple AI coding agents collaborate consistently without conflicting rules.

---

## Core Configuration

| Setting | Decision |
| --- | --- |
| **Complexity** | Advanced |
| **Automation** | Semi-automated |
| **Tech Stack** | Adaptive (Web, Backend, Mobile, Desktop, AI/ML, APIs) |
| **Coding Agents** | OpenCode, Claude Code, Antigravity, Codex |
| **Architecture** | Shared Core + Agent Adapters |
| **Development Model** | `Plan -> Implement -> Test -> Review` |
| **Approval Policy** | Human approval required for critical actions |
| **Documentation** | Markdown-first |

---

## Five-Layer Architecture

1. **Core (`AGENTS.md`, `uadf/core/`)** — Canonical engineering principles, coding standards, human-approval governance, and stack adaptation rules.
2. **Knowledge (`docs/`)** — Project brief, requirements, architecture, ADRs, database, API specs, runbook, and security templates.
3. **Skills (`.agents/skills/` + `.claude/skills/`)** — 7 reusable, progressive-disclosure engineering procedures.
4. **Workflows (`uadf/workflows/`)** — 6 step-by-step lifecycle workflows following `Plan -> Implement -> Test -> Review`.
5. **Adapters (`CLAUDE.md`, `.agents/rules/`, `.opencode/`, `uadf/adapters/`)** — Agent-specific discovery entrypoints synced to the shared core.

---

## Quick Start

### 1. Verify the framework (Windows PowerShell)

```powershell
cd "D:\CODING\My Projects\universal-agentic-development-framework"
py .\scripts\verify_framework.py
```

*(On Linux/macOS, use `python3 scripts/verify_framework.py`.)*

### 2. Initialize a new or existing project with UADF

```powershell
# Adopt UADF into an existing project (preserves existing files by default)
py .\scripts\init_project.py --root "D:\CODING\My Projects\MyNewApp"

# Preview what will be created without writing files
py .\scripts\init_project.py --root "D:\CODING\My Projects\MyNewApp" --dry-run

# Scaffold with explicit project name and type
py .\scripts\init_project.py --root "D:\CODING\My Projects\MyNewApp" --project-name "MyNewApp" --project-type "web-app"
```

### 3. First prompt in your initialized project

Open the project in OpenCode, Claude Code, Antigravity, or Codex and run:

```text
Read AGENTS.md and initialize UADF.

Inspect the complete framework and explain:
1. Its architecture.
2. Available skills and workflows.
3. Agent-specific compatibility.
4. How to use it for a new project.
5. Any missing or conflicting configurations.

Do not modify the framework yet.
```

---

## Included Scripts

- `scripts/init_project.py` — Project initializer with automatic tech-stack detection and safe non-destructive file copying.
- `scripts/verify_framework.py` — Validates structure, frontmatter, adapter parity, Python syntax, and framework hygiene.
- `scripts/sync_adapters.py` — Syncs `.claude/skills/` from canonical `.agents/skills/`.
- `scripts/stack_detector.py` — Detects languages, frameworks, package managers, and test/lint/build commands.
- `scripts/build_zip.py` — Packages a clean distributable ZIP archive of the framework.
