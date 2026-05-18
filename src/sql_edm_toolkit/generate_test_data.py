from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from random import Random


@dataclass(frozen=True)
class GeneratedDataSummary:
    output_dir: Path
    securities: int
    prices: int
    batch_jobs: int
    exceptions: int


def generate_synthetic_data(
    output_dir: str | Path,
    securities: int = 100,
    price_days: int = 5,
    seed: int = 42,
) -> GeneratedDataSummary:
    """Generate synthetic EDM-style CSV data without real financial records."""
    target = Path(output_dir)
    target.mkdir(parents=True, exist_ok=True)
    rng = Random(seed)

    security_rows = _security_rows(securities)
    price_rows = _price_rows(security_rows, price_days, rng)
    batch_rows = _batch_rows()
    exception_rows = _exception_rows(security_rows)

    _write_csv(target / "security_master.csv", security_rows)
    _write_csv(target / "pricing.csv", price_rows)
    _write_csv(target / "batch_jobs.csv", batch_rows)
    _write_csv(target / "validation_exceptions.csv", exception_rows)

    return GeneratedDataSummary(
        output_dir=target,
        securities=len(security_rows),
        prices=len(price_rows),
        batch_jobs=len(batch_rows),
        exceptions=len(exception_rows),
    )


def _security_rows(count: int) -> list[dict[str, str]]:
    rows = []
    currencies = ["USD", "CAD", "EUR", "GBP", "JPY"]
    for idx in range(1, count + 1):
        rows.append(
            {
                "security_id": f"SEC-{idx:06d}",
                "isin": f"US{idx:010d}",
                "issuer_id": f"ISS-{(idx % 25) + 1:04d}",
                "currency": currencies[idx % len(currencies)],
                "asset_class": "BOND" if idx % 3 else "EQUITY",
                "security_name": f"Synthetic Security {idx:06d}",
                "updated_ts": "2026-05-18T12:00:00Z",
            }
        )
    return rows


def _price_rows(
    securities: list[dict[str, str]], price_days: int, rng: Random
) -> list[dict[str, str]]:
    rows = []
    start = date(2026, 5, 18)
    for security in securities:
        for offset in range(price_days):
            rows.append(
                {
                    "security_id": security["security_id"],
                    "price_date": (start - timedelta(days=offset)).isoformat(),
                    "price": f"{rng.uniform(80, 130):.4f}",
                    "currency": security["currency"],
                    "source_system": "SYNTH_VENDOR_A" if offset % 2 else "SYNTH_VENDOR_B",
                }
            )
    return rows


def _batch_rows() -> list[dict[str, str]]:
    base = datetime(2026, 5, 18, 1, tzinfo=UTC)
    return [
        {
            "batch_id": f"BATCH-{idx:03d}",
            "job_name": job,
            "started_ts": (base + timedelta(minutes=idx * 20)).isoformat(),
            "completed_ts": (base + timedelta(minutes=idx * 20 + duration)).isoformat(),
            "sla_minutes": str(sla),
            "status": "SUCCEEDED" if duration <= sla else "SLA_BREACH",
        }
        for idx, (job, duration, sla) in enumerate(
            [
                ("security_ingest", 15, 30),
                ("price_ingest", 45, 30),
                ("validation", 25, 30),
                ("golden_source_publish", 55, 45),
            ],
            start=1,
        )
    ]


def _exception_rows(securities: list[dict[str, str]]) -> list[dict[str, str]]:
    return [
        {
            "exception_id": f"EX-{idx:04d}",
            "security_id": row["security_id"],
            "rule_code": "STALE_PRICE" if idx % 2 else "MISSING_ISIN",
            "severity": "WARNING" if idx % 2 else "ERROR",
        }
        for idx, row in enumerate(securities[:10], start=1)
    ]


def _write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
