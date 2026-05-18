# Contributing

This repository is a generic SQL Server tuning toolkit for EDM-style batch platforms.

Guidelines:

- Use synthetic data only.
- Do not add proprietary platform internals or customer SQL.
- Keep diagnostic SQL annotated and safe to read before execution.
- Add tests for Python report, benchmark, or analysis behavior.
- Prefer evidence-based tuning examples over broad claims.

Before opening a pull request:

```powershell
python -m pytest
python -m ruff check .
```
