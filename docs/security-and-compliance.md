# Security & Compliance Checklist

## 1. Threat Model & Trust Boundaries
- Identify untrusted inputs (user forms, API payloads, uploaded files, LLM outputs, webhooks).

## 2. Authentication & Authorization
- Verify authn mechanism and server-side RBAC/ownership checks on all sensitive actions.

## 3. Secrets & Data Protection
- Confirm no secrets are committed in git history or config files.
- Document PII fields, encryption in transit/at rest, and log redaction rules.

## 4. Dependency & Supply-Chain Hygiene
- Keep lockfiles committed and run ecosystem audit tools before releases.
