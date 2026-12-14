# Revenue Forecast Feasibility and Baseline Evaluation

**Audit date:** 2026-12-14

## Data suitability

The monthly MRR series was derived from `data/processed/customer_month_revenue.csv` by summing `customer_month_mrr` at each `activity_month`.

| Check | Result |
|---|---|
| Observed period | 2023-01 through 2024-12 |
| Number of monthly observations | 24 |
| Missing calendar months | 0 |
| Mean monthly MRR | 2,592,354 source amount units across the full series |
| First 12-month mean | 432,600 source amount units |
| Last 12-month mean | 4,752,109 source amount units |
| Median month-over-month growth | 22.50% |
| Mean month-over-month growth | 46.48% |
| Coefficient of variation | 112.99% |

The series is strongly positive and volatile, with an approximately 11x difference between the first- and last-year monthly means. This indicates a material level shift/trend rather than a stable seasonal process. It is also not a homogeneous stationary series.

## Forecast decision

Two transparent baselines were evaluated using a chronological holdout:

- Train: 2023-01 through 2024-06
- Holdout: 2024-07 through 2024-12
- Last-observation: repeat the final training-month MRR
- Seasonal-naive: repeat the corresponding month from 12 months earlier

Seasonal-naive is available because the series has 24 months, but the strong trend makes same-month prior-year values poor as forecasts. MAPE was calculated only for non-zero denominators; all six holdout denominators are non-zero.

| Baseline | MAE | MAPE |
|---|---:|---:|
| Last-observation | 3,082,543.33 source amount units | 40.01% |
| Seasonal-naive | 6,143,634.83 source amount units | 89.19% |

The last-observation baseline performed better on this holdout, but neither baseline should be presented as a production forecast. The series is too short for stable annual seasonal modeling and has a sustained structural increase.

## Conclusion

The data supports a transparent historical baseline evaluation, but not a reliable operational forecast. The notebook includes the assessment and baseline backtest. It does not claim that a fitted forecast will generalize.
