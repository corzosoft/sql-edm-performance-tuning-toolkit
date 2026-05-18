-- Azure SQL Managed Instance readiness checks.
SELECT name, compatibility_level, recovery_model_desc, is_query_store_on
FROM sys.databases
WHERE database_id > 4;

SELECT name AS sql_agent_job_name, enabled
FROM msdb.dbo.sysjobs
ORDER BY name;

SELECT name AS linked_server_name, product, provider, data_source
FROM sys.servers
WHERE is_linked = 1;

SELECT OBJECT_SCHEMA_NAME(object_id) AS schema_name, OBJECT_NAME(object_id) AS object_name
FROM sys.sql_modules
WHERE definition LIKE '%xp_cmdshell%'
   OR definition LIKE '%OPENROWSET%'
   OR definition LIKE '%sp_OA%';
