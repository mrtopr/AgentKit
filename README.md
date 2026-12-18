# Agent Kit (AgentKit)

> AgentKit — a reusable, agent-independent software engineering framework built on UADF.

AgentKit is a reusable engineering framework built on the Universal Agentic Development Framework (UADF) specification. Instead of maintaining conflicting instruction files for each AI coding tool, it provides one canonical source of truth (`AGENTS.md` + `uadf/core/`) paired with thin, synchronized adapters for OpenCode, Claude Code, Antigravity and Codex. It ships workflow prompts, Python CLI tooling, docs and architecture decision records.

## Features

- Single canonical instruction source with generated adapters (`.opencode/`, `.claude/`, `.agents/`)
- Five-layer architecture: core governance, protocols, standards, compatibility matrix and tool adapters
- CLI tooling in `scripts/`: `verify_framework.py`, `init_project.py` (adopt AgentKit in new/existing projects, with `--dry-run` and `--git-init`), `stack_detector.py`, `sync_adapters.py`, `build_zip.py`
- Seven-step workflow prompts (`prompts/01-initialize-uadf.md` … `07-sync-documentation.md`)
- Docs set (`api-spec.md`, `architecture.md`, `database.md`, `project-brief.md`, `requirements.md`, `runbook.md`, `security-and-compliance.md`, ADR template)
- `.editorconfig`, GitHub workflow, `uadf.config.json`, `assets/`

## Tech Stack

- UADF specification (Markdown)
- Python 3 CLI scripts (stdlib)
- JSON config
- Git / GitHub

## Project Structure

```text
.agents/
  rules/
  skills/
.claude/
  skills/
.github/
  workflows/
.opencode/
  README.md
  opencode.json
assets/
  agentkit-banner.svg
docs/
  adr/
  README.md
  api-spec.md
  architecture.md
  database.md
  project-brief.md
  requirements.md
  runbook.md
  security-and-compliance.md
prompts/
  01-initialize-uadf.md
  02-plan-task.md
  03-implement-task.md
  04-write-tests.md
  05-review-changes.md
  06-debug-issue.md
  07-sync-documentation.md
  README.md
scripts/
  build_zip.py
  init_project.py
  stack_detector.py
  sync_adapters.py
  verify_framework.py
uadf/
  adapters/
  core/
  workflows/
.editorconfig
.gitignore
AGENTS.md
CLAUDE.md
LICENSE
README.md
README.old.md
uadf.config.json
```

## Getting Started

### Prerequisites

- Python 3.10+
- git
- Optional: OpenCode, Claude Code, Antigravity or Codex to consume adapters

### Installation

```bash
git clone https://github.com/mrtopr/AgentKit.git
cd AgentKit
```

### Run

```bash
py .\scripts\verify_framework.py                                      # verify the framework
py .\scripts\init_project.py --root "D:\path\to\project" --dry-run  # preview adoption
py .\scripts\init_project.py --root "D:\path\to\project" --git-init # adopt AgentKit
py scripts\sync_adapters.py                                           # sync tool adapters
```

## Usage

- After initializing a project, open it in your coding agent and paste `prompts/01-initialize-uadf.md`.
- Use `prompts/README.md` to walk through planning, implementation, testing, review, debugging and doc sync.
- Run `verify_framework.py` in the target project to confirm the install.

## Notes

- Also the framework used to initialize `Portfolios/Brayden Portfolio` and `Portfolios/Portfolio (UADF)`.
- On Windows use `py`; on Linux/macOS use `python3`.
- Original 6.6 KB README preserved as `README.old.md`; see `LICENSE` for license terms.

## Links

- **Repository:** [https://github.com/mrtopr/AgentKit](https://github.com/mrtopr/AgentKit.git)
- **Category:** Tools & Scripts
