# API & Interface Specification

> Document HTTP endpoints, GraphQL/gRPC contracts, CLI commands, or SDK interfaces here.

## 1. Conventions
- **Base URL / Entrypoint:** `/api/v1` (or CLI / IPC / Library API)
- **Authentication:** Bearer JWT / Session / API Key / None
- **Error Envelope:**
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Human-readable explanation",
    "details": {}
  }
}
```

## 2. Endpoints / Contracts

### `GET /health`
- **Auth:** Public
- **Response `200`:**
```json
{ "status": "ok" }
```

## 3. Versioning & Breaking Changes
- Breaking changes require a version bump or deprecation window and explicit human approval.
