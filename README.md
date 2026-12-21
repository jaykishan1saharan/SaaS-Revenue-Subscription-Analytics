# SaaS Revenue & Subscription Analytics

An end-to-end SaaS analytics project focused on subscription revenue, customer churn, retention, customer lifetime value, and business growth.

The project uses the RavenStack dataset, Python, SQL, Supabase PostgreSQL, and an interactive Streamlit dashboard to transform raw subscription data into meaningful business insights.

## Project Overview

The objective is to analyze SaaS business performance through revenue KPIs, subscription lifecycle movements, customer retention, and growth trends.

The project covers four phases:

| Phase | Focus | Status |
|---|---|---|
| Week 1 | Data preparation, quality checks and database setup | Completed |
| Week 2 | MRR, ARR, subscription movements and churn analysis | Completed |
| Week 3 | Cohort retention, revenue retention, LTV and segmentation | Completed |
| Week 4 | Dashboard integration, KPI validation and final reporting | Completed |

## Key Features

- Monthly Recurring Revenue (MRR) and Annual Recurring Revenue (ARR) analysis.
- Monthly subscription and account activity.
- Subscription lifecycle analysis: new, expansion, contraction, churn and reactivation.
- Customer churn and revenue churn analysis.
- Cohort-based customer retention analysis.
- Revenue retention and customer segmentation.
- Customer Lifetime Value (LTV) analysis.
- Interactive dashboard with four analytical sections.
- Business-focused reporting and documentation.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analytics |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| SQL | Data exploration and KPI calculations |
| Supabase PostgreSQL | Relational database |
| Streamlit | Interactive dashboard |
| Plotly | Interactive charts and visualizations |
| Matplotlib / Seaborn | Exploratory data visualization |
| Jupyter Notebook | Exploratory analysis |
| Git & GitHub | Version control and collaboration |

## Dataset Overview

The project uses five RavenStack datasets.

| Dataset | Records |
|---|---:|
| Accounts | 500 |
| Subscriptions | 5,000 |
| Churn Events | 600 |
| Feature Usage | 25,000 |
| Support Tickets | 2,000 |
| **Total** | **33,100** |

Source files:

- `ravenstack_accounts.csv`
- `ravenstack_subscriptions.csv`
- `ravenstack_churn_events.csv`
- `ravenstack_feature_usage.csv`
- `ravenstack_support_tickets.csv`

Raw and temporary datasets may be excluded from Git tracking. Place the required source CSV files in `data/raw/` when running the data-processing workflows locally.

## Project Structure

```text
SaaS-Revenue-Subscription-Analytics/
â”‚
â”œâ”€â”€ data/
â”‚   â”œâ”€â”€ raw/
â”‚   â”œâ”€â”€ interim/
â”‚   â””â”€â”€ processed/
â”‚
â”œâ”€â”€ dashboard/
â”‚   â”œâ”€â”€ app.py
â”‚   â””â”€â”€ components/
â”‚       â””â”€â”€ __init__.py
â”‚
â”œâ”€â”€ notebooks/
â”‚
â”œâ”€â”€ sql/
â”‚
â”œâ”€â”€ src/
â”‚   â”œâ”€â”€ analysis/
â”‚   â”œâ”€â”€ churn_metrics.py
â”‚   â”œâ”€â”€ cohort_analysis.py
â”‚   â”œâ”€â”€ revenue_retention.py
â”‚   â””â”€â”€ database.py
â”‚
â”œâ”€â”€ scripts/
â”‚
â”œâ”€â”€ docs/
â”‚
â”œâ”€â”€ reports/
â”‚
â”œâ”€â”€ presentation/
â”‚
â”œâ”€â”€ requirements.txt
â”œâ”€â”€ .gitignore
â””â”€â”€ README.md
```

## Dashboard

The project includes an interactive dashboard developed using **Streamlit and Plotly**.

It contains four main analytical sections:

### 1. Revenue Overview
- MRR and ARR overview.
- Active subscriptions and accounts.
- Monthly MRR trends.
- Revenue growth analysis.
- Plan-wise MRR distribution.
- Reporting-period filter.

### 2. Subscription Lifecycle
- New subscriptions.
- Expansion and contraction.
- Churn and reactivation.
- Subscription movement analysis.

