USE EdmPerfDemo;
GO

CREATE TABLE edm.BatchJob (
    batch_id BIGINT IDENTITY(1,1) PRIMARY KEY,
    job_name SYSNAME NOT NULL,
    status VARCHAR(30) NOT NULL,
    started_ts DATETIME2 NOT NULL,
    completed_ts DATETIME2 NULL,
    sla_minutes INT NOT NULL,
    records_in INT NOT NULL DEFAULT 0,
    records_out INT NOT NULL DEFAULT 0
);
GO

CREATE TABLE edm.SourceFeedStatus (
    feed_id BIGINT IDENTITY(1,1) PRIMARY KEY,
    source_system VARCHAR(50) NOT NULL,
    feed_name VARCHAR(100) NOT NULL,
    business_date DATE NOT NULL,
    status VARCHAR(30) NOT NULL,
    received_ts DATETIME2 NULL,
    row_count INT NOT NULL DEFAULT 0
);
GO

CREATE TABLE stage.SecurityStaging (
    staging_id BIGINT IDENTITY(1,1) PRIMARY KEY,
    source_system VARCHAR(50) NOT NULL,
    security_id VARCHAR(50) NOT NULL,
    isin VARCHAR(12) NULL,
    issuer_id VARCHAR(50) NULL,
    currency CHAR(3) NULL,
    security_name NVARCHAR(200) NULL,
    load_ts DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME()
);
GO

CREATE TABLE edm.SecurityMaster (
    security_id VARCHAR(50) NOT NULL PRIMARY KEY,
    isin VARCHAR(12) NOT NULL,
    issuer_id VARCHAR(50) NOT NULL,
    currency CHAR(3) NOT NULL,
    asset_class VARCHAR(50) NOT NULL,
    security_name NVARCHAR(200) NOT NULL,
    updated_ts DATETIME2 NOT NULL
);
GO

CREATE TABLE edm.Pricing (
    pricing_id BIGINT IDENTITY(1,1) PRIMARY KEY,
    security_id VARCHAR(50) NOT NULL,
    price_date DATE NOT NULL,
    price DECIMAL(19,6) NOT NULL,
    currency CHAR(3) NOT NULL,
    source_system VARCHAR(50) NOT NULL,
    load_ts DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME()
);
GO

CREATE TABLE edm.ValidationException (
    exception_id BIGINT IDENTITY(1,1) PRIMARY KEY,
    batch_id BIGINT NULL,
    security_id VARCHAR(50) NULL,
    rule_code VARCHAR(100) NOT NULL,
    severity VARCHAR(20) NOT NULL,
    exception_message NVARCHAR(1000) NOT NULL,
    created_ts DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME()
);
GO

CREATE INDEX IX_Pricing_SecurityDate ON edm.Pricing(security_id, price_date) INCLUDE (price, currency);
CREATE INDEX IX_BatchJob_StatusStarted ON edm.BatchJob(status, started_ts) INCLUDE (completed_ts, sla_minutes);
GO
