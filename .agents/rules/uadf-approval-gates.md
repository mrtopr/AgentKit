---
description: Enforce UADF human-approval gates before destructive, security-sensitive, or production-impacting actions.
---

# Antigravity UADF Human Approval Gates

Per `uadf/core/governance.md`, pause and request explicit human approval before:

1. Destructive database or schema operations (`DROP`, `TRUNCATE`, broad `DELETE`, irreversible migrations).
2. Production deployments, cloud/infrastructure provisioning or deletion, DNS edits, or CI/CD secret changes.
3. Changes to authentication, authorization/RBAC, encryption, or security headers.
4. Introducing paid third-party APIs or major dependencies with security/licensing implications.
5. Force-pushing git history or deleting shared branches/directories.

Never commit `.env` files, API keys, or credentials.
