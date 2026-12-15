#!/usr/bin/env python3
"""Build a clean distributable ZIP archive of UADF and verify archive integrity."""

from __future__ import annotations

import argparse
import zipfile
from pathlib import Path

EXCLUDED_DIRS = {".git", "__pycache__", ".pytest_cache", ".ruff_cache", "tmp", ".tmp", "node_modules"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo", ".zip"}


def build_zip(root: Path, output_path: Path) -> Path:
    """Create a ZIP archive at ``output_path`` containing ``root`` files."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with zipfile.ZipFile(output_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in sorted(root.rglob("*")):
            if not file_path.is_file():
                continue
            rel = file_path.relative_to(root)
            if any(part in EXCLUDED_DIRS for part in rel.parts):
                continue
            if file_path.suffix in EXCLUDED_SUFFIXES:
                continue
            zf.write(file_path, arcname=Path("universal-agentic-development-framework") / rel)
            count += 1

    with zipfile.ZipFile(output_path, "r") as zf:
        bad_member = zf.testzip()
        if bad_member is not None:
            raise RuntimeError(f"ZIP integrity check failed on {bad_member}")

    print(f"Built and verified {output_path} ({count} files)")
    return output_path


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Build UADF distributable ZIP archive.")
    parser.add_argument(
        "--output",
        default=str(repo_root / "dist" / "universal-agentic-development-framework.zip"),
        help="Output ZIP file path.",
    )
    args = parser.parse_args()
    build_zip(repo_root, Path(args.output).resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
