# System Architecture

## 1. Context Diagram

```text
[Client / User] ---> [Application / API] ---> [Database / External Services]
```

## 2. Component Breakdown
| Component | Responsibility | Tech / Module Path |
| --- | --- | --- |
| Entry / UI | User interaction or request routing | `src/...` |
| Domain / Core | Business logic and validation | `src/...` |
| Data / Adapters | Persistence and external integrations | `src/...` |

## 3. Key Data Flows
1. Describe primary request/execution flow end-to-end.

## 4. External Dependencies
- List third-party APIs, queues, storage, and auth providers.

## 5. Architecture Decision Records
- Link to ADRs in `docs/adr/`.
