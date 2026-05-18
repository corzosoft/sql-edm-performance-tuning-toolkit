from pathlib import Path

from sql_edm_toolkit.technical_debt import build_debt_markdown, scan_sql_file


def test_scan_sql_file_finds_cursor_and_select_star(tmp_path: Path) -> None:
    sql = tmp_path / "bad.sql"
    sql.write_text(
        "\n".join(
            [
                "DECLARE price_cursor CURSOR FOR SELECT security_id FROM edm.Pricing;",
                "SELECT * FROM edm.Pricing;",
            ]
        ),
        encoding="utf-8",
    )

    categories = {finding.category for finding in scan_sql_file(sql)}

    assert {"cursor_rbar", "select_star"} <= categories


def test_build_debt_markdown_contains_summary() -> None:
    findings = scan_sql_file("sql/examples/bad_query_before.sql")

    report = build_debt_markdown(findings)

    assert "# SQL Technical Debt Assessment" in report
    assert "non_sargable_predicate" in report
