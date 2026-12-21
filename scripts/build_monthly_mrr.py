
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

INPUT = ROOT / "data" / "interim" / "subscriptions_clean.csv"
OUTPUT = ROOT / "data" / "processed" / "monthly_mrr.csv"

REQUIRED_COLUMNS = [
    "subscription_id",
    "account_id",
    "start_date",
    "end_date",
    "plan_tier",
    "mrr_amount",
    "arr_amount",
]


def main():
    if not INPUT.exists():
        raise FileNotFoundError(f"Input file not found: {INPUT}")

    df = pd.read_csv(INPUT)

    missing = set(REQUIRED_COLUMNS) - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")

    if df["subscription_id"].isna().any():
        raise ValueError("Missing subscription_id values.")

    if df["subscription_id"].duplicated().any():
        raise ValueError("subscription_id must be unique.")

    df["start_date"] = pd.to_datetime(
        df["start_date"], errors="coerce"
    )
    df["end_date"] = pd.to_datetime(
        df["end_date"], errors="coerce"
    )

    if df["start_date"].isna().any():
        raise ValueError("Invalid or missing start_date values.")

    for col in ["mrr_amount", "arr_amount"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
        if df[col].isna().any():
            raise ValueError(f"Invalid or missing values in {col}.")

    # Reproduce the existing SQL reporting-month range.
    first_month = df["start_date"].min().to_period("M")
    last_month = df["start_date"].max().to_period("M")

    months = pd.date_range(
        first_month.to_timestamp(),
        last_month.to_timestamp(),
        freq="MS"
    )

    results = []

    for month_start in months:
        snapshot_date = (
            month_start + pd.offsets.MonthEnd(0)
        )

        # Provisional SQL rule:
        # start_date <= snapshot_date
        # and (end_date is NULL or end_date >= snapshot_date)
        active = df.loc[
            (df["start_date"] <= snapshot_date)
            & (
                df["end_date"].isna()
                | (df["end_date"] >= snapshot_date)
            )
        ].copy()

        if active.empty:
            continue

        active["plan_normalized"] = (
            active["plan_tier"].astype(str).str.strip().str.lower()
        )

        results.append({
            "report_month": month_start.strftime("%Y-%m-%d"),
            "snapshot_date": snapshot_date.strftime("%Y-%m-%d"),
            "active_subscriptions": active["subscription_id"].nunique(),
            "active_accounts_all": active["account_id"].nunique(),
            "active_paid_accounts": active.loc[
                active["mrr_amount"] > 0, "account_id"
            ].nunique(),
            "mrr_source_amount": active["mrr_amount"].sum(),
            "arr_source_amount": active["arr_amount"].sum(),
            "basic_mrr_source_amount": active.loc[
                active["plan_normalized"] == "basic",
                "mrr_amount"
            ].sum(),
            "pro_mrr_source_amount": active.loc[
                active["plan_normalized"] == "pro",
                "mrr_amount"
            ].sum(),
            "enterprise_mrr_source_amount": active.loc[
                active["plan_normalized"] == "enterprise",
                "mrr_amount"
            ].sum(),
            "source_currency": "unknown",
            "definition_version": (
                "mrr_v1_provisional_inclusive_end_date"
            ),
        })

    result = pd.DataFrame(results)

    if result.empty:
        raise ValueError("No monthly snapshot rows were generated.")

    if result["report_month"].duplicated().any():
        raise ValueError("Duplicate reporting months detected.")

    # Plan-level reconciliation check.
    plan_total = (
        result["basic_mrr_source_amount"]
        + result["pro_mrr_source_amount"]
        + result["enterprise_mrr_source_amount"]
    )

    if not (
        (result["mrr_source_amount"] - plan_total).abs() < 0.000001
    ).all():
        print(
            "WARNING: Some MRR is outside the Basic/Pro/Enterprise "
            "plan categories. Review plan_tier values."
        )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(OUTPUT, index=False)

    print("\nMonthly MRR generation completed.")
    print(f"Reporting months: {len(result)}")
    print(f"First month: {result['report_month'].min()}")
    print(f"Last month: {result['report_month'].max()}")
    print(f"Output: {OUTPUT}")
    print("\nLatest monthly snapshots:")
    print(result.tail().to_string(index=False))


if __name__ == "__main__":
    main()
