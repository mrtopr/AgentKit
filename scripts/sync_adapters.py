#!/usr/bin/env python3
"""Synchronize canonical .agents/skills/ into agent-specific adapter directories."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


def collect_files(base: Path) -> dict[Path, bytes]:
    """Return a map of relative path -> file bytes under ``base``."""
    if not base.exists():
        return {}
    return {
        path.relative_to(base): path.read_bytes()
        for path in sorted(base.rglob("*"))
        if path.is_file()
    }


def sync_skills(root: Path, check_only: bool = False) -> tuple[bool, list[str]]:
    """Mirror .agents/skills/ to .claude/skills/. Returns (is_in_sync, messages)."""
    canonical = root / ".agents" / "skills"
    claude_skills = root / ".claude" / "skills"
    messages: list[str] = []

    if not canonical.is_dir():
        return False, [f"Missing canonical skills directory: {canonical}"]

    src_files = collect_files(canonical)
    dst_files = collect_files(claude_skills)

    if src_files == dst_files:
        return True, ["OK: .claude/skills/ matches .agents/skills/."]

    missing = sorted(set(src_files) - set(dst_files))
    extra = sorted(set(dst_files) - set(src_files))
    changed = sorted(k for k in set(src_files) & set(dst_files) if src_files[k] != dst_files[k])

    for rel in missing:
        messages.append(f"Missing in .claude/skills/: {rel.as_posix()}")
    for rel in changed:
        messages.append(f"Out of sync in .claude/skills/: {rel.as_posix()}")
    for rel in extra:
        messages.append(f"Extra file in .claude/skills/: {rel.as_posix()}")

    if check_only:
        return False, messages

    if claude_skills.exists():
        shutil.rmtree(claude_skills)
    shutil.copytree(canonical, claude_skills)
    messages.append(f"Synced {len(src_files)} file(s) from .agents/skills/ to .claude/skills/.")
    return True, messages


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync UADF canonical skills to agent adapters.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent), help="Repository root.")
    parser.add_argument("--check", action="store_true", help="Check parity without modifying files.")
    args = parser.parse_args()

    ok, messages = sync_skills(Path(args.root).resolve(), check_only=args.check)
    for msg in messages:
        print(msg)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
