USE EdmPerfDemo;
GO

INSERT INTO edm.BatchJob (job_name, status, started_ts, completed_ts, sla_minutes, records_in, records_out)
VALUES
('security_ingest', 'SUCCEEDED', '2026-05-18T01:00:00', '2026-05-18T01:12:00', 30, 10000, 9988),
('price_ingest', 'SLA_BREACH', '2026-05-18T01:15:00', '2026-05-18T02:05:00', 30, 50000, 49990),
('validation', 'SUCCEEDED', '2026-05-18T02:05:00', '2026-05-18T02:22:00', 30, 59978, 59900),
('golden_source_publish', 'SLA_BREACH', '2026-05-18T02:25:00', '2026-05-18T03:30:00', 45, 59900, 59900);
GO

INSERT INTO edm.SourceFeedStatus (source_system, feed_name, business_date, status, received_ts, row_count)
VALUES
('SYNTH_VENDOR_A', 'securities', '2026-05-18', 'RECEIVED', '2026-05-18T00:45:00', 5000),
('SYNTH_VENDOR_B', 'securities', '2026-05-18', 'RECEIVED', '2026-05-18T00:50:00', 5000),
('SYNTH_VENDOR_A', 'prices', '2026-05-18', 'RECEIVED', '2026-05-18T01:05:00', 25000),
('SYNTH_VENDOR_B', 'prices', '2026-05-18', 'LATE', '2026-05-18T01:40:00', 25000);
GO

WITH n AS (
    SELECT TOP (1000) ROW_NUMBER() OVER (ORDER BY (SELECT NULL)) AS rn
    FROM sys.all_objects a CROSS JOIN sys.all_objects b
)
INSERT INTO edm.SecurityMaster (security_id, isin, issuer_id, currency, asset_class, security_name, updated_ts)
SELECT
    CONCAT('SEC-', FORMAT(rn, '000000')),
    CONCAT('US', FORMAT(rn, '0000000000')),
    CONCAT('ISS-', FORMAT((rn % 50) + 1, '0000')),
    CASE rn % 5 WHEN 0 THEN 'USD' WHEN 1 THEN 'CAD' WHEN 2 THEN 'EUR' WHEN 3 THEN 'GBP' ELSE 'JPY' END,
    CASE rn % 3 WHEN 0 THEN 'EQUITY' ELSE 'BOND' END,
    CONCAT('Synthetic Security ', FORMAT(rn, '000000')),
    SYSUTCDATETIME()
FROM n;
GO

INSERT INTO edm.Pricing (security_id, price_date, price, currency, source_system)
SELECT
    s.security_id,
    DATEADD(day, -d.day_offset, CONVERT(date, '2026-05-18')),
    CAST(80 + (ABS(CHECKSUM(NEWID())) % 5000) / 100.0 AS DECIMAL(19,6)),
    s.currency,
    CASE d.day_offset % 2 WHEN 0 THEN 'SYNTH_VENDOR_A' ELSE 'SYNTH_VENDOR_B' END
FROM edm.SecurityMaster s
CROSS JOIN (VALUES (0), (1), (2), (3), (4)) d(day_offset);
GO

INSERT INTO edm.ValidationException (batch_id, security_id, rule_code, severity, exception_message)
VALUES
(2, 'SEC-000101', 'STALE_PRICE', 'WARNING', 'Price older than freshness threshold'),
(2, 'SEC-000202', 'MISSING_ISIN', 'ERROR', 'Security is missing ISIN'),
(3, 'SEC-000303', 'INVALID_CURRENCY', 'ERROR', 'Currency not found in reference list');
GO
