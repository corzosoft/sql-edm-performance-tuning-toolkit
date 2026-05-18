# Interview Demo Script

## Opening

This is a generic open-source SQL Server tuning toolkit for EDM-style batch platforms. It does not contain proprietary vendor logic or real banking data.

## Demo Flow

1. Start SQL Server with Docker Compose.
2. Apply the SQL scripts in `sql/001` through `sql/003`.
3. Show `sql/examples/bad_query_before.sql` and the tuned version.
4. Run the offline benchmark report with the Python CLI.
5. Walk through diagnostics for waits, indexes, blocking, Query Store, tempdb, and SLA breaches.
6. Explain how the migration scripts support Azure SQL Managed Instance and SQL Server on Azure VM readiness.

## Talking Points

- Performance tuning begins with measurement, not assumptions.
- EDM batch windows are usually constrained by the critical path, not total SQL volume.
- Tuning must preserve reconciliation correctness and auditability.
- Azure migration readiness is both a SQL compatibility exercise and an operational maturity exercise.
