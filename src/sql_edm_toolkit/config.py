from __future__ import annotations

from dataclasses import dataclass
from os import getenv


@dataclass(frozen=True)
class Settings:
    sql_server: str = "localhost,1433"
    sql_database: str = "EdmPerfDemo"
    sql_user: str = "sa"
    sql_password: str = "YourStrong!Passw0rd"
    sql_driver: str = "ODBC Driver 18 for SQL Server"

    @property
    def connection_string(self) -> str:
        return (
            f"DRIVER={{{self.sql_driver}}};"
            f"SERVER={self.sql_server};DATABASE={self.sql_database};"
            f"UID={self.sql_user};PWD={self.sql_password};"
            "Encrypt=yes;TrustServerCertificate=yes"
        )


def load_settings() -> Settings:
    return Settings(
        sql_server=getenv("EDM_SQL_SERVER", Settings.sql_server),
        sql_database=getenv("EDM_SQL_DATABASE", Settings.sql_database),
        sql_user=getenv("EDM_SQL_USER", Settings.sql_user),
        sql_password=getenv("EDM_SQL_PASSWORD", Settings.sql_password),
        sql_driver=getenv("EDM_SQL_DRIVER", Settings.sql_driver),
    )
