# Day 17 — Revenue KPI Validation & Page 1 Review

**Owner:** Jaykishan  
**Target:** `dashboard/SaaS_Analytics.pbix` — Page 1: Revenue Overview  
**Status:** Validation checklist prepared; final pass/fail requires the populated Day 16 CSV and the integrated PBIX.

## 1. Scope

Review the six KPI cards and Page 1 integration against `data/processed/monthly_kpis.csv` and the approved Week 2 metric definitions.

## 2. KPI validation register

| KPI card | Source field | Expected rule | Result |
|---|---|---|---|
| Total MRR | `total_mrr_source_amount` | Latest month in selected reporting period; never sum monthly snapshots | Pending populated CSV/PBIX check |
| MRR Growth | `mrr_growth_pct` | Latest month's growth; first month blank; verify percentage scale | Pending populated CSV/PBIX check |
| Active Subscriptions | `active_subscriptions` | Latest month-end snapshot count | Pending populated CSV/PBIX check |
| New MRR | `new_mrr_source_amount` | Latest month's new-customer movement | Pending movement-source check |
| Churned MRR | `churned_mrr_source_amount` | Latest month's churned MRR magnitude; outflow in waterfall | Pending movement-source check |
| Net MRR Movement | `net_mrr_movement_source_amount` | Approved movement bridge; blank if inputs unavailable | Pending movement-source check |

## 3. Definition and formatting review

- [ ] Reporting month uses calendar-month convention.
- [ ] Snapshot metrics use month-end values.
- [ ] MRR is sourced from approved monthly MRR output; annual billing rows are not divided by 12 a second time.
- [ ] Customer and subscription grains are not mixed.
- [ ] Currency remains unlabelled/unknown until source currency is confirmed.
- [ ] Amounts use decimal formatting without an invented currency symbol.
- [ ] MRR growth percentage scale (ratio vs percentage points) is confirmed from source.
- [ ] Churned MRR is not accidentally treated as positive revenue in the waterfall.
- [ ] Missing movement values remain blank, not silently replaced by zero.

## 4. Page-level integration review

- [ ] Six KPI cards appear in agreed order.
- [ ] Monthly MRR trend matches monthly KPI source rows.
- [ ] MRR by plan matches plan performance data.
- [ ] Revenue movement waterfall reconciles opening MRR + movements to closing MRR, including any documented unclassified residual.
- [ ] Monthly new versus churned MRR matches movement export.
- [ ] Reporting-period slicer filters the intended visuals.
- [ ] Plan slicer filters plan-level visuals; its scope on overall monthly KPI cards is clearly handled.
- [ ] Tooltips describe metric, period, amount unit and source.
- [ ] Page titles, labels, number formats and layout are consistent.
- [ ] PBIX saved to `dashboard/SaaS_Analytics.pbix`.

## 5. Reconciliation evidence

Record the selected reporting month, filters and values when testing:

| Test | Reporting month / filter | Source value | Power BI value | Status / notes |
|---|---|---:|---:|---|
| Total MRR | To be recorded | | | Pending |
| MRR Growth | To be recorded | | | Pending |
| Active Subscriptions | To be recorded | | | Pending |
| New MRR | To be recorded | | | Pending |
| Churned MRR | To be recorded | | | Pending |
| Net MRR Movement | To be recorded | | | Pending |

## 6. Issues and decisions

| Issue | Required action | Owner | Status |
|---|---|---|---|
| Day 16 CSV may still be a header-only template | Run export script against approved Week 2 monthly MRR data and inspect output | Jaykishan | Open until run |
| Currency/unit not confirmed | Keep source amount label; request confirmation from source owner | Team | Open |
| Growth percentage scale not confirmed | Inspect source values and confirm ratio vs percent points before formatting | Jaykishan | Open |
| Plan slicer against monthly-grain KPI table | Keep slicer scope explicit; use plan-grain fact for plan-specific metrics | Jaykishan / Madhu Priya | Review |
| Movement fields absent or incomplete | Obtain Yash's approved movement export; leave unavailable metrics blank | Yash / Jaykishan | Review |

## 7. Review outcome

**Current status:** Ready for Power BI Desktop implementation; not yet certified as validated.

The page can be marked complete only after:
1. `monthly_kpis.csv` is populated from the real approved source.
2. The six card values are checked for at least one selected reporting month against the source CSV.
3. Movement visuals reconcile to the approved movement output.
4. Slicer behaviour and PBIX integration are tested and recorded.

**Reviewer:** Jaykishan  
**Date:** __________________  
**Final status:** Pending / Passed after evidence is recorded
