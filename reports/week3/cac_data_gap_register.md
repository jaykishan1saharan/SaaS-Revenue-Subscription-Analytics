# CAC Data Gap Register

**Status:** Open

**Current conclusion:** Blended and channel/campaign CAC are not calculable.

| Gap ID | Missing input | Why it is required | Minimum collection or decision |
|---|---|---|---|
| CAC-01 | Actual marketing/sales acquisition spend amount | Required numerator for CAC | Acquire an approved ledger or export with the actual amount, not inferred spend |
| CAC-02 | Spend period | Required to align cost and customer acquisition windows | Supply start/end dates or a defined reporting period |
| CAC-03 | Channel/campaign attribution | Required for channel and campaign CAC | Add stable channel/campaign identifiers and allocation rules for shared spend |
| CAC-04 | Cost scope | Prevents incompatible CAC definitions | Decide whether media, agencies, creative, tools, sales labor, commissions, and overhead are included |
| CAC-05 | Currency | Prevents mixing unlike units | Supply currency per spend record and approved conversion rules |
| CAC-06 | Acquisition denominator definition | Prevents mismatch with spend timing | Define acquired customer, trial/paid/reactivation treatment, and attribution window |

## Available fields that are insufficient

- `accounts.referral_source`: channel category only.
- Account signup and first-paid dates: may support a later denominator, but do not supply spend or verified attribution.
- `subscriptions.mrr_amount` and `arr_amount`: revenue measures.
- `churn_events.refund_amount_usd`: refunds, not acquisition cost.

## Required action

1. Obtain an actual spend export or ledger from Marketing/Finance.
2. Approve cost scope, acquisition event, reporting period, and attribution allocation.
3. Reconcile and validate spend before calculating CAC.
4. Until approved spend data exists, report CAC as **not calculable**.
