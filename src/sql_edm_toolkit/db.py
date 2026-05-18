from __future__ import annotations

from pathlib import Path
from time import perf_counter
from typing import Any

from sql_edm_toolkit.config import Settings, load_settings


class DatabaseUnavailableError(RuntimeError):
    """Raised when optional SQL Server connectivity is unavailable."""


class SqlServerClient:
    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or load_settings()

    def connect(self) -> Any:
        try:
            import pyodbc
        except ImportError as exc:
            msg = "Install SQL support with: python -m pip install -e .[mssql]"
            raise DatabaseUnavailableError(msg) from exc
        return pyodbc.connect(self.settings.connection_string)

    def execute_script(self, path: str | Path) -> float:
        script = Path(path).read_text(encoding="utf-8")
        batches = [batch.strip() for batch in script.split("\nGO") if batch.strip()]
        started = perf_counter()
        with self.connect() as connection:
            cursor = connection.cursor()
            for batch in batches:
                cursor.execute(batch)
                while cursor.nextset():
                    pass
            connection.commit()
        return perf_counter() - started
