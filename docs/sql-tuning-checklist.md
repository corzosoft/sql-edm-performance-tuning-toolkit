# SQL Tuning Checklist

Use this checklist when reviewing slow EDM-style batch procedures.

- Confirm the slow step, input row count, output row count, and SLA target.
- Capture actual execution plan for the slow query or procedure.
- Check for missing indexes, key lookups, scans, spills, and bad cardinality estimates.
- Replace scalar UDFs, cursors, and RBAR loops with set-based operations where practical.
- Make predicates sargable by avoiding functions on indexed columns.
- Review temp table use, indexing, statistics, and memory grants.
- Check blocking chains and transaction duration.
- Review wait stats before and after the run.
- Validate that any index addition improves the workload, not only one query.
