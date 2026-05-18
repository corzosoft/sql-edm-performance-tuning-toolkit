USE EdmPerfDemo;
GO

-- RBAR/cursor example for validation exception creation.
CREATE OR ALTER PROCEDURE perf.usp_BadValidatePrices
AS
BEGIN
    SET NOCOUNT ON;

    DECLARE @security_id VARCHAR(50);
    DECLARE price_cursor CURSOR FOR
        SELECT security_id FROM edm.Pricing WHERE price_date < DATEADD(day, -5, CONVERT(date, SYSUTCDATETIME()));

    OPEN price_cursor;
    FETCH NEXT FROM price_cursor INTO @security_id;

    WHILE @@FETCH_STATUS = 0
    BEGIN
        INSERT INTO edm.ValidationException (security_id, rule_code, severity, exception_message)
        VALUES (@security_id, 'STALE_PRICE', 'WARNING', 'Price is stale');

        FETCH NEXT FROM price_cursor INTO @security_id;
    END;

    CLOSE price_cursor;
    DEALLOCATE price_cursor;
END;
GO
