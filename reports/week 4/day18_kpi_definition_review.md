# Day 18 — KPI Definition & Page 2/3 Integration Review

**Owner:** Jaykishan | **Status:** Complete this review against the actual integrated PBIX.

## Integration review
| Check | Expected evidence | Status | Notes |
|---|---|---|---|
| Lifecycle Page 2 integrated | Page visible in final PBIX | PENDING | |
| Retention Page 3 integrated | Page visible in final PBIX | PENDING | |
| Page navigation consistent | Clear page names/navigation | PENDING | |
| Date slicer works | Intended visuals respond | PENDING | |
| Plan slicer works where supported | Model relationships verified | PENDING | |
| Unsupported metrics disclosed | No invented values/statuses | PENDING | |

## Churn definitions and denominators
**Customer churn:** churned distinct accounts during the period divided by the approved opening customer/account population at risk. Confirm the exact event rule and denominator in `docs/metric_definitions.md`.

**Subscription churn:** churned subscriptions divided by the approved opening active subscription population. Use distinct `subscription_id`; do not label this customer churn.

**Revenue churn:** recurring revenue lost from the comparable opening base under the approved movement taxonomy. Keep separate from customer and subscription churn.

## Grain and retention checks
- [ ] Customer/account measures use distinct `account_id`.
- [ ] Subscription measures use distinct `subscription_id`.
- [ ] Multiple subscriptions do not inflate customer counts.
- [ ] Churn numerator and denominator use the same grain.
- [ ] Cohort retention = active distinct accounts / original distinct cohort size × 100.
- [ ] Future/unobserved cohort periods remain NULL, not zero.
- [ ] Plan retention is shown only when plan assignment is unambiguous.

## Review outcome
Overall status: PENDING  
PBIX version/commit:  
Open decisions:  
Reviewer/date:

Preserve the documented source currency/unit. Do not assume INR/USD or infer a status field absent from the source.
