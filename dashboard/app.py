
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio
import streamlit as st


# ==================================================
# 1. CONFIGURATION
# ==================================================

ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data" / "processed"

st.set_page_config(
    page_title="SaaS Revenue Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

pio.templates.default = "plotly_white"


# ==================================================
# 2. PROFESSIONAL DASHBOARD THEME
# ==================================================

st.markdown("""
<style>
    .stApp {
        background-color: #F5F7FB;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1500px;
    }

    [data-testid="stSidebar"] {
        background-color: #14213D;
    }

    [data-testid="stSidebar"] * {
        color: #FFFFFF;
    }

    h1 {
        color: #14213D;
        font-weight: 750;
    }

    h2, h3 {
        color: #243B64;
        font-weight: 650;
    }

    [data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #E5EAF5;
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 2px 8px rgba(20, 33, 61, 0.05);
    }

    [data-testid="stMetricLabel"] {
        color: #64748B;
        font-size: 14px;
        font-weight: 600;
    }

    [data-testid="stMetricValue"] {
        color: #14213D;
        font-size: 27px;
        font-weight: 750;
    }

    [data-testid="stPlotlyChart"] {
        background-color: #FFFFFF;
        border: 1px solid #E5EAF5;
        border-radius: 12px;
        padding: 10px;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid #E5EAF5;
        border-radius: 10px;
    }

    hr {
        border-color: #E2E8F0;
    }

    [data-testid="stAlert"] {
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. DATA LOADING FUNCTIONS
# ==================================================

@st.cache_data
def load_csv(relative_path):
    path = DATA_DIR / relative_path

    if not path.exists():
        return pd.DataFrame()

    return pd.read_csv(path)


def numeric(df, columns):
    for column in columns:
        if column in df.columns:
            df[column] = pd.to_numeric(
                df[column], errors="coerce"
            )
    return df


def format_amount(value):
    if pd.isna(value):
        return "N/A"
    return f"{value:,.0f}"


def format_percent(value):
    if pd.isna(value):
        return "N/A"
    return f"{value:,.1f}%"


def show_missing_message(name):
    st.warning(
        f"{name} is unavailable. "
        "Please check the corresponding processed CSV file."
    )


# ==================================================
# 4. LOAD PROJECT DATASETS
# ==================================================

kpis = load_csv("monthly_kpis.csv")
mrr = load_csv("monthly_mrr.csv")
retention = load_csv("cohort_retention_matrix.csv")
plan_retention = load_csv("cohort_retention_by_plan.csv")
segments = load_csv("customer_segments.csv")
ltv = load_csv("customer_revenue_ltv_inputs.csv")
revenue_retention = load_csv("revenue_retention_summary.csv")
lifecycle = load_csv("churn/monthly_lifecycle_churn.csv")


# Convert numerical columns

kpis = numeric(kpis, [
    "total_mrr_source_amount",
    "arr_source_amount",
    "mrr_growth_source_amount",
    "mrr_growth_pct",
    "active_subscriptions",
    "active_accounts_all",
    "active_paid_accounts",
])

mrr = numeric(mrr, [
    "mrr_source_amount",
    "arr_source_amount",
    "active_subscriptions",
    "active_accounts_all",
])

retention = numeric(
    retention,
    [f"month_{i}" for i in range(24)] + ["cohort_size"],
)

plan_retention = numeric(
    plan_retention,
    [f"month_{i}" for i in range(24)] + ["cohort_size"],
)

ltv = numeric(ltv, [
    "ltv_estimate",
    "observed_revenue_source_amount",
    "total_observed_revenue_source_amount",
    "average_active_month_mrr_source_amount",
    "observed_active_months",
])

revenue_retention = numeric(revenue_retention, [
    "opening_mrr_source_amount",
    "closing_mrr_from_opening_customer_base_source_amount",
    "expansion_mrr_source_amount",
    "contraction_mrr_source_amount",
    "churned_mrr_source_amount",
    "grr_pct",
    "nrr_pct",
    "opening_base_customers",
])

lifecycle = numeric(lifecycle, [
    "opening_paid_accounts",
    "closing_paid_accounts",
    "opening_mrr",
    "closing_mrr",
    "accounts_with_candidate_churn_events",
    "unique_lost_accounts",
    "customer_churn_rate",
    "churned_mrr",
    "contraction_mrr",
    "expansion_mrr",
    "reactivated_mrr",
    "gross_revenue_churn_rate",
    "net_revenue_churn_rate",
])


# ==================================================
# 5. SIDEBAR NAVIGATION
# ==================================================

st.sidebar.title("📊 SaaS Analytics")
st.sidebar.caption("Revenue & Subscription Intelligence")

page = st.sidebar.radio(
    "Navigate",
    [
        "Revenue Overview",
        "Subscription Lifecycle",
        "Customer Retention",
        "Growth Insights",
    ],
)

st.sidebar.divider()
st.sidebar.caption("Data source: Processed project CSV files")
st.sidebar.caption("Currency: Source amount units")
st.sidebar.caption("Reporting period: 2023–2024")


# ==================================================
# PAGE 1: REVENUE OVERVIEW
# ==================================================

if page == "Revenue Overview":

    st.title("Revenue Overview")
    st.write(
        "Monitor monthly recurring revenue, annual recurring "
        "revenue and subscription performance."
    )

    if kpis.empty:
        show_missing_message("Monthly KPI dataset")
        st.stop()

    kpis["report_month"] = pd.to_datetime(
        kpis["report_month"], errors="coerce"
    )

    kpis = kpis.dropna(subset=["report_month"])
    kpis = kpis.sort_values("report_month")

    if kpis.empty:
        st.warning("No valid reporting months found.")
        st.stop()

    # Reporting period filter

    st.subheader("Reporting Period")

    min_date = kpis["report_month"].min().date()
    max_date = kpis["report_month"].max().date()

    date_range = st.date_input(
        "Select reporting period",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
        key="revenue_date_filter",
    )

    if isinstance(date_range, (tuple, list)) and len(date_range) == 2:

        start_date, end_date = date_range

        filtered_kpis = kpis[
            (kpis["report_month"].dt.date >= start_date)
            & (kpis["report_month"].dt.date <= end_date)
        ].copy()

    else:
        filtered_kpis = kpis.copy()

    if filtered_kpis.empty:
        st.warning("No data available for the selected period.")
        st.stop()

    latest = filtered_kpis.iloc[-1]

    previous = (
        filtered_kpis.iloc[-2]
        if len(filtered_kpis) > 1
        else None
    )

    # KPI cards

    st.divider()
    st.subheader("Key Performance Indicators")

    col1, col2, col3, col4 = st.columns(4)

    mrr_growth = latest.get("mrr_growth_source_amount")

    col1.metric(
        "Monthly Recurring Revenue",
        format_amount(latest.get("total_mrr_source_amount")),
        format_amount(mrr_growth)
        if pd.notna(mrr_growth) else None,
    )

    col2.metric(
        "Annual Recurring Revenue",
        format_amount(latest.get("arr_source_amount")),
    )

    col3.metric(
        "Active Subscriptions",
        format_amount(latest.get("active_subscriptions")),
    )

    col4.metric(
        "Active Paid Accounts",
        format_amount(latest.get("active_paid_accounts")),
    )

    st.caption(
        f"Latest snapshot in selected period: "
        f"{latest['report_month'].strftime('%B %Y')}"
    )

    st.divider()

    # MRR trend

    st.subheader("Monthly MRR Trend")

    fig = px.line(
        filtered_kpis,
        x="report_month",
        y="total_mrr_source_amount",
        markers=True,
        labels={
            "report_month": "Reporting Month",
            "total_mrr_source_amount": "MRR (Source Amount)",
        },
    )

    fig.update_traces(
        line=dict(width=3),
        marker=dict(size=7),
    )

    fig.update_layout(hovermode="x unified")

    st.plotly_chart(fig, use_container_width=True)

    # ARR and MRR growth

    left, right = st.columns(2)

    with left:

        st.subheader("Monthly ARR Trend")

        fig = px.area(
            filtered_kpis,
            x="report_month",
            y="arr_source_amount",
            labels={
                "report_month": "Month",
                "arr_source_amount": "ARR (Source Amount)",
            },
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:

        st.subheader("Monthly MRR Growth")

        fig = px.bar(
            filtered_kpis,
            x="report_month",
            y="mrr_growth_source_amount",
            labels={
                "report_month": "Month",
                "mrr_growth_source_amount": "MRR Growth",
            },
        )

        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Monthly KPI Records")

    st.dataframe(
        filtered_kpis,
        use_container_width=True,
        hide_index=True,
    )

    st.caption(
        "Amounts are in source units. The source currency "
        "has not been confirmed."
    )


# ==================================================
# PAGE 2: SUBSCRIPTION LIFECYCLE
# ==================================================

elif page == "Subscription Lifecycle":

    st.title("Subscription Lifecycle")

    st.write(
        "Explore monthly customer activity and candidate "
        "subscription churn indicators."
    )

    if lifecycle.empty:
        show_missing_message("Monthly lifecycle churn dataset")
        st.stop()

    lifecycle["report_month"] = pd.to_datetime(
        lifecycle["report_month"], errors="coerce"
    )

    lifecycle = lifecycle.dropna(
        subset=["report_month"]
    ).sort_values("report_month")

    if lifecycle.empty:
        st.warning("No valid lifecycle records found.")
        st.stop()

    latest = lifecycle.iloc[-1]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Closing Paid Accounts",
        format_amount(latest.get("closing_paid_accounts")),
    )

    col2.metric(
        "Candidate Lost Accounts",
        format_amount(latest.get("unique_lost_accounts")),
    )

    col3.metric(
        "Accounts with Candidate Churn Events",
        format_amount(
            latest.get("accounts_with_candidate_churn_events")
        ),
    )

    st.info(
        "Churn figures are candidate indicators based on the "
        "available event-matching rules. They are not fully "
        "verified customer churn measurements."
    )

    st.divider()

    st.subheader("Paid Account Trend")

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=lifecycle["report_month"],
        y=lifecycle["opening_paid_accounts"],
        name="Opening Paid Accounts",
        mode="lines+markers",
    ))

    fig.add_trace(go.Scatter(
        x=lifecycle["report_month"],
        y=lifecycle["closing_paid_accounts"],
        name="Closing Paid Accounts",
        mode="lines+markers",
    ))

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Candidate Churn and Revenue Indicators")

    available = [
        column for column in [
            "unique_lost_accounts",
            "churned_mrr",
            "contraction_mrr",
            "expansion_mrr",
            "reactivated_mrr",
        ]
        if column in lifecycle.columns
    ]

    if available:

        default_metrics = (
            ["unique_lost_accounts"]
            if "unique_lost_accounts" in available
            else available[:1]
        )

        selected = st.multiselect(
            "Select metrics",
            available,
            default=default_metrics,
        )

        if selected:

            fig = px.line(
                lifecycle,
                x="report_month",
                y=selected,
                markers=True,
            )

            st.plotly_chart(fig, use_container_width=True)

    st.subheader("Monthly Lifecycle Data")

    st.dataframe(
        lifecycle,
        use_container_width=True,
        hide_index=True,
    )


# ==================================================
# PAGE 3: CUSTOMER RETENTION
# ==================================================

elif page == "Customer Retention":

    st.title("Customer Retention")

    st.write(
        "Understand customer cohort behaviour and retention "
        "patterns over time."
    )

    if retention.empty:
        show_missing_message("Cohort retention matrix")
        st.stop()

    st.subheader("Overall Cohort Retention Heatmap")

    retention["cohort_month"] = (
        retention["cohort_month"].astype(str)
    )

    month_columns = [
        column for column in retention.columns
        if column.startswith("month_")
    ]

    if not month_columns:
        st.warning("No monthly retention columns found.")
        st.stop()

    heatmap_data = retention.set_index(
        "cohort_month"
    )[month_columns]

    fig = px.imshow(
        heatmap_data,
        labels={
            "x": "Months Since Acquisition",
            "y": "Customer Cohort",
            "color": "Retention (%)",
        },
        aspect="auto",
        color_continuous_scale="Blues",
        zmin=0,
        zmax=100,
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Blank cells represent unavailable or unobserved cohort "
        "periods. They are not treated as zero retention."
    )

    st.divider()

    st.subheader("Retention by Plan")

    if not plan_retention.empty:

        plans = sorted(
            plan_retention["cohort_plan_tier"]
            .dropna()
            .astype(str)
            .unique()
        )

        if plans:

            selected_plan = st.selectbox(
                "Choose cohort plan",
                plans,
            )

            plan_data = plan_retention[
                plan_retention["cohort_plan_tier"].astype(str)
                == selected_plan
            ]

            available_plan_months = [
                column for column in month_columns
                if column in plan_data.columns
            ]

            if not plan_data.empty and available_plan_months:

                plan_heatmap = plan_data.set_index(
                    "cohort_month"
                )[available_plan_months]

                fig = px.imshow(
                    plan_heatmap,
                    labels={
                        "x": "Months Since Acquisition",
                        "y": "Customer Cohort",
                        "color": "Retention (%)",
                    },
                    aspect="auto",
                    color_continuous_scale="Teal",
                    zmin=0,
                    zmax=100,
                )

                st.plotly_chart(fig, use_container_width=True)

        else:
            st.info("No plan categories are available.")

    st.subheader("Cohort Retention Data")

    st.dataframe(
        retention,
        use_container_width=True,
        hide_index=True,
    )


# ==================================================
# PAGE 4: GROWTH INSIGHTS
# ==================================================

elif page == "Growth Insights":

    st.title("Growth Insights")

    st.write(
        "Explore customer lifetime value, revenue retention "
        "and customer segmentation."
    )

    # ----------------------------------------------
    # CUSTOMER LTV
    # ----------------------------------------------

    st.subheader("Customer Lifetime Value")

    if not ltv.empty:

        valid_ltv = ltv.copy()

        if "ltv_estimate" in valid_ltv.columns:

            valid_ltv["ltv_estimate"] = pd.to_numeric(
                valid_ltv["ltv_estimate"],
                errors="coerce",
            )

            valid_values = valid_ltv["ltv_estimate"].dropna()

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Customer Records",
                f"{len(valid_ltv):,}",
            )

            c2.metric(
                "Customers with LTV Estimate",
                f"{len(valid_values):,}",
            )

            c3.metric(
                "Median LTV Estimate",
                format_amount(valid_values.median())
                if not valid_values.empty else "N/A",
            )

            if "ltv_status" in valid_ltv.columns:

                st.write("LTV Estimate Status")

                st.dataframe(
                    valid_ltv["ltv_status"]
                    .value_counts(dropna=False)
                    .rename_axis("Status")
                    .reset_index(name="Customers"),
                    use_container_width=True,
                    hide_index=True,
                )

            if not valid_values.empty:

                fig = px.histogram(
                    valid_ltv.dropna(
                        subset=["ltv_estimate"]
                    ),
                    x="ltv_estimate",
                    nbins=30,
                    labels={
                        "ltv_estimate":
                        "LTV Estimate (Source Amount)"
                    },
                )

                st.plotly_chart(fig, use_container_width=True)

    else:
        show_missing_message("Customer LTV dataset")

    st.divider()

    # ----------------------------------------------
    # REVENUE RETENTION
    # ----------------------------------------------

    st.subheader("Revenue Retention")

    if not revenue_retention.empty:

        revenue_retention["closing_month"] = pd.to_datetime(
            revenue_retention["closing_month"],
            errors="coerce",
        )

        available_rates = [
            column for column in ["grr_pct", "nrr_pct"]
            if column in revenue_retention.columns
        ]

        if available_rates:

            fig = px.line(
                revenue_retention,
                x="closing_month",
                y=available_rates,
                markers=True,
                labels={
                    "closing_month": "Closing Month",
                    "value": "Rate (%)",
                },
            )

            st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            revenue_retention,
            use_container_width=True,
            hide_index=True,
        )

    else:
        show_missing_message("Revenue retention dataset")

    st.divider()

    # ----------------------------------------------
    # CUSTOMER SEGMENTATION
    # ----------------------------------------------

    st.subheader("Customer Segmentation")

    if not segments.empty:

        if "value_segment" in segments.columns:

            segment_counts = (
                segments["value_segment"]
                .fillna("Unclassified")
                .value_counts()
                .rename_axis("Segment")
                .reset_index(name="Customers")
            )

            col1, col2 = st.columns(2)

            with col1:

                fig = px.pie(
                    segment_counts,
                    names="Segment",
                    values="Customers",
                    hole=0.45,
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True,
                )

            with col2:

                st.dataframe(
                    segment_counts,
                    use_container_width=True,
                    hide_index=True,
                )

        if "country" in segments.columns:

            st.subheader("Customers by Country")

            country_counts = (
                segments["country"]
                .fillna("Unknown")
                .value_counts()
                .head(10)
                .rename_axis("Country")
                .reset_index(name="Customers")
            )

            fig = px.bar(
                country_counts,
                x="Country",
                y="Customers",
            )

            st.plotly_chart(
                fig,
                use_container_width=True,
            )

        st.subheader("Customer Segment Records")

        st.dataframe(
            segments,
            use_container_width=True,
            hide_index=True,
        )

    else:
        show_missing_message("Customer segments dataset")


# ==================================================
# 6. FOOTER
# ==================================================

st.sidebar.divider()
st.sidebar.caption("SaaS Revenue & Subscription Analytics")
st.sidebar.caption("Team Project | 2026")
