-- Database inventory for technical debt and migration planning.
SELECT
    d.name,
    d.compatibility_level,
    d.collation_name,
    d.recovery_model_desc,
    d.page_verify_option_desc,
    SUM(mf.size) * 8 / 1024 AS size_mb
FROM sys.databases d
JOIN sys.master_files mf ON mf.database_id = d.database_id
GROUP BY d.name, d.compatibility_level, d.collation_name, d.recovery_model_desc, d.page_verify_option_desc
ORDER BY size_mb DESC;

SELECT
    DB_NAME(database_id) AS database_name,
    OBJECT_SCHEMA_NAME(object_id, database_id) AS schema_name,
    OBJECT_NAME(object_id, database_id) AS object_name,
    cached_time,
    last_execution_time,
    execution_count
FROM sys.dm_exec_procedure_stats
ORDER BY last_execution_time DESC;
