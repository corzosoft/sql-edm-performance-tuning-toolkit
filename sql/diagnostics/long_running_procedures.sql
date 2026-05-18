-- Procedure-level runtime from cached plans.
SELECT TOP (50)
    DB_NAME(database_id) AS database_name,
    OBJECT_SCHEMA_NAME(object_id, database_id) AS schema_name,
    OBJECT_NAME(object_id, database_id) AS procedure_name,
    execution_count,
    total_elapsed_time / 1000.0 AS total_elapsed_ms,
    (total_elapsed_time / NULLIF(execution_count, 0)) / 1000.0 AS avg_elapsed_ms,
    total_worker_time / 1000.0 AS total_cpu_ms,
    total_logical_reads
FROM sys.dm_exec_procedure_stats
WHERE database_id = DB_ID()
ORDER BY avg_elapsed_ms DESC;
