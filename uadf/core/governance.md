# UADF Governance & Human Approval Policy

## Automation Boundary
UADF operates in **semi-automated** mode. Agents may read files, analyze code, run non-destructive local tests, and edit scoped project files, but MUST pause for explicit human approval before critical actions.

## Critical Actions Requiring Explicit Human Approval

| Category | Examples Requiring Approval |
| --- | --- |
| **Data & Schema** | `DROP TABLE/DATABASE`, `TRUNCATE`, broad `DELETE`, irreversible schema migrations, seeding/modifying production databases |
| **Infrastructure & Deploy** | Production deployments, Terraform/cloud resource creation or deletion, DNS changes, CI/CD secret or permission edits |
| **Security & Auth** | Modifying authentication flows, authorization/RBAC rules, encryption keys, CORS/CSP policies, or secret storage |
| **Dependencies & External APIs** | Adding paid third-party services, introducing dependencies with restrictive/incompatible licenses, or changing external webhook endpoints |
| **Repository History** | `git push --force`, rewriting shared git history, deleting release tags or remote branches |
| **Bulk Deletion** | Deleting directories, archiving modules, or removing user-created documentation/assets outside the active task |

## Escalation Protocol
When an agent encounters a critical action or ambiguous requirement:
1. **Stop** before executing the critical step.
2. **Summarize** the exact action, affected files/resources, potential impact, and rollback plan.
3. **Wait** for explicit user confirmation before proceeding.

## Secret & Credential Hygiene
- Never commit `.env` files, API keys, tokens, private keys, or credentials to version control.
- Use `.env.example` with placeholder keys to document required environment variables.
- Redact sensitive tokens from logs, artifacts, and bug reports.
