# Context & Knowledge Protocol

Agents MUST follow this protocol so project knowledge stays current and context-efficient.

## Before Planning or Coding
1. Read `AGENTS.md` and `docs/project-brief.md` to understand project scope, type, and stack.
2. Read only the Knowledge docs relevant to the task:
   - Feature work -> `docs/requirements.md`, `docs/architecture.md`
   - Data/schema work -> `docs/database.md`
   - Endpoint/integration work -> `docs/api-spec.md`
   - Operations/deployment -> `docs/runbook.md`
   - Auth/security/PII -> `docs/security-and-compliance.md`
3. Check `docs/adr/` for prior architectural decisions before proposing structural changes.

## During Implementation
- Follow the approved plan; if reality forces a material design deviation, pause and update the plan/ADR first.
- Keep `docs/` synchronized whenever schemas, endpoints, env vars, or architecture change.

## After Completing Work
- Record significant technical choices as a new ADR in `docs/adr/ADR-NNN-<slug>.md` using `docs/adr/ADR-000-template.md`.
- Update `docs/runbook.md` if new commands, environment variables, or setup steps were introduced.
