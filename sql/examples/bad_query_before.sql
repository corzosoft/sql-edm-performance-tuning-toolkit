USE EdmPerfDemo;
GO

-- Bad examples: non-sargable predicate, missing selective access pattern, and scalar function.
CREATE OR ALTER FUNCTION perf.ufnNormalizeSecurityId(@security_id VARCHAR(50))
RETURNS VARCHAR(50)
AS
BEGIN
    RETURN UPPER(LTRIM(RTRIM(@security_id)));
END;
GO

SELECT p.security_id, p.price_date, p.price
FROM edm.Pricing p
WHERE CONVERT(VARCHAR(10), p.price_date, 120) = '2026-05-18'
  AND perf.ufnNormalizeSecurityId(p.security_id) = 'SEC-000100';
GO

-- Unnecessary temp table example.
SELECT *
INTO #latest_prices
FROM edm.Pricing
WHERE price_date >= DATEADD(day, -30, '2026-05-18');

SELECT security_id, MAX(price_date) AS latest_price_date
FROM #latest_prices
GROUP BY security_id;
GO
