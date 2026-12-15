# Adaptive Project Type Guidelines

UADF adapts its documentation, testing, and review focus based on the project type declared in `docs/project-brief.md` or detected by `scripts/stack_detector.py`.

## 1. Web Applications (`web-app`)
- **Focus:** Component boundaries, state management, routing, accessibility (a11y), Core Web Vitals, responsive layouts, and API client error states.
- **Docs Emphasis:** `architecture.md`, `api-spec.md`, UI state flows.
- **Verification:** Typecheck, lint, unit/component tests, production build, and browser/E2E checks where configured.

## 2. Backend Systems (`backend-system`)
- **Focus:** Domain boundaries, concurrency, idempotency, background jobs, observability (structured logging/metrics), and graceful shutdown.
- **Docs Emphasis:** `architecture.md`, `database.md`, `runbook.md`, `security-and-compliance.md`.
- **Verification:** Unit + integration tests, migration dry-runs, health-check and contract tests.

## 3. APIs & Microservices (`api-service`)
- **Focus:** Contract-first schemas (OpenAPI/JSON Schema/gRPC), versioning, pagination, rate limiting, auth scopes, and consistent error envelopes.
- **Docs Emphasis:** `api-spec.md`, `security-and-compliance.md`.
- **Verification:** Contract validation, authz negative tests, status code & payload schema tests.

## 4. Mobile Applications (`mobile-app`)
- **Focus:** Offline/flaky-network resilience, lifecycle/backgrounding, secure local storage, platform permissions, and bundle size/startup latency.
- **Docs Emphasis:** `architecture.md`, `runbook.md` (signing/build profiles).
- **Verification:** Static analysis, unit/widget tests, simulator/emulator build verification.

## 5. Desktop Software (`desktop-app`)
- **Focus:** Cross-platform filesystem paths, IPC boundaries (e.g., Electron/Tauri), auto-update integrity, OS permissions, and local persistence.
- **Docs Emphasis:** `architecture.md`, `security-and-compliance.md`, `runbook.md`.
- **Verification:** Unit tests, IPC boundary tests, packaging/build checks.

## 6. AI / ML Applications (`ai-ml-app`)
- **Focus:** Reproducibility, dataset/prompt versioning, evaluation benchmarks, latency/cost guardrails, hallucination/safety checks, and fallback behavior.
- **Docs Emphasis:** `requirements.md` (eval metrics), `architecture.md` (model/pipeline flow), `security-and-compliance.md` (PII & prompt injection).
- **Verification:** Deterministic unit tests, offline evaluation suite, schema validation for model outputs.
