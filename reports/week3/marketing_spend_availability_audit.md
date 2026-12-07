# Week 3 — Marketing spend availability audit

**Audit date:** 2026-11-26

**Scope:** Repository data, documentation, schemas, analysis code, reports, and notebooks


## Audit method

The audit included:

- A repository-wide text search for `marketing`, `campaign`, `advertising`, `paid media`, `ad spend`, `media spend`, `spend`, `expenditure`, `CAC`, `customer acquisition cost`, `acquisition cost`, and sales-expense terms.
- A broader scan for `cost`, `expense`, and `budget` to identify possible cost-like fields and false positives.
- An inventory of raw, interim, and processed CSV headers.
- Review of the dataset dictionaries, database schema/ERD, SQL table definitions, analysis source, and existing reports.

The targeted spend/acquisition-cost search produced no relevant matches. Broader cost-like matches were unrelated to acquisition spend: `budget` appears as a churn-event reason code, free-text feedback includes cost concerns, and `refund_amount_usd` is a refund field. None is a marketing or sales acquisition cost.

## Evidence by source area

| Area reviewed | Evidence found | Availability assessment |
|---|---|---|
| Raw and interim accounts | Account attributes include `referral_source`, signup date, plan, country and customer flags. No spend amount, campaign ID, or marketing-cost field. | Channel classification exists; channel spend does not. |
| Raw and interim subscriptions | Subscription, plan, lifecycle, MRR and ARR fields. MRR/ARR are recurring revenue measures, not acquisition expenditure. | No marketing or sales cost. |
| Churn events | `refund_amount_usd` is the only cost-like monetary field identified. It is a refund associated with churn events, not acquisition spend; it is not attributable to acquisition campaigns. | Not a CAC numerator and must not be repurposed as spend. |
| Feature usage and support tickets | Usage counts/durations and ticket-resolution/response measures. No marketing spend or campaign attribution. | No acquisition-cost data. |
| Processed data | Cohort retention, customer-month revenue, customer segments, and churn outputs. These contain derived customer/revenue metrics, not campaign or marketing expenditures. | No spend was introduced through processing. |
| Documentation and relational schema | Dictionaries, ERD and SQL schema describe accounts, subscriptions, churn events, feature usage, and support tickets. No marketing/campaign-spend entity or expenditure columns are specified. | No documented spend source or cost relationship. |
| Analysis code, reports and notebook | No acquisition-spend calculation or spend input was located. Existing channel analysis uses `referral_source` as a category only. | No code-derived or reported spend available. |

## CAC conclusion

CAC requires acquisition expenditure for a defined period and an aligned count of acquired customers:

```text
CAC = attributable sales and marketing acquisition spend
      / distinct new customers acquired in the same period
```

The repository has account/channel and subscription/cohort information that may support a candidate customer denominator, subject to the chosen acquisition definition. It has no matching spend numerator, spend period, or channel/campaign cost attribution. Therefore:

- **Blended CAC cannot be calculated from current sources.**
- **Channel- or campaign-level CAC cannot be calculated from current sources.**
- Do not estimate spend from `referral_source`, account or subscription counts, churn refunds, or external benchmarks.

See [cac_data_gap_register.md](cac_data_gap_register.md) for the minimum data needed to close this gap.
