# Week 4 Dashboard Validation Issue Log

| ID | Page/metric | Issue/question | Severity | Owner | Status | Evidence/resolution |
|---|---|---|---|---|---|---|
| W4-001 | Page 1 MRR | Dashboard latest-month MRR vs approved SQL MRR | High | Jaykishan | OPEN | |
| W4-002 | Page 1 growth | Confirm growth formula, scale and month context | Medium | Jaykishan | OPEN | |
| W4-003 | Page 2 customer churn | Confirm distinct-account numerator and opening-account denominator | High | Jaykishan | OPEN | |
| W4-004 | Page 2 subscription churn | Confirm subscription grain and opening-subscription denominator | High | Jaykishan | OPEN | |
| W4-005 | Page 3 retention | Confirm active distinct accounts / original cohort size | High | Jaykishan | OPEN | |
| W4-006 | Slicers | Verify date/plan filters affect intended visuals only | Medium | Jaykishan | OPEN | |
| W4-007 | Currency/unit | Confirm source unit; prevent unsupported currency symbol | Medium | Jaykishan | OPEN | |

## Status definitions
- PASS: reconciled to approved source with matching period, grain, unit and filter context.
- FAIL: does not reconcile or uses incorrect definition/grain.
- BLOCKED: source, approved definition or PBIX unavailable.
- OPEN: not tested.
- N/A: not applicable, with reason.

Never mark PASS based only on visual appearance.
