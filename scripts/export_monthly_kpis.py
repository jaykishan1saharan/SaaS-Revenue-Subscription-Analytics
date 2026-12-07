"""
Build data/processed/monthly_kpis.csv from the approved Week 2 monthly MRR
and movement outputs. Run from the repository root:

    python scripts/export_monthly_kpis.py

Expected default inputs:
    data/processed/monthly_mrr.csv
    data/processed/monthly_mrr_movements.csv

The script supports common column aliases, validates the monthly grain, and
does not invent missing movement values. Missing movement fields remain NULL.
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"
MRR_CANDIDATES = [
    PROCESSED / "monthly_mrr.csv",
    PROCESSED / "monthly_saas_kpis.csv",
]
MOVEMENT_CANDIDATES = [
    PROCESSED / "monthly_mrr_movements.csv",
    PROCESSED / "monthly_subscription_movements.csv",
]
OUTPUT = PROCESSED / "monthly_kpis.csv"
DEFINITION_VERSION = "week2_provisional_v1"
SOURCE_CURRENCY = "unknown"


def first_existing(paths):
    for path in paths:
        if path.exists():
            return path
    tried = "\n".join(f"  - {p.relative_to(ROOT)}" for p in paths)
    raise FileNotFoundError(
        "Could not find the approved monthly MRR source. Checked:\n" + tried
    )


def pick_column(df, candidates, required=False, label="column"):
    for name in candidates:
        if name in df.columns:
            return name
    if required:
        raise ValueError(
            f"Missing required {label}. Expected one of {candidates}; "
            f"found columns: {list(df.columns)}"
        )
    return None


def numeric_series(df, candidates, default=None, required=False, label="value"):
    col = pick_column(df, candidates, required=required, label=label)
    if col is None:
        return pd.Series(default, index=df.index, dtype="float64")
    return pd.to_numeric(df[col], errors="coerce")


def normalize_monthly_mrr(path):
    df = pd.read_csv(path)
    month_col = pick_column(
        df, ["report_month", "month", "reporting_month"], required=True,
        label="reporting month"
    )
    df["report_month"] = pd.to_datetime(df[month_col], errors="coerce").dt.to_period("M").dt.to_timestamp()
    if df["report_month"].isna().any():
        raise ValueError("Some report_month values could not be parsed as dates.")

    # One aggregate row per reporting month is required for the Power BI KPI fact.
    if df["report_month"].duplicated().any():
        duplicates = df.loc[df["report_month"].duplicated(False), "report_month"].dt.strftime("%Y-%m").tolist()
        raise ValueError(
            "Monthly MRR input is not at one row per month. "
            f"Duplicate months: {sorted(set(duplicates))}. "
            "Aggregate the source to report_month before exporting."
        )

    result = pd.DataFrame({"report_month": df["report_month"]})
    snapshot_col = pick_column(df, ["snapshot_date"], required=False)
    if snapshot_col:
        result["snapshot_date"] = pd.to_datetime(df[snapshot_col], errors="coerce")
    else:
        result["snapshot_date"] = result["report_month"] + pd.offsets.MonthEnd(0)

    mapping = {
        "active_subscriptions": ["active_subscriptions", "active_subscription_count"],
        "active_accounts_all": ["active_accounts_all", "active_accounts"],
        "active_paid_accounts": ["active_paid_accounts", "active_paid_customers", "active_paid_accounts_count"],
        "total_mrr_source_amount": ["mrr_source_amount", "total_mrr_source_amount", "mrr_amount", "total_mrr"],
        "arr_source_amount": ["arr_source_amount", "total_arr_source_amount", "arr_amount", "total_arr"],
        "basic_mrr_source_amount": ["basic_mrr_source_amount", "basic_mrr"],
        "pro_mrr_source_amount": ["pro_mrr_source_amount", "pro_mrr"],
        "enterprise_mrr_source_amount": ["enterprise_mrr_source_amount", "enterprise_mrr"],
    }
    for target, aliases in mapping.items():
        col = pick_column(df, aliases, required=(target == "total_mrr_source_amount"), label=target)
        result[target] = pd.to_numeric(df[col], errors="coerce") if col else pd.NA

    # Preserve source order by month, then calculate growth from consecutive observations.
    result = result.sort_values("report_month").reset_index(drop=True)
    result["mrr_growth_source_amount"] = result["total_mrr_source_amount"].diff()
    previous = result["total_mrr_source_amount"].shift(1)
    result["mrr_growth_pct"] = (
        result["mrr_growth_source_amount"] / previous.where(previous.ne(0))
    ) * 100
    return result


def add_movement_metrics(result, movement_path):
    # Do not substitute zero when no movement source is present.
    movement_fields = {
        "new_mrr_source_amount": ["new_customer_mrr", "new_customer_mrr_source_amount", "new_mrr_source_amount", "new_mrr"],
        "expansion_mrr_source_amount": ["expansion_mrr", "expansion_mrr_source_amount"],
        "contraction_mrr_source_amount": ["contraction_mrr", "contraction_mrr_source_amount"],
        "churned_mrr_source_amount": ["churned_mrr", "churned_mrr_source_amount"],
        "reactivated_mrr_source_amount": ["reactivated_mrr", "reactivated_mrr_source_amount"],
        "unclassified_mrr_source_amount": ["unclassified_mrr", "unclassified_mrr_source_amount", "unclassified_positive_mrr"],
    }
    for target in movement_fields:
        result[target] = pd.NA

    if movement_path is None:
        result["net_mrr_movement_source_amount"] = pd.NA
        return result

    mov = pd.read_csv(movement_path)
    month_col = pick_column(mov, ["report_month", "month", "reporting_month"], required=True, label="movement report month")
    mov["report_month"] = pd.to_datetime(mov[month_col], errors="coerce").dt.to_period("M").dt.to_timestamp()
    if mov["report_month"].isna().any():
        raise ValueError("Movement file contains invalid report_month values.")

    # Sum at month grain. Account-level movement rows are valid inputs here.
    agg = pd.DataFrame({"report_month": sorted(mov["report_month"].dropna().unique())})
    for target, aliases in movement_fields.items():
        col = pick_column(mov, aliases, required=False)
        if col:
            values = pd.to_numeric(mov[col], errors="coerce")
            temp = pd.DataFrame({"report_month": mov["report_month"], target: values})
            grouped = temp.groupby("report_month", as_index=False)[target].sum(min_count=1)
            agg = agg.merge(grouped, on="report_month", how="left")
        else:
            agg[target] = pd.NA

    result = result.merge(agg, on="report_month", how="left", suffixes=("", "_movement"))
    # If the MRR source already had same-named optional fields, prefer the movement export.
    for target in movement_fields:
        alt = f"{target}_movement"
        if alt in result:
            result[target] = result[alt].combine_first(result[target])
            result.drop(columns=[alt], inplace=True)

    # Week 2 bridge: new customer + expansion + reactivation - contraction - churn
    # + explicitly unclassified residual. New-subscription diagnostic MRR is NOT
    # added because the Week 2 review says it overlaps other bridge categories.
    required_bridge = [
        "new_mrr_source_amount", "expansion_mrr_source_amount",
        "contraction_mrr_source_amount", "churned_mrr_source_amount",
        "reactivated_mrr_source_amount"
    ]
    if all(result[c].notna().all() for c in required_bridge):
        unclassified = result["unclassified_mrr_source_amount"].fillna(0)
        result["net_mrr_movement_source_amount"] = (
            result["new_mrr_source_amount"]
            + result["expansion_mrr_source_amount"]
            + result["reactivated_mrr_source_amount"]
            - result["contraction_mrr_source_amount"]
            - result["churned_mrr_source_amount"]
            + unclassified
        )
    else:
        result["net_mrr_movement_source_amount"] = pd.NA
    return result


def main():
    mrr_path = first_existing(MRR_CANDIDATES)
    movement_path = next((p for p in MOVEMENT_CANDIDATES if p.exists()), None)

    result = normalize_monthly_mrr(mrr_path)
    result = add_movement_metrics(result, movement_path)

    result["source_currency"] = SOURCE_CURRENCY
    result["definition_version"] = DEFINITION_VERSION

    ordered = [
        "report_month", "snapshot_date", "active_subscriptions",
        "active_accounts_all", "active_paid_accounts",
        "total_mrr_source_amount", "arr_source_amount",
        "mrr_growth_source_amount", "mrr_growth_pct",
        "new_mrr_source_amount", "expansion_mrr_source_amount",
        "contraction_mrr_source_amount", "churned_mrr_source_amount",
        "reactivated_mrr_source_amount", "unclassified_mrr_source_amount",
        "net_mrr_movement_source_amount", "basic_mrr_source_amount",
        "pro_mrr_source_amount", "enterprise_mrr_source_amount",
        "source_currency", "definition_version"
    ]
    for col in ordered:
        if col not in result:
            result[col] = pd.NA
    result = result[ordered].sort_values("report_month")

    if result["report_month"].duplicated().any():
        raise AssertionError("Export contains duplicate reporting months.")
    if result["total_mrr_source_amount"].isna().any():
        raise AssertionError("Export contains missing total MRR values.")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(OUTPUT, index=False, date_format="%Y-%m-%d")
    print(f"Source MRR: {mrr_path.relative_to(ROOT)}")
    print(f"Source movements: {movement_path.relative_to(ROOT) if movement_path else 'not found (movement fields remain NULL)'}")
    print(f"Exported {len(result)} monthly rows to {OUTPUT.relative_to(ROOT)}")
    print("Currency/unit remains unknown; amounts are labelled as source amount units.")


if __name__ == "__main__":
    main()
