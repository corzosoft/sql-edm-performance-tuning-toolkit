# EDM Batch Performance Guide

EDM-style platforms often process large inbound files, validate records, reconcile master data, and publish downstream extracts inside strict batch windows.

## Common Bottlenecks

- Staging tables with no load-date or business-key indexes.
- Validation stored procedures that loop row by row.
- Scalar functions in predicates or select lists.
- Wide `MERGE` operations without supporting indexes.
- Tempdb pressure from large sorts and repeated temp table materialization.
- Blocking between ingestion, validation, and publish steps.

## Practical Approach

1. Measure the batch timeline and identify the critical path.
2. Use Query Store and procedure stats to find the real top consumers.
3. Tune one bottleneck at a time and keep before/after timings.
4. Build regression checks around record counts and exception counts.
5. Reassess SLA margin after each change.
