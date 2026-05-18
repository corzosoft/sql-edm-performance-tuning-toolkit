-- Current blocking chains.
SELECT
    blocked.session_id AS blocked_session_id,
    blocked.blocking_session_id,
    blocked.wait_type,
    blocked.wait_time,
    DB_NAME(blocked.database_id) AS database_name,
    blocked.command,
    blocked.status,
    blocked_sql.text AS blocked_sql_text,
    blocker_sql.text AS blocker_sql_text
FROM sys.dm_exec_requests blocked
OUTER APPLY sys.dm_exec_sql_text(blocked.sql_handle) blocked_sql
LEFT JOIN sys.dm_exec_requests blocker ON blocker.session_id = blocked.blocking_session_id
OUTER APPLY sys.dm_exec_sql_text(blocker.sql_handle) blocker_sql
WHERE blocked.blocking_session_id <> 0
ORDER BY blocked.wait_time DESC;
