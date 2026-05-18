from __future__ import annotations

from dataclasses import dataclass
from html import escape
from pathlib import Path


@dataclass(frozen=True)
class BenchmarkResult:
    name: str
    before_seconds: float
    after_seconds: float
    notes: str = ""

    @property
    def improvement_percent(self) -> float:
        if self.before_seconds <= 0:
            return 0.0
        return ((self.before_seconds - self.after_seconds) / self.before_seconds) * 100


def build_markdown_report(results: list[BenchmarkResult], title: str = "Benchmark Report") -> str:
    lines = [
        f"# {title}",
        "",
        "| Scenario | Before (s) | After (s) | Improvement | Notes |",
        "| --- | ---: | ---: | ---: | --- |",
    ]
    for result in results:
        lines.append(
            f"| {result.name} | {result.before_seconds:.4f} | {result.after_seconds:.4f} | "
            f"{result.improvement_percent:.1f}% | {result.notes} |"
        )
    return "\n".join(lines) + "\n"


def build_html_report(results: list[BenchmarkResult], title: str = "Benchmark Report") -> str:
    rows = "\n".join(
        "<tr>"
        f"<td>{escape(result.name)}</td>"
        f"<td>{result.before_seconds:.4f}</td>"
        f"<td>{result.after_seconds:.4f}</td>"
        f"<td>{result.improvement_percent:.1f}%</td>"
        f"<td>{escape(result.notes)}</td>"
        "</tr>"
        for result in results
    )
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>{escape(title)}</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 2rem; }}
    table {{ border-collapse: collapse; width: 100%; }}
    th, td {{ border: 1px solid #d0d7de; padding: 0.5rem; text-align: left; }}
    th {{ background: #f6f8fa; }}
  </style>
</head>
<body>
  <h1>{escape(title)}</h1>
  <table>
    <thead>
      <tr>
        <th>Scenario</th>
        <th>Before (s)</th>
        <th>After (s)</th>
        <th>Improvement</th>
        <th>Notes</th>
      </tr>
    </thead>
    <tbody>
      {rows}
    </tbody>
  </table>
</body>
</html>
"""


def write_report(path: str | Path, results: list[BenchmarkResult]) -> Path:
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.suffix.lower() == ".html":
        output.write_text(build_html_report(results), encoding="utf-8")
    else:
        output.write_text(build_markdown_report(results), encoding="utf-8")
    return output
