# Project Knowledge Base (`docs/`)

This directory is **Layer 2 (Knowledge)** of UADF. All project specifications, architecture decisions, schemas, and operational procedures live here in Markdown.

## Document Map

| Document | Purpose | Update Trigger |
| --- | --- | --- |
| [project-brief.md](./project-brief.md) | Vision, scope, project type, and detected tech stack | Project init or major scope pivot |
| [requirements.md](./requirements.md) | Functional & non-functional requirements and acceptance criteria | New features or scope changes |
| [architecture.md](./architecture.md) | System components, data flow, and boundaries | Structural or dependency changes |
| [database.md](./database.md) | Entities, relationships, indexes, migrations, retention | Any schema or storage change |
| [api-spec.md](./api-spec.md) | Endpoints, events, auth, request/response contracts | Any API or contract change |
| [runbook.md](./runbook.md) | Local setup, env vars, test/build/deploy commands | Command, env, or infra changes |
| [security-and-compliance.md](./security-and-compliance.md) | Threat model, authz, secrets, and compliance checks | Auth, PII, or security changes |
| [adr/ADR-000-template.md](./adr/ADR-000-template.md) | Architecture Decision Record template | Major technical decisions |
