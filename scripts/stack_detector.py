#!/usr/bin/env python3
"""Detect tech stack, project type, and baseline commands for a target repository."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def _read_json(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def _read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def detect_stack(root: Path) -> dict[str, Any]:
    """Inspect manifests in ``root`` and infer languages, frameworks, and commands."""
    languages: list[str] = []
    frameworks: list[str] = []
    package_managers: list[str] = []
    test_cmd = "N/A"
    lint_cmd = "N/A"
    build_cmd = "N/A"
    project_type = "backend-system"

    pkg_json_path = root / "package.json"
    if pkg_json_path.exists():
        pkg = _read_json(pkg_json_path)
        deps = {}
        for section in ("dependencies", "devDependencies", "peerDependencies"):
            block = pkg.get(section)
            if isinstance(block, dict):
                deps.update(block)

        if (root / "tsconfig.json").exists() or "typescript" in deps:
            languages.append("TypeScript")
        else:
            languages.append("JavaScript")

        if (root / "pnpm-lock.yaml").exists():
            pm = "pnpm"
        elif (root / "yarn.lock").exists():
            pm = "yarn"
        elif (root / "bun.lockb").exists() or (root / "bun.lock").exists():
            pm = "bun"
        else:
            pm = "npm"
        package_managers.append(pm)

        def run_script(name: str) -> str:
            return f"{pm} {name}" if pm in {"yarn", "pnpm", "bun"} else f"{pm} run {name}"

        scripts = pkg.get("scripts") if isinstance(pkg.get("scripts"), dict) else {}
        if "test" in scripts:
            test_cmd = f"{pm} test"
        if "lint" in scripts:
            lint_cmd = run_script("lint")
        elif "typecheck" in scripts:
            lint_cmd = run_script("typecheck")
        if "build" in scripts:
            build_cmd = run_script("build")

        js_frameworks = [
            ("next", "Next.js", "web-app"),
            ("react", "React", "web-app"),
            ("vue", "Vue", "web-app"),
            ("svelte", "Svelte", "web-app"),
            ("@angular/core", "Angular", "web-app"),
            ("vite", "Vite", "web-app"),
            ("react-native", "React Native", "mobile-app"),
            ("expo", "Expo", "mobile-app"),
            ("electron", "Electron", "desktop-app"),
            ("@tauri-apps/api", "Tauri", "desktop-app"),
            ("@nestjs/core", "NestJS", "api-service"),
            ("express", "Express", "api-service"),
            ("fastify", "Fastify", "api-service"),
            ("hono", "Hono", "api-service"),
        ]
        for dep_name, label, inferred_type in js_frameworks:
            if dep_name in deps:
                frameworks.append(label)
                project_type = inferred_type

    pyproject_path = root / "pyproject.toml"
    reqs_path = root / "requirements.txt"
    if pyproject_path.exists() or reqs_path.exists() or (root / "setup.py").exists():
        if "Python" not in languages:
            languages.append("Python")

        py_text = (_read_text(pyproject_path) + "\n" + _read_text(reqs_path)).lower()
        if (root / "uv.lock").exists():
            package_managers.append("uv")
            py_runner = "uv run "
        elif (root / "poetry.lock").exists():
            package_managers.append("poetry")
            py_runner = "poetry run "
        else:
            package_managers.append("pip")
            py_runner = ""

        if test_cmd == "N/A":
            if "pytest" in py_text or (root / "tests").is_dir():
                test_cmd = f"{py_runner}pytest".strip()
            else:
                test_cmd = "python -m unittest"
        if lint_cmd == "N/A":
            if "ruff" in py_text:
                lint_cmd = f"{py_runner}ruff check .".strip()
            elif "flake8" in py_text:
                lint_cmd = f"{py_runner}flake8".strip()

        py_frameworks = [
            ("fastapi", "FastAPI", "api-service"),
            ("django", "Django", "web-app"),
            ("flask", "Flask", "api-service"),
            ("streamlit", "Streamlit", "ai-ml-app"),
            ("torch", "PyTorch", "ai-ml-app"),
            ("tensorflow", "TensorFlow", "ai-ml-app"),
            ("transformers", "Transformers", "ai-ml-app"),
            ("langchain", "LangChain", "ai-ml-app"),
        ]
        for marker, label, inferred_type in py_frameworks:
            if marker in py_text:
                frameworks.append(label)
                if not pkg_json_path.exists():
                    project_type = inferred_type

    if (root / "go.mod").exists():
        languages.append("Go")
        package_managers.append("go")
        if test_cmd == "N/A":
            test_cmd = "go test ./..."
        if build_cmd == "N/A":
            build_cmd = "go build ./..."

    if (root / "Cargo.toml").exists():
        languages.append("Rust")
        package_managers.append("cargo")
        if test_cmd == "N/A":
            test_cmd = "cargo test"
        if lint_cmd == "N/A":
            lint_cmd = "cargo clippy"
        if build_cmd == "N/A":
            build_cmd = "cargo build"
        if "tauri" in _read_text(root / "Cargo.toml").lower():
            frameworks.append("Tauri")
            project_type = "desktop-app"

    if (root / "pubspec.yaml").exists():
        languages.append("Dart")
        frameworks.append("Flutter")
        package_managers.append("flutter")
        project_type = "mobile-app"
        if test_cmd == "N/A":
            test_cmd = "flutter test"
        if lint_cmd == "N/A":
            lint_cmd = "flutter analyze"

    if not languages:
        languages.append("Unknown (run bootstrap to configure)")
        project_type = "web-app"

    return {
        "project_type": project_type,
        "languages": languages,
        "frameworks": frameworks or ["None detected"],
        "package_manager": ", ".join(package_managers) if package_managers else "N/A",
        "commands": {
            "test": test_cmd,
            "lint": lint_cmd,
            "build": build_cmd,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Detect tech stack for a repository.")
    parser.add_argument("--root", default=".", help="Path to target repository root.")
    parser.add_argument("--json", action="store_true", help="Output JSON.")
    args = parser.parse_args()

    result = detect_stack(Path(args.root).resolve())
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Project Type   : {result['project_type']}")
        print(f"Languages      : {', '.join(result['languages'])}")
        print(f"Frameworks     : {', '.join(result['frameworks'])}")
        print(f"Package Manager: {result['package_manager']}")
        print(f"Test Command   : {result['commands']['test']}")
        print(f"Lint Command   : {result['commands']['lint']}")
        print(f"Build Command  : {result['commands']['build']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
