-- SQL Server on Azure VM readiness checks.
SELECT SERVERPROPERTY('Edition') AS edition,
       SERVERPROPERTY('ProductVersion') AS product_version,
       SERVERPROPERTY('IsHadrEnabled') AS is_hadr_enabled;

EXEC sp_configure;

SELECT name, physical_name, size * 8 / 1024 AS size_mb, growth, is_percent_growth
FROM sys.master_files
ORDER BY database_id, file_id;

SELECT servicename, startup_type_desc, status_desc, last_startup_time
FROM sys.dm_server_services;
