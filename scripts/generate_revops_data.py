"""Deterministic SaaS RevOps star-schema dataset generator for Power BI."""

import csv
import random
from datetime import date, timedelta
from pathlib import Path

SEGMENTS = ["SMB", "Mid-Market", "Enterprise"]
REGIONS = ["North America", "EMEA", "APAC"]
CHANNELS = ["Organic", "Paid Search", "Outbound", "Partner"]
PLAN_MRR = {"SMB": 299.0, "Mid-Market": 1250.0, "Enterprise": 4800.0}


def generate_dataset(output_dir: str | Path = "data", seed: int = 42) -> dict[str, int]:
    rng = random.Random(seed)
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    # 1. dim_accounts.csv
    accounts = []
    for i in range(1, 151):
        seg = rng.choices(SEGMENTS, weights=[0.5, 0.35, 0.15])[0]
        accounts.append(
            {
                "account_id": f"ACC-{i:04d}",
                "account_name": f"Customer {i:04d}",
                "segment": seg,
                "region": rng.choice(REGIONS),
                "acquisition_channel": rng.choice(CHANNELS),
                "signup_month": f"2025-{rng.randint(1, 6):02d}-01",
                "base_mrr": PLAN_MRR[seg],
            }
        )

    with (out / "dim_accounts.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(accounts[0].keys()))
        writer.writeheader()
        writer.writerows(accounts)

    # 2. fact_subscriptions.csv (12 monthly snapshots for 2025)
    subs = []
    for acc in accounts:
        start_m = int(acc["signup_month"].split("-")[1])
        mrr = acc["base_mrr"]
        churned = False
        for m in range(start_m, 13):
            if churned:
                continue
            status = "Active"
            expansion = 0.0
            contraction = 0.0
            if m > start_m:
                roll = rng.random()
                if roll < 0.04:
                    status = "Churned"
                    churned = True
                    mrr = 0.0
                elif roll < 0.14:
                    expansion = round(mrr * 0.15, 2)
                    mrr = round(mrr + expansion, 2)
                elif roll < 0.18:
                    contraction = round(mrr * 0.10, 2)
                    mrr = round(mrr - contraction, 2)

            subs.append(
                {
                    "snapshot_date": f"2025-{m:02d}-01",
                    "account_id": acc["account_id"],
                    "status": status,
                    "mrr_usd": mrr,
                    "expansion_mrr": expansion,
                    "contraction_mrr": contraction,
                }
            )

    with (out / "fact_subscriptions.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(subs[0].keys()))
        writer.writeheader()
        writer.writerows(subs)

    # 3. fact_marketing_spend.csv
    spend_rows = []
    for m in range(1, 13):
        for ch in CHANNELS:
            spend_rows.append(
                {
                    "month_date": f"2025-{m:02d}-01",
                    "channel": ch,
                    "spend_usd": round(rng.uniform(4000, 18000), 2),
                }
            )

    with (out / "fact_marketing_spend.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(spend_rows[0].keys()))
        writer.writeheader()
        writer.writerows(spend_rows)

    return {
        "accounts": len(accounts),
        "subscription_snapshots": len(subs),
        "marketing_spend_rows": len(spend_rows),
    }


if __name__ == "__main__":
    counts = generate_dataset()
    print("Generated RevOps dataset:", counts)
