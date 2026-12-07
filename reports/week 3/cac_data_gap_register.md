# Week 3 — CAC data gap register

**Status:** Open — acquisition-spend data is absent from the audited repository sources.

**Impact:** Blended and channel/campaign CAC are not calculable.

## Registered gaps

| Gap | Missing data | Why it is required | Minimum collection / decision |
|---|---|---|---|
| CAC-01: Spend amount | Marketing and sales acquisition expenditure | Provides the CAC numerator. | Record actual spend amount by defined period and currency; retain source transaction or ledger reference. |
| CAC-02: Spend period | Spend start/end date or accounting period | Aligns costs to the same acquisition window as the customer denominator. | Define calendar-month or other reporting periods and how delayed invoices/adjustments are assigned. |
| CAC-03: Channel/campaign attribution | Spend linked to acquisition channel and, where available, campaign | Needed for channel- or campaign-level CAC rather than only a blended measure. | Capture a stable channel/campaign identifier on spend records and define how shared costs are allocated. |
| CAC-04: Cost scope | Included sales and marketing cost categories | Different cost scopes produce different CAC figures. | Approve whether CAC includes media, agency, creative, tools, sales labor, commissions, and allocated overhead; document exclusions. |
| CAC-05: Currency and normalization | Currency code and conversion basis for non-reporting-currency amounts | Prevents combining incomparable monetary amounts. | Store currency per spend record and document exchange-rate source/date if conversion is required. |
| CAC-06: Customer acquisition denominator rule | Agreed definition of an acquired customer and attribution window | Ensures the denominator matches spend timing and scope. | Confirm whether acquisition is account signup, first paid start, or another event; count distinct accounts and define treatment of trials, reactivations, and duplicate channel touches. |

## Available but insufficient fields

- `accounts.referral_source` supplies a category, not an expenditure amount or campaign cost.
- Account and first-paid subscription dates can support a candidate new-customer count, but do not supply the missing spend numerator or prove a marketing attribution window.
- `subscriptions.mrr_amount` and `arr_amount` are revenue measures, not acquisition costs.
- `churn_events.refund_amount_usd` is a refund field and is not marketing/sales acquisition expenditure.

## Action and reporting control

1. Request an acquisition-spend export or ledger from the Marketing/Finance owner with the fields above.
2. Obtain approval for the CAC cost scope, customer-acquisition event, period alignment, and channel/campaign allocation rules.
3. Reconcile imported spend to its source before calculating CAC.
4. Until those inputs and definitions are approved, report CAC as **not calculable from current sources**. Do not backfill or infer spend from referrals, customer counts, subscription revenue, churn refunds, or external benchmarks.

**Owner:** Marketing/Finance data owner — to be assigned


