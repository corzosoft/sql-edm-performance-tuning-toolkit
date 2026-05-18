# Azure Migration Readiness

This toolkit helps prepare a SQL Server-backed EDM-style platform for Azure modernization.

## Azure SQL Managed Instance

- Inventory SQL Agent jobs and schedules.
- Review linked servers and cross-database dependencies.
- Identify unsupported or risky features such as `xp_cmdshell`, OLE automation, and ad hoc distributed queries.
- Enable and review Query Store.
- Test compatibility level changes.

## SQL Server on Azure VM

- Review CPU, memory, storage latency, tempdb layout, and backup strategy.
- Validate high availability requirements.
- Keep SQL Agent patterns where MI migration is not suitable.
- Use Azure Monitor and SQL Insights for operational visibility.

## Migration Evidence

Strong migration readiness evidence includes batch duration history, top waits, top queries, index debt, job inventory, linked server inventory, and remediation plans.
