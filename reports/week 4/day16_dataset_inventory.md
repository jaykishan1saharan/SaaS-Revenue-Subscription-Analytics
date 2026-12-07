# Day 16 — Dataset Inventory & Monthly KPI Export

**Owner:** Jaykishan  
**Status:** Initial integration inventory — pending local execution and teammate handoff  
**Target:** Power BI-ready monthly KPI fact-style dataset

## 1. Purpose

Coordinate the Day 16 dataset contract and prepare the monthly KPI export. This document records the source-of-truth files, expected grains, naming conventions, validation steps and unresolved decisions before the team loads the data into Power BI.

## 2. Dataset inventory

| Power BI output | Expected source / owner | Grain | Status |
|---|---|---|---|
| `data/processed/monthly_kpis.csv` | Week 2 monthly MRR output + movement summary; Jaykishan integration | One row per reporting month | Export script prepared; run against repository source files |
| `data/processed/subscription_movements.csv` | Week 2 movement output; Yash | Documented movement row grain; preserve account/subscription identifiers where available | Yash handoff required |
| `data/processed/customer_retention.csv` | Week 3 cohort retention output; Meghana | Cohort month × age month (and plan only where valid) | Meghana handoff required |
| `data/processed/plan_performance.csv` | Week 2/3 plan-level monthly outputs; Madhu Priya | Reporting month × plan | Madhu Priya handoff required |
| `data/processed/date_dimension.csv` | Calendar dimension; Lav Kumar | One row per calendar date | Lav Kumar handoff required |
| `data/processed/acquisition_metrics.csv` | Acquisition outputs, if supported; Lav Kumar | Period × channel or documented acquisition grain | Conditional on supported source fields |

## 3. Monthly KPI contract

**Target file:** `data/processed/monthly_kpis.csv`  
**Required grain:** one row per calendar month; `report_month` must be unique.

| Column | Expected type | Rule |
|---|---|---|
| `report_month` | DATE | First calendar day of month |
| `snapshot_date` | DATE | Last calendar day of month |
| `active_subscriptions` | INTEGER | Eligible subscription count at snapshot |
| `active_accounts_all` | INTEGER | Distinct eligible accounts, including trials if included by source rule |
| `active_paid_accounts` | INTEGER | Distinct accounts with eligible non-trial subscription |
| `total_mrr_source_amount` | DECIMAL | Sum of eligible `mrr_amount` at subscription grain |
| `arr_source_amount` | DECIMAL | Sum of eligible `arr_amount`, separate from MRR |
| `mrr_growth_source_amount` | DECIMAL | Current MRR less previous month's MRR |
| `mrr_growth_pct` | DECIMAL | Growth amount / previous MRR × 100; NULL if previous MRR is zero/missing |
| `new_mrr_source_amount` | DECIMAL | Mutually exclusive new-customer MRR from the movement bridge |
| `expansion_mrr_source_amount` | DECIMAL | Expansion MRR |
| `contraction_mrr_source_amount` | DECIMAL | Contraction MRR (positive magnitude; subtract in bridge) |
| `churned_mrr_source_amount` | DECIMAL | Churned MRR (positive magnitude; subtract in bridge) |
| `reactivated_mrr_source_amount` | DECIMAL | Reactivated MRR |
| `unclassified_mrr_source_amount` | DECIMAL | Explicit unclassified bridge residual |
| `net_mrr_movement_source_amount` | DECIMAL | New + expansion + reactivation − contraction − churn + unclassified |
| `basic_mrr_source_amount` | DECIMAL | Basic plan MRR, if source provides |
| `pro_mrr_source_amount` | DECIMAL | Pro plan MRR, if source provides |
| `enterprise_mrr_source_amount` | DECIMAL | Enterprise plan MRR, if source provides |
| `source_currency` | TEXT | `unknown` until confirmed |
| `definition_version` | TEXT | `week2_provisional_v1` for this initial export |

