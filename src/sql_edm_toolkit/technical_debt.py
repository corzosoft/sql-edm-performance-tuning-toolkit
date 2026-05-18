from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from pathlib import Path

PATTERNS = {
    "cursor_rbar": [" cursor ", "fetch next", "@@fetch_status"],
    "scalar_udf": ["create or alter function", "returns"],
    "non_sargable_predicate": ["convert(", "cast(", "upper(", "ltrim(", "rtrim("],
    "select_star": ["select *"],
    "temp_table": ["#"],
}


@dataclass(frozen=True)
class SqlDebtFinding:
    file: str
    category: str
    line_number: int
    evidence: str


def scan_sql_file(path: str | Path) -> list[SqlDebtFinding]:
    sql_path = Path(path)
    findings: list[SqlDebtFinding] = []
    for line_number, line in enumerate(sql_path.read_text(encoding="utf-8").splitlines(), start=1):
        normalized = f" {line.lower()} "
        for category, patterns in PATTERNS.items():
            if any(pattern in normalized for pattern in patterns):
                findings.append(
                    SqlDebtFinding(
                        file=str(sql_path),
                        category=category,
                        line_number=line_number,
                        evidence=line.strip(),
                    )
                )
    return findings


def scan_sql_tree(root: str | Path) -> list[SqlDebtFinding]:
    return [
        finding
        for path in sorted(Path(root).rglob("*.sql"))
        for finding in scan_sql_file(path)
    ]


def build_debt_markdown(findings: list[SqlDebtFinding]) -> str:
    counts = Counter(finding.category for finding in findings)
    lines = [
        "# SQL Technical Debt Assessment",
        "",
        "## Summary",
        "",
        "| Category | Findings |",
        "| --- | ---: |",
    ]
    for category, count in sorted(counts.items()):
        lines.append(f"| {category} | {count} |")
    if not counts:
        lines.append("| none | 0 |")

    lines.extend(
        [
            "",
            "## Findings",
            "",
            "| File | Line | Category | Evidence |",
            "| --- | ---: | --- | --- |",
        ]
    )
    for finding in findings:
        evidence = finding.evidence.replace("|", "\\|")
        lines.append(
            f"| {finding.file} | {finding.line_number} | {finding.category} | `{evidence}` |"
        )
    if not findings:
        lines.append("| none | 0 | none | none |")
    return "\n".join(lines) + "\n"