### 3. Customer Retention
- Cohort retention matrix.
- Retention heatmap.
- Plan-wise retention.
- Customer segmentation.
- Revenue retention indicators.

### 4. Growth Insights
- Customer lifetime value analysis.
- Customer growth trends.
- Revenue and customer segments.
- Available acquisition and business insights.

## Key Processed Datasets

Important analytical outputs are stored in `data/processed/`.

| File | Purpose |
|---|---|
| `monthly_mrr.csv` | Monthly MRR and ARR calculations |
| `monthly_kpis.csv` | Consolidated monthly KPI export |
| `cohort_retention_matrix.csv` | Customer cohort retention |
| `cohort_retention_by_plan.csv` | Plan-wise cohort retention |
| `customer_cohort_assignments.csv` | Customer cohort assignments |
| `customer_month_activity.csv` | Monthly customer activity |
| `customer_month_revenue.csv` | Monthly customer revenue |
| `customer_segments.csv` | Customer segmentation |
| `customer_revenue_ltv_inputs.csv` | LTV analysis inputs |
| `revenue_retention_summary.csv` | Revenue retention calculations |
| `churn/monthly_churn_summary.csv` | Monthly churn summary |
| `churn/monthly_lifecycle_churn.csv` | Lifecycle churn indicators |

## Important KPI Definitions and Data Limitations

- MRR is taken from the source `mrr_amount` field. Annual billing amounts are not divided again when MRR is already normalized.
- ARR is analyzed separately using the source `arr_amount` field.
- Customer-level metrics use distinct `account_id`; subscription-level metrics use `subscription_id`.
- Currency information is not confirmed in the source data. Therefore, dashboard values are presented in source units rather than assuming INR or USD.
- Month-end subscription snapshots use the documented date eligibility rules. End-date inclusivity remains a provisional assumption.
- Monthly MRR movement fields are not treated as zero when a complete movement source is unavailable.
- Churn event indicators are treated as candidate events where account-state transitions are not fully verified.
- Future, unobserved cohort periods are kept unavailable rather than incorrectly represented as zero.

These limitations are documented to maintain transparency and avoid overstating analytical conclusions.

## Getting Started

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd SaaS-Revenue-Subscription-Analytics
```

Replace the placeholder with your actual GitHub repository URL.

### 2. Create a Virtual Environment

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Prepare the Data

Place the required RavenStack CSV files in:

```text
data/raw/
```

Ensure the processed datasets required by the dashboard are available in:

```text
data/processed/
```

### 5. Run the Dashboard

From the project root, execute:

```powershell
python -m streamlit run dashboard/app.py
```

Streamlit will start the local application and provide a URL, normally:

```text
http://localhost:8501
```

Open the URL in your browser to explore the dashboard.

## Database

The project uses Supabase PostgreSQL as its relational database.

Main tables include:

- `accounts`
- `subscriptions`
- `churn_events`
- `feature_usage`
- `support_tickets`

The database schema uses primary keys and foreign-key relationships to maintain data integrity.

Never commit database passwords, API keys, or `.env` files to GitHub.

## Team Contributions

| Team Member | Primary Responsibility |
|---|---|
| Jaykishan | Team Lead, KPI definitions, revenue analysis, integration, dashboard coordination and final documentation |
| Yash | Account analysis and customer-related validation |
| Madhupriya | Churn events and feature usage analysis |
| Meghana | Subscription analysis and lifecycle metrics |
| Lav Kumar | Support ticket analysis and relationship mapping |

## GitHub Collaboration Workflow

The project follows a branch-based Git workflow:

1. Team members work on individual branches.
2. Changes are committed and pushed to GitHub.
3. Pull requests are created targeting `main`.
4. The team lead reviews contributions.
5. Approved changes are merged into the main branch.

## Project Outcome

The project brings together data preparation, relational database management, SQL analysis, Python-based KPI development, customer analytics, and interactive dashboard development.

The final deliverable provides a structured view of SaaS revenue performance, subscription lifecycle activity, customer retention, and business growth indicators.

---

**Project:** SaaS Revenue & Subscription Analytics
**Dataset:** RavenStack
**Dashboard:** Streamlit + Plotly
**Database:** Supabase PostgreSQL
**Repository:** GitHub
