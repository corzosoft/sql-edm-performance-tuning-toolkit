-- EDM-style batch SLA breach report.
SELECT
    job_name,
    status,
    started_ts,
    completed_ts,
    DATEDIFF(minute, started_ts, completed_ts) AS actual_minutes,
    sla_minutes,
    DATEDIFF(minute, started_ts, completed_ts) - sla_minutes AS minutes_over_sla,
    records_in,
    records_out
FROM edm.BatchJob
WHERE completed_ts IS NOT NULL
ORDER BY minutes_over_sla DESC, started_ts DESC;
