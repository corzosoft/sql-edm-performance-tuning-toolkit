USE EdmPerfDemo;
GO

-- Set-based validation procedure.
CREATE OR ALTER PROCEDURE perf.usp_TunedValidatePrices
AS
BEGIN
    SET NOCOUNT ON;

    INSERT INTO edm.ValidationException (security_id, rule_code, severity, exception_message)
    SELECT p.security_id, 'STALE_PRICE', 'WARNING', 'Price is stale'
    FROM edm.Pricing p
    WHERE p.price_date < DATEADD(day, -5, CONVERT(date, SYSUTCDATETIME()))
      AND NOT EXISTS (
          SELECT 1
          FROM edm.ValidationException e
          WHERE e.security_id = p.security_id
            AND e.rule_code = 'STALE_PRICE'
      );
END;
GO
