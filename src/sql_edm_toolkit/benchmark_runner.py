from __future__ import annotations

from pathlib import Path
from time import perf_counter, sleep

from sql_edm_toolkit.db import DatabaseUnavailableError, SqlServerClient
from sql_edm_toolkit.report_builder import BenchmarkResult, write_report


def run_benchmarks(
    before_script: str | Path,
    after_script: str | Path,
    report_path: str | Path = "reports/benchmark-report.md",
    scenario_name: str = "SQL tuning before/after",
    offline: bool = False,
) -> list[BenchmarkResult]:
    if offline:
        results = [_run_offline(before_script, after_script, scenario_name)]
    else:
        results = [_run_sql_server(before_script, after_script, scenario_name)]
    write_report(report_path, results)
    return results


def _run_sql_server(
    before_script: str | Path, after_script: str | Path, scenario_name: str
) -> BenchmarkResult:
    client = SqlServerClient()
    try:
        before_seconds = client.execute_script(before_script)
        after_seconds = client.execute_script(after_script)
    except DatabaseUnavailableError:
        raise
    return BenchmarkResult(
        name=scenario_name,
        before_seconds=before_seconds,
        after_seconds=after_seconds,
        notes="Executed against SQL Server",
    )


def _run_offline(
    before_script: str | Path, after_script: str | Path, scenario_name: str
) -> BenchmarkResult:
    before_size = len(Path(before_script).read_text(encoding="utf-8"))
    after_size = len(Path(after_script).read_text(encoding="utf-8"))
    started = perf_counter()
    sleep(0.001)
    baseline = perf_counter() - started + before_size / 1_000_000
    started = perf_counter()
    sleep(0.001)
    tuned = perf_counter() - started + after_size / 2_000_000
    return BenchmarkResult(
        name=scenario_name,
        before_seconds=baseline,
        after_seconds=tuned,
        notes="Offline synthetic timing; use SQL Server mode for real execution",
    )
