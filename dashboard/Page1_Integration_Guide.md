# Page 1 Integration Guide — Revenue Overview

**Owner:** Jaykishan  
**Week 4 / Day 17**  
**Target Power BI file:** `dashboard/SaaS_Analytics.pbix`

## 1. Purpose

Integrate the Revenue Overview page into the team's single Power BI report. Confirm that the six KPI cards use the approved monthly KPI dataset and do not re-aggregate monthly snapshots across multiple months.

## 2. Required input

- `data/processed/monthly_kpis.csv` — Day 16 output, populated from the approved Week 2 monthly MRR source.
- `data/processed/plan_performance.csv` — Madhu Priya's plan-level output for plan charts/slicer.
- `data/processed/subscription_movements.csv` — Yash's movement output for waterfall and new-versus-churned visuals.
- `data/processed/date_dimension.csv` — Lav Kumar's calendar dimension.

**Dependency:** Day 16's packaged `monthly_kpis.csv` was a header template until the export script was run against the real project source files. Do not claim card validation is complete until the populated CSV is loaded and checked.

## 3. KPI card contract

| Card | Source column | Aggregation / definition | Format |
|---|---|---|---|
| Total MRR | `total_mrr_source_amount` | Value from the latest reporting month in the current date filter. Do NOT sum month-end snapshots across months. | Decimal, 2 places; no currency symbol until confirmed |
| MRR Growth | `mrr_growth_pct` | Latest month's MRR growth percentage as defined in the dataset. First observed month should be blank. | Percentage/decimal display based on stored scale; verify before formatting |
| Active Subscriptions | `active_subscriptions` | Latest month-end snapshot count. | Whole number |
| New MRR | `new_mrr_source_amount` | Latest month's mutually exclusive new-customer MRR movement. | Decimal, 2 places |
| Churned MRR | `churned_mrr_source_amount` | Latest month's churned MRR amount; source convention stores the magnitude as positive and the waterfall subtracts it. | Decimal, 2 places |
| Net MRR Movement | `net_mrr_movement_source_amount` | Latest month's net movement bridge value. Must remain blank if required movement inputs are missing. | Decimal, 2 places |

DAX measures are supplied in `dashboard/Page1_Revenue_Overview_Measures.dax`.

## 4. Page layout recommendation

- **Header:** `Revenue Overview`; subtitle shows selected/latest reporting month and source amount unit.
- **Row 1:** Six KPI cards in this order: Total MRR, MRR Growth, Active Subscriptions, New MRR, Churned MRR, Net MRR Movement.
- **Row 2:** Monthly MRR trend (wide left visual); MRR by subscription plan (right visual).
- **Row 3:** Revenue movement waterfall (wide left visual); monthly New MRR vs Churned MRR (right visual).
- **Slicers:** Reporting period/date and plan. Place near the top/right, keep consistent with other report pages.
- **Tooltips:** Explain KPI definition, reporting month, amount unit and source. Do not label source amount as INR/USD unless confirmed.

## 5. Filter and relationship cautions

1. Date slicer should filter monthly KPI rows through a one-to-many relationship from the date dimension to the monthly fact, using the documented month key.
2. `monthly_kpis.csv` is one row per month and is not plan-grain. A plan slicer sourced from `dim_plan`/`plan_performance` may filter plan visuals but will not automatically split the overall monthly KPI cards by plan. Do not imply it does.
3. If the business requires plan-filtered KPI cards, implement them from a validated plan-grain fact table and clearly distinguish them from overall monthly KPIs.
4. Do not create direct many-to-many relationships between monthly KPI, movement and retention fact tables just to make slicers work.
5. Do not sum `total_mrr_source_amount` over several months. For snapshot KPIs, use the latest month in the selected period.

## 6. Integration procedure

1. Open the team's existing `dashboard/SaaS_Analytics.pbix` if it exists. If not, create a new Power BI Desktop report and save it at that path.
2. Load the Day 16 monthly KPI CSV and confirm Power Query types: dates as Date, counts as Whole Number, amounts/percentages as Decimal Number, labels as Text.
3. Load date, plan and movement tables when their owners hand them off.
4. Create the relationships based on stable keys and the team's agreed model.
5. Add the six measures from the supplied DAX file.
6. Build the KPI card row and the four requested visuals, coordinating with Yash, Madhu Priya, Meghana and Lav Kumar for their visual inputs.
7. Add date and plan slicers; verify their intended filter scope.
8. Save the integrated file to `dashboard/SaaS_Analytics.pbix`.
9. Record validation results in `reports/week4/day17_revenue_kpi_validation.md`.

## 7. Acceptance criteria

- Six KPI cards are present and their definitions match the approved source columns.
- Snapshot values show the latest month in the current date selection, not a sum of monthly snapshots.
- MRR growth percentage scale is verified before formatting.
- Amount currency is not guessed; unit is shown as source amount until confirmed.
- Churned MRR is displayed as a positive magnitude in its KPI card and treated as an outflow in the waterfall.
- The date slicer behaves as expected. Plan slicer scope is explicit and does not falsely imply filtering overall monthly KPI cards.
- Page visuals reconcile to source tables for the same month and filter scope.
- PBIX is saved and reviewed before merge.

## 8. Known dependencies / not-yet-verified items

- Actual population of `monthly_kpis.csv` from the team's Week 2 source files.
- Confirmed currency and amount unit.
- Whether `mrr_growth_pct` is stored as a ratio (0.052) or percentage points (5.2).
- Availability and exact schemas of the movement and plan performance exports.
- Actual Power BI Desktop integration and visual-level validation.