## 4. Confirmed conventions carried forward

- Calendar-month reporting; `report_month` is month start and `snapshot_date` is month end.
- Snapshot metrics and event metrics remain distinct.
- MRR is the sum of eligible subscription `mrr_amount`; use the source MRR field directly for monthly and annual billing frequencies.
- ARR is separate from MRR; the source validation found ARR = 12 × MRR on each subscription row.
- Customer counts use distinct `account_id`; subscription counts and recurring revenue use `subscription_id` grain.
- Amount currency/unit is not specified. Use `source_amount` naming and no currency symbol; `source_currency = unknown`.
- Do not multiply MRR by seats, apply unsupported discounts, or include refunds/one-time charges in MRR.
- The `new_subscription_mrr` movement diagnostic overlaps with other bridge categories in the Week 2 integration review; do not add it as another bridge component.
- The Week 2 review retained 15,106 source amount units as unclassified positive movement. Preserve this explicit residual in the movement export and bridge.

## 5. Validation checklist

| Check | Expected result / evidence | Result |
|---|---|---|
| Source file exists | Approved Week 2 monthly MRR CSV identified | Pending local run |
| Reporting-month parse | All rows parse to calendar months | Pending local run |
| Month grain | Exactly one row per `report_month` | Pending local run |
| Month coverage | Expected 24 months, Jan 2023–Dec 2024, if using the reviewed Week 2 output | Pending local run |
| Snapshot convention | `snapshot_date` is month-end | Pending local run |
| MRR non-null | Every exported month has a numeric MRR value | Pending local run |
| Active counts | Non-negative integers; no unexplained missing values | Pending local run |
| Plan subtotal | Basic + Pro + Enterprise equals total MRR where all plan columns are available | Pending local run |
| Growth calculation | First month NULL; later values match consecutive MRR differences | Pending local run |
| Movement bridge | Movement totals reconcile to MRR delta or explicit residual is retained | Pending Yash handoff |
| Currency label | Unknown/source amount; no INR/USD symbol | Confirmed convention |
| Duplicate check | No duplicate monthly keys | Pending local run |

## 6. Open items / decisions to retain

1. **Currency/unit:** Subscription amount currency remains unknown. Do not assume INR or USD.
2. **Lifecycle boundary:** The source does not define whether `end_date` is inclusive or exclusive. The reviewed outputs used an inclusive predicate provisionally; the metric definition approval log still records this as pending source-owner confirmation.
3. **Movement residual:** Keep the 15,106 unclassified positive movement visible unless Yash's follow-up evidence supports a reclassification.
4. **Movement source schema:** Confirm the exact monthly movement column names before populating all movement KPI fields.
5. **Approval state:** Metric definitions are working/provisional where the Week 2 approval log says Pending/Open. Do not mark them approved without reviewer confirmation.

## 7. Execution

From the repository root, run:

```bash
python scripts/export_monthly_kpis.py
```

The script checks for one of these approved monthly source files:

- `data/processed/monthly_mrr.csv`
- `data/processed/monthly_saas_kpis.csv`

It optionally reads:

- `data/processed/monthly_mrr_movements.csv`
- `data/processed/monthly_subscription_movements.csv`

If your repository uses a different filename, update the candidate paths in `scripts/export_monthly_kpis.py`; do not point it at raw subscription rows and aggregate without the approved month-end snapshot rule.

## 8. Day 16 handoff checklist

- [ ] Jaykishan confirms the monthly KPI schema and exports the monthly table.
- [ ] Yash confirms the movement file grain, field mapping and residual treatment.
- [ ] Madhu Priya confirms plan mapping and plan MRR totals.
- [ ] Meghana confirms retention output grain and NULL handling for unobserved periods.
- [ ] Lav Kumar confirms date-dimension coverage and acquisition metric availability.
- [ ] Jaykishan integrates all file paths and records the final schema version for Power BI.
