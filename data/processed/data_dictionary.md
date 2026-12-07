# Data Dictionary — Power BI Dataset Contract (Initial)

**Owner:** Jaykishan  
**Phase:** Week 4, Day 16  
**Status:** Initial contract for team review; not a replacement for `docs/metric_definitions.md`.

## 1. Dataset: `data/processed/monthly_kpis.csv`

- **Purpose:** Power BI monthly KPI fact-style table for the Revenue Overview page.
- **Grain:** Exactly one row per calendar reporting month.
- **Primary key:** `report_month` (unique).
- **Date convention:** Calendar month. `report_month` is the first day of the month; `snapshot_date` is the last calendar day of that month.
- **Source:** Approved Week 2 monthly MRR output, with monthly movement fields added from the approved Week 2 movement output where available.
- **Currency/unit:** Unknown for subscription MRR/ARR. All amount columns are source amount units. Do not display INR/USD symbols or currency signs.
- **Definition status:** Week 2 rules remain provisional where the metric-definition approval log says Pending/Open.

## 2. Column definitions

| Column | Type | Definition / handling |
|---|---|---|
| `report_month` | DATE | First day of the calendar reporting month; unique per row. |
| `snapshot_date` | DATE | Calendar month-end snapshot date. |
| `active_subscriptions` | INTEGER | Count of eligible subscription IDs at month-end, using the approved/provisional lifecycle rule. |
| `active_accounts_all` | INTEGER | Distinct accounts with at least one eligible subscription, including trials where the source logic includes them. |
| `active_paid_accounts` | INTEGER | Distinct accounts with at least one eligible non-trial subscription. |
| `total_mrr_source_amount` | DECIMAL | Sum of `subscriptions.mrr_amount` for eligible month-end active subscriptions. Use source `mrr_amount` directly for monthly and annual billing frequencies; do not divide annual rows by 12 again. |
| `arr_source_amount` | DECIMAL | Sum of `subscriptions.arr_amount` for the same eligible snapshot population; reported separately from MRR. |
| `mrr_growth_source_amount` | DECIMAL | Current month MRR minus prior observed reporting month's MRR. First observed month is NULL. |
| `mrr_growth_pct` | DECIMAL | MRR growth amount divided by prior month's MRR × 100. NULL when prior MRR is missing or zero. |
| `new_mrr_source_amount` | DECIMAL | New-customer MRR from the mutually exclusive Week 2 movement bridge. Do not substitute overlapping `new_subscription_mrr` diagnostics. |
| `expansion_mrr_source_amount` | DECIMAL | Positive MRR increase for continuing accounts, according to the Week 2 bridge. |
| `contraction_mrr_source_amount` | DECIMAL | Absolute value of MRR decrease for continuing accounts. Subtract in the bridge equation. |
| `churned_mrr_source_amount` | DECIMAL | Opening MRR lost for accounts classified as churned under the approved movement rule. |
| `reactivated_mrr_source_amount` | DECIMAL | Closing MRR for accounts with supported prior churn and return evidence. |
| `unclassified_mrr_source_amount` | DECIMAL | Explicit unclassified positive bridge amount; retain rather than force into another category. |
| `net_mrr_movement_source_amount` | DECIMAL | New + expansion + reactivated − contraction − churned + unclassified. NULL if required movement components are unavailable. |
| `basic_mrr_source_amount` | DECIMAL | Month-end MRR for Basic plan, if present in approved monthly source. |
| `pro_mrr_source_amount` | DECIMAL | Month-end MRR for Pro plan, if present in approved monthly source. |
| `enterprise_mrr_source_amount` | DECIMAL | Month-end MRR for Enterprise plan, if present in approved monthly source. |
| `source_currency` | TEXT | `unknown` until the source owner confirms currency and unit. |
| `definition_version` | TEXT | Version tag for the metric rule set used to produce the export. |

## 3. Metric and modelling rules

1. Use `subscription_id` as subscription/revenue grain and `account_id` as customer grain. Sum MRR across eligible subscriptions; count customers distinctly by account.
2. Calendar months are used. Event dates are filtered with inclusive period start and exclusive next-month start. Month-end snapshots use the final calendar date.
3. `mrr_amount` is already documented as monthly recurring revenue. Do not divide annual billing-frequency rows by 12 again.
4. Do not multiply MRR by `seats`; no per-seat pricing rule is documented.
5. Do not add discounts, refunds, taxes, one-time fees or unsupported usage charges to MRR.
6. `refund_amount_usd` is not MRR and must remain separate.
7. The source has no `subscription_status` text column. Do not invent status values.
8. `end_date` inclusivity remains an open source-semantic question in the metric definitions. Do not silently change the active snapshot rule.
9. Do not count `new_subscription_mrr` as an additional bridge category when it overlaps with new customer/expansion/reactivation categories.
10. A missing movement field is NULL/unknown, not zero. Zero means a verified absence of that movement.

## 4. Power BI relationship contract

- `monthly_kpis.csv` is a monthly fact-style table with one row per `report_month`.
- Relate a future `dim_date` on the month key using one-to-many, single-direction filtering from date dimension to fact.
- Plan-level metrics should preferably remain in a separate `plan_performance.csv` fact-style table at `report_month × plan_tier` grain; do not flatten it into monthly KPI rows in a way that duplicates monthly totals.
- Do not join customer-level retention or subscription movement detail directly into this monthly table unless the relationship grain is explicitly validated.
- Add `dim_plan`/`dim_customer` only where stable keys and source attributes support them.

## 5. Null and formatting policy

- First month MRR growth amount/percentage: NULL because there is no prior month.
- Growth percentage with prior MRR equal to zero: NULL.
- Unobserved or unavailable movement values: NULL, not zero.
- Amounts: decimal numeric values, no currency symbol.
- Dates: ISO `YYYY-MM-DD`.
- Percentages: numeric percentage values (e.g. `5.2` means 5.2%), formatted as percentage in Power BI.

## 6. Source lineage and refresh

| Output column group | Source |
|---|---|
| Reporting month, snapshot, active counts, MRR/ARR, plan MRR | Week 2 monthly MRR export (expected `data/processed/monthly_mrr.csv` or approved equivalent) |
| Movement amounts | Week 2 monthly movement export (expected `data/processed/monthly_mrr_movements.csv` or approved equivalent) |
| Growth amount/percentage | Derived from consecutive monthly MRR rows by the Day 16 export script |
| Currency/version labels | Metric-definition policy; currency remains unknown |

Run from the repository root:

```bash
python scripts/export_monthly_kpis.py
```

The script writes `data/processed/monthly_kpis.csv`. It fails if the monthly MRR input is missing, if the report month cannot be parsed, if there are duplicate months, or if total MRR is missing. If the movement export is absent, movement fields remain NULL and must be resolved before those Power BI cards are presented as available.
