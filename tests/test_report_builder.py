from pathlib import Path

from sql_edm_toolkit.benchmark_runner import run_benchmarks
from sql_edm_toolkit.report_builder import (
    BenchmarkResult,
    build_html_report,
    build_markdown_report,
)


def test_markdown_report_includes_improvement() -> None:
    report = build_markdown_report([BenchmarkResult("test", 10.0, 4.0, "covered index")])

    assert "# Benchmark Report" in report
    assert "60.0%" in report
    assert "covered index" in report


def test_html_report_escapes_notes() -> None:
    report = build_html_report([BenchmarkResult("test", 10.0, 5.0, "<script>")])

    assert "&lt;script&gt;" in report
    assert "<table>" in report


def test_offline_benchmark_writes_report(tmp_path: Path) -> None:
    before = tmp_path / "before.sql"
    after = tmp_path / "after.sql"
    report = tmp_path / "report.md"
    before.write_text("SELECT * FROM edm.Pricing WHERE CONVERT(VARCHAR(10), price_date)=x", "utf-8")
    after.write_text("SELECT * FROM edm.Pricing WHERE price_date = x", "utf-8")

    results = run_benchmarks(before, after, report, offline=True)

    assert len(results) == 1
    assert report.exists()
    assert "Offline synthetic timing" in report.read_text("utf-8")
