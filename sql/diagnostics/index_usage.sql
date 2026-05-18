-- Find unused or heavily scanned indexes.
SELECT
    OBJECT_SCHEMA_NAME(i.object_id) AS schema_name,
    OBJECT_NAME(i.object_id) AS table_name,
    i.name AS index_name,
    i.type_desc,
    COALESCE(s.user_seeks, 0) AS user_seeks,
    COALESCE(s.user_scans, 0) AS user_scans,
    COALESCE(s.user_lookups, 0) AS user_lookups,
    COALESCE(s.user_updates, 0) AS user_updates
FROM sys.indexes i
LEFT JOIN sys.dm_db_index_usage_stats s
    ON s.object_id = i.object_id
   AND s.index_id = i.index_id
   AND s.database_id = DB_ID()
WHERE i.object_id > 100
ORDER BY COALESCE(s.user_updates, 0) DESC, COALESCE(s.user_seeks, 0) ASC;
