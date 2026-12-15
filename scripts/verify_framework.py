#!/usr/bin/env python3
"""Verify UADF structural integrity, adapter parity, Python syntax, and hygiene."""

from __future__ import annotations

import argparse
import json
import py_compile
import re
from pathlib import Path

from sync_adapters import sync_skills

REQUIRED_CORE_FILES = [
    "AGENTS.md",
    "uadf.config.json",
    "uadf/core/principles.md",
    "uadf/core/governance.md",
    "uadf/core/coding-standards.md",
    "uadf/core/project-types.md",
    "uadf/core/context-protocol.md",
    "docs/README.md",
    "docs/project-brief.md",
    "docs/requirements.md",
    "docs/architecture.md",
    "docs/database.md",
    "docs/api-spec.md",
    "docs/runbook.md",
    "docs/security-and-compliance.md",
    "docs/adr/ADR-000-template.md",
    "uadf/workflows/README.md",
    "uadf/workflows/01-init-project.md",
    "uadf/workflows/02-plan-feature.md",
    "uadf/workflows/03-implement-feature.md",
    "uadf/workflows/04-test-and-verify.md",
    "uadf/workflows/05-review-and-harden.md",
    "uadf/workflows/06-bugfix-and-hotfix.md",
    "prompts/README.md",
    "prompts/01-initialize-uadf.md",
    "prompts/02-plan-task.md",
    "prompts/03-implement-task.md",
    "prompts/04-write-tests.md",
    "prompts/05-review-changes.md",
    "prompts/06-debug-issue.md",
    "prompts/07-sync-documentation.md",
    "uadf/adapters/compatibility-matrix.md",
    "scripts/init_project.py",
    "scripts/verify_framework.py",
    "scripts/stack_detector.py",
    "scripts/sync_adapters.py",
]

EXPECTED_SKILLS = [
    "project-bootstrap",
    "architecture-planning",
    "feature-implementation",
    "test-engineering",
    "code-review-audit",
    "debugging-and-rca",
    "release-and-docs",
]

CONFLICT_MARKERS = ("<<<<<<< ", ">>>>>>> ")


def _parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\s*\r?\n(.*?)\r?\n---", text, re.DOTALL)
    if not match:
        return {}
    block = match.group(1)
    fields: dict[str, str] = {}
    current_key: str | None = None
    for line in block.splitlines():
        key_match = re.match(r"^([a-zA-Z0-9_-]+):\s*(.*)$", line)
        if key_match:
            current_key = key_match.group(1)
            fields[current_key] = key_match.group(2).strip()
        elif current_key and line.startswith((" ", "\t")):
            fields[current_key] = (fields[current_key] + " " + line.strip()).strip()
    return fields


def verify(root: Path) -> tuple[bool, list[str]]:
    """Run all framework checks against ``root``."""
    errors: list[str] = []
    checks_passed: list[str] = []

    # 1. Required files
    missing = [rel for rel in REQUIRED_CORE_FILES if not (root / rel).is_file()]
    if missing:
        errors.append(f"Missing required files: {', '.join(missing)}")
    else:
        checks_passed.append(f"Required core files present ({len(REQUIRED_CORE_FILES)})")

    # 2. JSON configs
    json_targets = [root / "uadf.config.json"]
    opencode_cfg = root / ".opencode" / "opencode.json"
    if opencode_cfg.exists():
        json_targets.append(opencode_cfg)
    for jf in json_targets:
        try:
            json.loads(jf.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"Invalid JSON in {jf.relative_to(root)}: {exc}")
    if not any("Invalid JSON" in e for e in errors):
        checks_passed.append(f"JSON configuration valid ({len(json_targets)} file(s))")

    # 3. Skills & YAML frontmatter
    skills_dir = root / ".agents" / "skills"
    skill_errors = []
    for skill_name in EXPECTED_SKILLS:
        skill_md = skills_dir / skill_name / "SKILL.md"
        if not skill_md.is_file():
            skill_errors.append(f"Missing skill: {skill_name}")
            continue
        fm = _parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        if fm.get("name") != skill_name:
            skill_errors.append(f"{skill_name}: frontmatter 'name' must equal '{skill_name}'")
        if not fm.get("description") or fm.get("description") in {">-", "|"}:
            skill_errors.append(f"{skill_name}: frontmatter 'description' is empty")
    if skill_errors:
        errors.extend(skill_errors)
    else:
        checks_passed.append(f"Canonical skills & frontmatter valid ({len(EXPECTED_SKILLS)} skills)")

    # 4. Adapter sync parity (only when Claude Code adapter is present)
    if (root / "CLAUDE.md").exists() or (root / ".claude" / "skills").exists():
        in_sync, sync_msgs = sync_skills(root, check_only=True)
        if not in_sync:
            errors.extend(sync_msgs)
        else:
            checks_passed.append("Agent adapter parity verified (.claude/skills == .agents/skills)")

    # 5. Python script syntax check
    py_files = sorted((root / "scripts").glob("*.py"))
    py_errors = []
    for py_file in py_files:
        try:
            py_compile.compile(str(py_file), doraise=True)
        except py_compile.PyCompileError as exc:
            py_errors.append(f"Syntax error in {py_file.name}: {exc}")
    if py_errors:
        errors.extend(py_errors)
    else:
        checks_passed.append(f"Python scripts syntax valid ({len(py_files)} scripts)")

    # 6. Framework hygiene checks
    hygiene_errors = []
    if (root / ".env").exists():
        hygiene_errors.append("Security hygiene: '.env' file present in repository root")

    for md_file in root.rglob("*.md"):
        if ".git" in md_file.parts:
            continue
        content = md_file.read_text(encoding="utf-8", errors="ignore")
        if not content.strip():
            hygiene_errors.append(f"Empty markdown file: {md_file.relative_to(root)}")
        for marker in CONFLICT_MARKERS:
            if marker in content:
                hygiene_errors.append(f"Conflict marker in {md_file.relative_to(root)}")
    if hygiene_errors:
        errors.extend(hygiene_errors)
    else:
        checks_passed.append("Framework hygiene checks passed")

    for line in checks_passed:
        print(f"[PASS] {line}")
    for err in errors:
        print(f"[FAIL] {err}")

    return len(errors) == 0, errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify UADF framework integrity.")
    parser.add_argument(
        "--root",
        default=str(Path(__file__).resolve().parent.parent),
        help="Root directory of UADF repo or initialized project.",
    )
    args = parser.parse_args()

    ok, _ = verify(Path(args.root).resolve())
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
