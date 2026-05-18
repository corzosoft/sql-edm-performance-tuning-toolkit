# sql-edm-performance-tuning-toolkit

An open-source SQL Server performance tuning toolkit for **EDM-style batch data platforms**. It helps analyze technical debt, slow procedures, missing indexes, blocking, wait stats, batch SLA issues, and Azure migration readiness.

This project is generic and educational. It does **not** use proprietary vendor code, Markit EDM internals, or real banking data. All sample data is synthetic.

## Architecture

```mermaid
flowchart LR
    DemoData[Synthetic EDM-style data] --> SQL[SQL Server demo database]
    SQL --> Diagnostics[Diagnostic SQL scripts]
    SQL --> Examples[Bad and tuned SQL examples]
    Examples --> Benchmark[Python benchmark runner]
    Benchmark --> Report[Markdown or HTML report]
    Diagnostics --> Migration[Azure migration readiness]
```

## Local Setup

```powershell
cd sql-edm-performance-tuning-toolkit
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
pytest
ruff check .
docker compose up -d
```

SQL Server starts on `localhost,1433` with user `sa` and password `YourStrong!Passw0rd`.

Apply the SQL scripts in order:

```text
sql/001_create_demo_database.sql
sql/002_create_batch_tables.sql
sql/003_insert_sample_data.sql
```

## Python CLI

Generate synthetic CSV data:

```powershell
sql-edm-toolkit generate-test-data --output-dir generated-data --securities 1000 --price-days 10
```

Create an offline benchmark report:

```powershell
sql-edm-toolkit run-benchmark --offline --report reports/benchmark-report.md
```

Create a static SQL technical-debt scan:

```powershell
sql-edm-toolkit assess-technical-debt --sql-root sql --report reports/technical-debt-assessment.md
```

Run against SQL Server after installing `pyodbc` and the Microsoft ODBC Driver:

```powershell
python -m pip install -e ".[mssql]"
sql-edm-toolkit run-benchmark `
  --before sql/examples/bad_query_before.sql `
  --after sql/examples/tuned_query_after.sql `
  --report reports/sql-benchmark.html
```

## Diagnostic Scripts

| Script | Purpose |
| --- | --- |
| `wait_stats.sql` | Shows top SQL Server waits to identify CPU, IO, locking, or memory pressure. |
| `missing_indexes.sql` | Lists optimizer missing-index candidates for review. |
| `index_usage.sql` | Shows seeks, scans, lookups, and updates by index. |
| `blocking_sessions.sql` | Captures active blocking chains. |
| `deadlock_analysis_notes.sql` | Provides a practical deadlock investigation checklist. |
| `long_running_procedures.sql` | Finds slow cached stored procedures. |
| `query_store_top_queries.sql` | Uses Query Store to identify expensive queries. |
| `tempdb_pressure.sql` | Checks tempdb usage by allocation category and session. |
| `batch_sla_report.sql` | Reports batch jobs that are over or near SLA. |

## Bad SQL Patterns Included

- Missing index query.
- Scalar function performance issue.
- Cursor/RBAR validation example.
- Non-sargable predicate.
- Unnecessary temp table materialization.

Each has a tuned counterpart showing sargable predicates, set-based processing, and targeted indexing.

## Azure Modernization Use Case

For EDM-style modernization, this toolkit can support discovery and remediation before moving to Azure SQL Managed Instance or SQL Server on Azure VM. It gives an interviewer-friendly way to discuss:

- Batch critical path analysis.
- Query Store and wait-stat driven tuning.
- Index technical debt.
- SQL Agent, linked server, and cross-database dependency inventory.
- SLA breach reporting.
- Migration readiness evidence.

## Repository Layout

```text
sql/diagnostics/     Performance and operational diagnostic queries
sql/examples/        Bad and tuned SQL examples
sql/migration/       Azure migration readiness scripts
src/                 Python CLI, data generator, benchmark runner, report builder
tests/               pytest tests
docs/                Tuning, batch, migration, and interview guides
```
