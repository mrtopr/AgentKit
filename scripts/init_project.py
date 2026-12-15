#!/usr/bin/env python3
"""Initialize or adopt UADF in a new or existing project directory."""

from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path

from stack_detector import detect_stack

FRAMEWORK_ROOT = Path(__file__).resolve().parent.parent

ALWAYS_COPY_PATHS = [
    "AGENTS.md",
    "uadf.config.json",
    "uadf/core",
    "uadf/workflows",
    "uadf/adapters",
    "docs",
    "prompts",
    "scripts/init_project.py",
    "scripts/verify_framework.py",
    "scripts/stack_detector.py",
    "scripts/sync_adapters.py",
]

AGENT_ADAPTER_PATHS = {
    "opencode": [".agents/skills", ".opencode"],
    "claude-code": ["CLAUDE.md", ".claude/skills"],
    "antigravity": [".agents/rules", ".agents/skills"],
    "codex": [".agents/skills"],
}


def _git_user_name(target: Path) -> str:
    try:
        res = subprocess.run(
            ["git", "config", "user.name"],
            cwd=str(target),
            capture_output=True,
            text=True,
            timeout=5,
        )
        name = res.stdout.strip()
        return name or "Maintainer"
    except (OSError, subprocess.SubprocessError):
        return "Maintainer"


def _gather_source_files(agents: set[str]) -> list[Path]:
    rel_paths: list[str] = list(ALWAYS_COPY_PATHS)
    for agent in sorted(agents):
        rel_paths.extend(AGENT_ADAPTER_PATHS.get(agent, []))

    collected: dict[Path, Path] = {}
    for rel_str in rel_paths:
        src = FRAMEWORK_ROOT / rel_str
        if src.is_file():
            collected[Path(rel_str)] = src
        elif src.is_dir():
            for file_path in sorted(src.rglob("*")):
                if file_path.is_file() and "__pycache__" not in file_path.parts:
                    collected[file_path.relative_to(FRAMEWORK_ROOT)] = file_path
    return sorted(collected.keys())


def _render_project_brief(template: str, project_name: str, owner: str, project_type: str, stack: dict) -> str:
    replacements = {
        "{{PROJECT_NAME}}": project_name,
        "{{PROJECT_TYPE}}": project_type,
        "{{OWNER}}": owner,
        "{{LANGUAGES}}": ", ".join(stack["languages"]),
        "{{FRAMEWORKS}}": ", ".join(stack["frameworks"]),
        "{{PACKAGE_MANAGER}}": stack["package_manager"],
        "{{TEST_COMMAND}}": stack["commands"]["test"],
        "{{LINT_COMMAND}}": stack["commands"]["lint"],
        "{{BUILD_COMMAND}}": stack["commands"]["build"],
    }
    output = template
    for key, value in replacements.items():
        output = output.replace(key, value)
    return output


def init_project(
    target_root: Path,
    project_name: str | None = None,
    project_type: str | None = None,
    owner: str | None = None,
    agents: set[str] | None = None,
    force: bool = False,
    dry_run: bool = False,
    git_init: bool = False,
) -> dict[str, int]:
    """Copy UADF files into ``target_root``, preserving existing files by default."""
    selected_agents = agents or set(AGENT_ADAPTER_PATHS.keys())
    if not dry_run:
        target_root.mkdir(parents=True, exist_ok=True)

    stack = detect_stack(target_root) if target_root.exists() else detect_stack(Path("."))
    resolved_name = project_name or target_root.name
    resolved_type = project_type or stack["project_type"]
    resolved_owner = owner or (_git_user_name(target_root) if target_root.exists() else "Maintainer")

    rel_files = _gather_source_files(selected_agents)
    stats = {"created": 0, "overwritten": 0, "skipped": 0}

    for rel in rel_files:
        src = FRAMEWORK_ROOT / rel
        dst = target_root / rel
        existed = dst.exists()

        if existed and not force:
            stats["skipped"] += 1
            if dry_run:
                print(f"[SKIP]      {rel.as_posix()}")
            continue

        action = "OVERWRITE" if existed else "CREATE"
        stats["overwritten" if existed else "created"] += 1
        if dry_run:
            print(f"[{action:9s}] {rel.as_posix()}")
            continue

        dst.parent.mkdir(parents=True, exist_ok=True)
        if rel.as_posix() == "docs/project-brief.md":
            content = _render_project_brief(
                src.read_text(encoding="utf-8"),
                resolved_name,
                resolved_owner,
                resolved_type,
                stack,
            )
            dst.write_text(content, encoding="utf-8")
        else:
            shutil.copy2(src, dst)

    # Create starter README.md only if target has none
    target_readme = target_root / "README.md"
    if not target_readme.exists():
        if dry_run:
            print("[CREATE   ] README.md (starter)")
        else:
            target_readme.write_text(
                f"# {resolved_name}\n\n"
                f"Initialized with **UADF (Universal Agentic Development Framework)**.\n\n"
                f"- Canonical Agent Instructions: [`AGENTS.md`](./AGENTS.md)\n"
                f"- Project Brief & Stack Profile: [`docs/project-brief.md`](./docs/project-brief.md)\n"
                f"- Knowledge Base: [`docs/README.md`](./docs/README.md)\n",
                encoding="utf-8",
            )
        stats["created"] += 1

    if git_init and not (target_root / ".git").exists():
        if dry_run:
            print("[GIT INIT ] .git")
        else:
            subprocess.run(["git", "init"], cwd=str(target_root), check=False)

    print(
        f"UADF init {'(dry-run) ' if dry_run else ''}complete for '{resolved_name}' "
        f"[{resolved_type}]: created={stats['created']}, "
        f"overwritten={stats['overwritten']}, skipped={stats['skipped']}"
    )
    return stats


def main() -> int:
    parser = argparse.ArgumentParser(description="Initialize a project with UADF.")
    parser.add_argument("--root", required=True, help="Target project directory path.")
    parser.add_argument("--project-name", help="Project display name (defaults to folder name).")
    parser.add_argument(
        "--project-type",
        choices=["web-app", "backend-system", "mobile-app", "desktop-app", "ai-ml-app", "api-service"],
        help="Override auto-detected project type.",
    )
    parser.add_argument("--owner", help="Maintainer name for docs/project-brief.md.")
    parser.add_argument(
        "--agents",
        default="all",
        help="Comma-separated adapters: opencode,claude-code,antigravity,codex or 'all'.",
    )
    parser.add_argument("--force", action="store_true", help="Overwrite existing files.")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without writing files.")
    parser.add_argument("--git-init", action="store_true", help="Run git init if target has no .git folder.")
    args = parser.parse_args()

    if args.agents.strip().lower() == "all":
        selected = set(AGENT_ADAPTER_PATHS.keys())
    else:
        selected = {a.strip().lower() for a in args.agents.split(",") if a.strip()}
        invalid = selected - set(AGENT_ADAPTER_PATHS.keys())
        if invalid:
            parser.error(f"Unknown agent(s): {', '.join(sorted(invalid))}")

    init_project(
        target_root=Path(args.root).resolve(),
        project_name=args.project_name,
        project_type=args.project_type,
        owner=args.owner,
        agents=selected,
        force=args.force,
        dry_run=args.dry_run,
        git_init=args.git_init,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
