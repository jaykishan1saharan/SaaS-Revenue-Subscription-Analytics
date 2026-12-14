# Marketing Spend Availability Audit

**Audit date:** 2026-12-14

**Scope:** Repository CSV data, documentation, schemas, SQL, source code, reports, and notebooks.

## Search evidence

The repository was searched for marketing and sales expenditure, campaign spend, advertising/media spend, acquisition cost, CAC, budgets, and cost-like fields. The search covered raw/interim/processed data, data dictionaries, SQL, source code, reports, and notebooks.

| Source area | Finding |
|---|---|
| Accounts | `referral_source` exists, with channel categories such as partner, organic, event, ads, and other. It identifies a category only; it contains no spend, campaign cost, or transaction amount. |
| Subscriptions | MRR and ARR fields describe recurring revenue, not acquisition expenditure. |
| Churn events | `refund_amount_usd` is a refund measure, not marketing or sales acquisition spend. |
| Feature usage and support tickets | No spend or campaign fields were found. |
| Processed datasets | Derived cohorts, customer-month revenue, retention, and LTV inputs contain no acquisition-spend records. |
| Documentation/schema/code | No marketing or campaign-spend entity, ledger, budget, invoice, or expenditure column was found. |

## CAC conclusion

CAC cannot be calculated from the current sources:

```text
CAC = attributable sales and marketing acquisition spend
      / distinct newly acquired customers
```

The repository lacks both the spend numerator and a verified spend-attribution/period mapping. It also lacks a campaign or shared-cost allocation key.

- Blended CAC: **not calculable**
- Channel-level CAC: **not calculable**
- Campaign-level CAC: **not calculable**

`accounts.referral_source` must not be used as spend, and customer counts, subscription revenue, refunds, or external benchmarks must not be substituted for actual expenditure.

See [cac_data_gap_register.md](cac_data_gap_register.md) for the minimum fields required.
