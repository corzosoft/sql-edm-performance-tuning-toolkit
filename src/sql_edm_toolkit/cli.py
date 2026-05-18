from __future__ import annotations

import argparse

from sql_edm_toolkit.benchmark_runner import run_benchmarks
from sql_edm_toolkit.generate_test_data import generate_synthetic_data
from sql_edm_toolkit.technical_debt import build_debt_markdown, scan_sql_tree


def main() -> None:
    parser = argparse.ArgumentParser(prog="sql-edm-toolkit")
    subparsers = parser.add_subparsers(dest="command", required=True)

    data_parser = subparsers.add_parser("generate-test-data")
    data_parser.add_argument("--output-dir", default="generated-data")
    data_parser.add_argument("--securities", type=int, default=100)
    data_parser.add_argument("--price-days", type=int, default=5)

    bench_parser = subparsers.add_parser("run-benchmark")
    bench_parser.add_argument("--before", default="sql/examples/bad_query_before.sql")
    bench_parser.add_argument("--after", default="sql/examples/tuned_query_after.sql")
    bench_parser.add_argument("--report", default="reports/benchmark-report.md")
    bench_parser.add_argument("--offline", action="store_true")

    debt_parser = subparsers.add_parser("assess-technical-debt")
    debt_parser.add_argument("--sql-root", default="sql")
    debt_parser.add_argument("--report", default="reports/technical-debt-assessment.md")

    args = parser.parse_args()
    if args.command == "generate-test-data":
        summary = generate_synthetic_data(args.output_dir, args.securities, args.price_days)
        print(
            f"Generated {summary.securities} securities, {summary.prices} prices, "
            f"{summary.batch_jobs} batch jobs, {summary.exceptions} exceptions in "
            f"{summary.output_dir}"
        )
        return

    if args.command == "run-benchmark":
        results = run_benchmarks(args.before, args.after, args.report, offline=args.offline)
        print(f"Wrote {args.report} with {len(results)} benchmark result(s)")
        return

    findings = scan_sql_tree(args.sql_root)
    report = build_debt_markdown(findings)
    from pathlib import Path

    output = Path(args.report)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(report, encoding="utf-8")
    print(f"Wrote {args.report} with {len(findings)} finding(s)")


if __name__ == "__main__":
    main()
