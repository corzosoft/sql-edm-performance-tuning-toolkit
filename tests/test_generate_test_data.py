import csv
from pathlib import Path

from sql_edm_toolkit.generate_test_data import generate_synthetic_data


def test_generate_synthetic_data_writes_expected_files(tmp_path: Path) -> None:
    summary = generate_synthetic_data(tmp_path, securities=12, price_days=3, seed=7)

    assert summary.securities == 12
    assert summary.prices == 36
    assert summary.batch_jobs == 4
    assert summary.exceptions == 10
    assert (tmp_path / "security_master.csv").exists()
    assert (tmp_path / "pricing.csv").exists()


def test_generated_security_data_is_synthetic(tmp_path: Path) -> None:
    generate_synthetic_data(tmp_path, securities=2, price_days=1)

    with (tmp_path / "security_master.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    assert rows[0]["security_name"].startswith("Synthetic Security")
    assert rows[0]["isin"].startswith("US")
