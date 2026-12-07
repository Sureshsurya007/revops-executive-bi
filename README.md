# RevOps Executive BI (Power BI)

An end-to-end SaaS Revenue Operations (RevOps) Power BI semantic model, DAX measure library, Power Query (M) ETL pipeline, and deterministic dataset generator.

## Star Schema

- `dim_accounts` (`account_id`, `segment`, `region`, `acquisition_channel`, `signup_month`)
- `fact_subscriptions` (`snapshot_date`, `account_id`, `status`, `mrr_usd`, `expansion_mrr`, `contraction_mrr`)
- `fact_marketing_spend` (`month_date`, `channel`, `spend_usd`)

## Key KPIs Included (`dax/revops_measures.dax`)

- **MRR & ARR**
- **Net Revenue Retention (NRR)**
- **Expansion, Contraction & Churned MRR**
- **CAC, ARPA, LTV & LTV:CAC Ratio**

## Quick Start

```bash
# 1. Generate CSV datasets into ./data/
python scripts/generate_revops_data.py

# 2. Verify KPIs & data integrity
python -m unittest discover -s tests -v
```

3. Open **Power BI Desktop** → *Get Data* → *Text/CSV* for `data/*.csv`, apply `power_query/transform_subscriptions.m`, and paste measures from `dax/revops_measures.dax`.
