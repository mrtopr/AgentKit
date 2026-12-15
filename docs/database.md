# Database & Persistence Design

> If this project has no persistent database, document local/file/cache storage or mark as N/A.

## 1. Storage Engine(s)
- **Primary Store:** e.g., PostgreSQL / SQLite / MongoDB / Local Files
- **Cache / Queue:** e.g., Redis / In-memory / N/A

## 2. Schema / Entities

### Entity: `example_records`
| Column / Field | Type | Constraints | Notes |
| --- | --- | --- | --- |
| `id` | UUID / TEXT | PRIMARY KEY | Unique identifier |
| `created_at` | TIMESTAMP | NOT NULL | UTC creation time |

## 3. Indexes & Query Patterns
- Document critical queries and supporting indexes.

## 4. Migrations & Retention Policy
- Migration tool and command (requires human approval for destructive changes).
- Backup and retention schedule.
