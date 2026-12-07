"""Validate generated RevOps dataset and compute reference executive KPIs."""

import csv
import tempfile
import unittest
from pathlib import Path

from scripts.generate_revops_data import generate_dataset


def compute_monthly_arr(data_dir: Path) -> dict[str, float]:
    monthly_mrr: dict[str, float] = {}
    with (data_dir / "fact_subscriptions.csv").open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            dt = row["snapshot_date"]
            monthly_mrr[dt] = monthly_mrr.get(dt, 0.0) + float(row["mrr_usd"])
    return {dt: round(mrr * 12, 2) for dt, mrr in sorted(monthly_mrr.items())}


class TestRevOpsBI(unittest.TestCase):
    def test_dataset_generation_and_arr_growth(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            counts = generate_dataset(tmp, seed=42)
            self.assertEqual(counts["accounts"], 150)
            self.assertGreater(counts["subscription_snapshots"], 1000)
            arr_by_month = compute_monthly_arr(Path(tmp))
            self.assertIn("2025-01-01", arr_by_month)
            self.assertIn("2025-12-01", arr_by_month)
            self.assertGreater(arr_by_month["2025-12-01"], arr_by_month["2025-01-01"])


if __name__ == "__main__":
    unittest.main()
