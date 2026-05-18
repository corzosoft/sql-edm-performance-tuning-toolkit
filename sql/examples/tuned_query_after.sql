USE EdmPerfDemo;
GO

-- Tuned examples: sargable predicate, direct key comparison, and covering index.
IF NOT EXISTS (
    SELECT 1 FROM sys.indexes
    WHERE object_id = OBJECT_ID('edm.Pricing') AND name = 'IX_Pricing_DateSecurity'
)
BEGIN
    CREATE INDEX IX_Pricing_DateSecurity ON edm.Pricing(price_date, security_id)
    INCLUDE (price, currency, source_system);
END;
GO

SELECT p.security_id, p.price_date, p.price
FROM edm.Pricing p
WHERE p.price_date = '2026-05-18'
  AND p.security_id = 'SEC-000100';
GO

SELECT security_id, MAX(price_date) AS latest_price_date
FROM edm.Pricing
WHERE price_date >= DATEADD(day, -30, CONVERT(date, '2026-05-18'))
GROUP BY security_id;
GO
