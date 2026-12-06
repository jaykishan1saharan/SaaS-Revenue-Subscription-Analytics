# Day 19 — Dashboard End-to-End Validation Matrix

**Owner:** Jaykishan | **Execution status:** BLOCKED until the actual PBIX and populated source outputs are available.

| ID | KPI/check | Dashboard visual | Source of truth | Filter context to record | Expected comparison | Result | Evidence |
|---|---|---|---|---|---|---|---|
| V-01 | Total MRR | Page 1 card | Approved SQL monthly MRR | Latest month, plan filter | Same month/unit | BLOCKED | |
| V-02 | MRR trend | Page 1 line chart | SQL monthly MRR | Selected date range | Every month matches | BLOCKED | |
| V-03 | MRR growth | Page 1 card | Approved monthly KPI formula | Latest month, prior month | Formula and scale match | BLOCKED | |
| V-04 | Active subscriptions | Page 1 card | Month-end snapshot | Latest month, subscription grain | Distinct eligible subscriptions match | BLOCKED | |
| V-05 | New/churned MRR | Page 1 chart | Approved movement output | Month and sign convention | Values/signs match | BLOCKED | |
| V-06 | Net MRR movement | Page 1 card/waterfall | Approved movement bridge | Month and category scope | Opening + movements = closing | BLOCKED | |
| V-07 | Customer churn | Page 2 | Approved account-level output | Period, distinct account grain | Numerator/denominator match | BLOCKED | |
| V-08 | Subscription churn | Page 2 | Approved subscription output | Period, subscription grain | Numerator/denominator match | BLOCKED | |
| V-09 | Cohort retention | Page 3 | Processed cohort retention matrix | Cohort month and age month | Percentages match | BLOCKED | |
| V-10 | Plan retention | Page 3 | Approved plan cohort output | Plan assignment rule | Match where supported | BLOCKED | |
| V-11 | Date slicer | Relevant pages | Model relationships | Selected date range | Intended visuals respond | BLOCKED | |
| V-12 | Plan slicer | Relevant visuals | Plan fact/dimension | Selected plan | Only supported visuals respond | BLOCKED | |

## Execution procedure
1. Use identical reporting month, grain, unit and slicer/filter context.
2. Record dashboard value and source value in Evidence.
3. Record page, report/page/visual filters and slicer selections.
4. Mark PASS only after reconciliation (document rounding tolerance).
5. Mark BLOCKED if data/PBIX is unavailable; never invent results.

## Summary
Passed:  
Failed:  
Blocked:  
Critical issues:  
PBIX version/date:
