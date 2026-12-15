# UADF Coding Standards

These standards apply across all tech stacks supported by UADF.

## 1. Architecture & Modularity
- Keep modules cohesive and single-purpose; avoid god files and deeply nested conditionals.
- Extract shared helpers instead of duplicating non-trivial logic across files.
- Prefer explicit interfaces, schemas, and types at module and API boundaries.

## 2. Error Handling & Reliability
- Validate external inputs (HTTP payloads, CLI flags, env vars, file inputs) at boundaries.
- Fail loudly with actionable, structured error messages; never swallow exceptions silently.
- Preserve backwards compatibility for public APIs and schemas unless a breaking change is planned and approved.

## 3. Security Baseline
- Parameterize all database queries; never interpolate untrusted input into SQL, shell commands, or HTML.
- Enforce authentication and authorization checks server-side on every protected endpoint/action.
- Pin or lock dependencies using the ecosystem's standard lockfile (`package-lock.json`, `uv.lock`, `poetry.lock`, `Cargo.lock`, `go.sum`).

## 4. Testing Expectations
- Every new feature or bug fix requires automated tests covering happy paths, edge cases, and failure modes.
- Keep unit tests fast and deterministic; mock external network/payment boundaries appropriately.
- Never weaken or skip failing assertions just to make a test suite pass.

## 5. Verification Honesty
- Only state file paths, symbol names, and command outputs directly observed in the current workspace.
- Only report tests, builds, or linters as passing if executed **after** the final edit.
