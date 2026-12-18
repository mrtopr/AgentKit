<p align="center">
  <img src="./assets/agentkit-banner.svg" alt="AgentKit — Universal Agentic Development Framework" width="100%" />
</p>

<p align="center">
  <a href="https://github.com/mrtopr/AgentKit/actions/workflows/verify-uadf.yml"><img src="https://img.shields.io/github/actions/workflow/status/mrtopr/AgentKit/verify-uadf.yml?label=Verify%20AgentKit&style=flat-square" alt="Verify AgentKit CI" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square" alt="MIT License" /></a>
  <img src="https://img.shields.io/badge/Version-1.0.0-6366f1.svg?style=flat-square" alt="Version 1.0.0" />
  <img src="https://img.shields.io/badge/Python-3.9%2B-3776ab.svg?style=flat-square&logo=python&logoColor=white" alt="Python 3.9+" />
  <img src="https://img.shields.io/badge/Agents-OpenCode%20%7C%20Claude%20Code%20%7C%20Antigravity%20%7C%20Codex-0ea5e9.svg?style=flat-square" alt="Supported Coding Agents" />
</p>

# AgentKit

**AgentKit** is a reusable, agent-independent software engineering framework built on the **Universal Agentic Development Framework (UADF)** specification. Instead of writing separate, conflicting instruction files for every AI coding tool, AgentKit gives every project **one canonical source of truth** (`AGENTS.md` + `uadf/core/`) paired with thin, synchronized adapters for **OpenCode**, **Claude Code**, **Antigravity**, and **Codex**.

---

## Why AgentKit? (Key Advantages)

- **Single Canonical Source of Truth** — Maintain your engineering standards, coding conventions, and governance once in `AGENTS.md` and `uadf/core/`. Agent-specific files (`CLAUDE.md`, `.agents/rules/`, `.opencode/`) stay thin and never contradict each other.
- **Multi-Agent Portability** — Switch seamlessly between **OpenCode**, **Claude Code**, **Antigravity**, and **Codex** on the same codebase without rewriting prompts, skills, or project rules.
- **Safe, Non-Destructive Project Adoption** — Initialize any new or existing repository in seconds with `scripts/init_project.py`. Existing source files, configs, and docs are preserved by default.
- **Automatic Tech-Stack Detection** — `scripts/stack_detector.py` inspects manifests (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `pubspec.yaml`, etc.) to infer project type, frameworks, package manager, and test/lint/build commands automatically.
- **Structured `Plan -> Implement -> Test -> Review` Lifecycle** — Enforces planning before coding, automated verification after edits, and self-audits before completion.
- **Human-in-the-Loop Governance** — Explicit approval gates in `uadf/core/governance.md` prevent agents from running destructive database operations, production deployments, auth/security changes, or force-pushes without confirmation.
- **Zero External Dependencies & Built-in CI** — All CLI scripts use Python's standard library only and ship with a GitHub Actions workflow (`.github/workflows/verify-uadf.yml`) that validates structure, adapter parity, and hygiene on every push.

---

## Five-Layer Architecture

| Layer | Location | Purpose |
| --- | --- | --- |
| **1. Core** | `AGENTS.md`, `uadf/core/` | Canonical principles, coding standards, human-approval governance, project-type rules, and context protocol |
| **2. Knowledge** | `docs/` | Markdown-first templates for project brief, requirements, architecture, ADRs, database, API spec, runbook, and security |
| **3. Skills** | `.agents/skills/` + `.claude/skills/` | 7 reusable engineering skills (`project-bootstrap`, `architecture-planning`, `feature-implementation`, `test-engineering`, `code-review-audit`, `debugging-and-rca`, `release-and-docs`) |
| **4. Workflows** | `uadf/workflows/` | 6 step-by-step lifecycle workflows (`01-init-project` through `06-bugfix-and-hotfix`) |
| **5. Adapters** | `CLAUDE.md`, `.agents/rules/`, `.opencode/`, `uadf/adapters/` | Agent-specific discovery entrypoints synced to the canonical core |

---

## Agent Compatibility

| Coding Agent | Root Instructions | Skills Path | Adapter Files |
| --- | --- | --- | --- |
| **OpenCode** | `AGENTS.md` | `.agents/skills/` | `.opencode/opencode.json`, `.opencode/README.md` |
| **Claude Code** | `CLAUDE.md` (references `@AGENTS.md`) | `.claude/skills/` | Synced from `.agents/skills/` via `scripts/sync_adapters.py` |
| **Antigravity** | `AGENTS.md` | `.agents/skills/` | `.agents/rules/uadf-core.md`, `.agents/rules/uadf-approval-gates.md` |
| **Codex** | `AGENTS.md` | `.agents/skills/` | Native `AGENTS.md` + `.agents/skills/` discovery |

---

## Quick Start

### 1. Clone AgentKit

```bash
git clone https://github.com/mrtopr/AgentKit.git
cd AgentKit
```

### 2. Verify the Framework

**Windows PowerShell**
```powershell
py .\scripts\verify_framework.py
```

**Linux / macOS**
```bash
python3 scripts/verify_framework.py
```

### 3. Initialize Any New or Existing Project

```powershell
# Preview files that will be created (no writes)
py .\scripts\init_project.py --root "D:\path\to\your-project" --dry-run

# Adopt AgentKit into an existing or new project (preserves existing files by default)
py .\scripts\init_project.py --root "D:\path\to\your-project" --git-init

# Verify the initialized project
py "D:\path\to\your-project\scripts\verify_framework.py" --root "D:\path\to\your-project"
```

### 4. Run the First-Time Agent Prompt

Open the initialized project in **OpenCode**, **Claude Code**, **Antigravity**, or **Codex** and paste [`prompts/01-initialize-uadf.md`](./prompts/01-initialize-uadf.md):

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

## CLI Tooling (`scripts/`)

| Script | Description |
| --- | --- |
| `scripts/init_project.py` | Adopts AgentKit/UADF into any target directory with stack detection, `--dry-run`, `--agents`, `--force`, and `--git-init` |
| `scripts/stack_detector.py` | Detects languages, frameworks, package managers, and test/lint/build commands (`--json` supported) |
| `scripts/verify_framework.py` | Validates required files, JSON configs, skill YAML frontmatter, adapter parity, Python syntax, and repo hygiene |
| `scripts/sync_adapters.py` | Mirrors canonical `.agents/skills/` to `.claude/skills/` (`--check` for CI) |
| `scripts/build_zip.py` | Builds and verifies a clean distributable `dist/agentkit.zip` archive |

---

## License

This project is licensed under the **MIT License** — see the [LICENSE](./LICENSE) file for details.
