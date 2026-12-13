---
title: Revenue and customers
order: 30
---

This dashboard (**Revenue & Customers**, route `/nakhoda/revenue-customers-intelligence`) joins what used to be separate Sales, Customer Intelligence and Customer 360 pages. The old addresses `/customer-intelligence`, `/customer-360` and `/sales-intelligence` redirect here. It answers: how much did we sell, at what margin, who buys, who is about to stop, and what should the sales team do next.

![Revenue and Customers dashboard with net sales, gross margin, days sales outstanding and net sales by month](../images/revenue-and-customers-01-overview.png)

## Who uses it

Sales managers, credit controllers and account managers.

## Filters

One period picker (`DEFAULT_DATE_RANGES`, server `date_filter`, default 12m). Values: 7d, 30d, 90d, 3m, 24m, 1y to 3y, ytd, fy, all, or `custom:<start>:<end>`.

## Tabs

The tabs form two groups.

| Group | Tabs |
|---|---|
| Revenue | Revenue overview, Cash vs credit, Sales reps, Margins, Forecasts, Attribution |
| Customers | Customer overview, Customers, Geography, Cohorts, Patterns, Rankings, Actions |

### Revenue

All revenue figures read submitted Sales Invoices. `calculate_revenue_metrics` aggregates in the database.

| Figure | Computation |
|---|---|
| Total revenue, net sales | Sum of `base_net_total` (base currency, before tax) |
| Transactions | Count of invoices that are not returns. Returns are excluded from counts |
| Unique customers | Distinct customers on those invoices |
| Average order value | Revenue divided by transactions |
| Daily, weekly, monthly series | Grouped from the same invoices. A month only partly inside the window is flagged by `_is_partial` |
| Days sales outstanding (DSO), "Collection period (DSO)" | Open invoice balance divided by average daily billing; see [Finance](finance.md). Shown against the target `DSO_TARGET`. A window with no billing gives `no_billing_dso` |
| Cash sales and Credit sales | Shown on the **Cash vs credit** tab. Definition not traced |
| Fulfilment rate | Shown on the Revenue tabs. Definition not traced |
| Gross margin %, Blended gross margin % | Shown on **Margins**. Definition not traced |
| Sales reps | Team net sales and reps, plus the best rep's gross margin |
| Peak month, Trough month | The highest and lowest months in the window |
| Attribution | "Net sales, share, gross profit, gross margin %, orders and average order value by lead source". Also "Quote-to-order conversion and why deals are lost" and "Lost quotes by reason" |

> **Unverified:** the definitions of Cash sales and Credit sales, Fulfilment rate and the two gross margin figures were read from panel labels, not from the function bodies.

**Forecast.** `sales_forecasting` fits a Holt-Winters model, or a linear trend (`_linear_trend_forecast`) when the data is too short. At least 7 daily samples (`MIN`) are needed; with fewer, the forecast falls back to the historical mean. The panel shows lower and upper bounds, a **Forecast reliability** word, **Retrain forecast** and "Forecast recomputed", and the horizon in days (default 30). Errors show "Model error". The forecast is recomputed fresh from the database on each request, with no model cache; `train_forecast_models` is kept only for backward compatibility.

### Customers

Computed in `intelligence/customer.py` over the same window.

| Figure | Computation |
|---|---|
| RFM segments | `compute_rfm_segmentation` scores recency, frequency and monetary value; `_rfm_assign` and `_classify_rfm` name the segments |
| CLV class | `_classify_clv` (thresholds not traced) |
| Churn risk | `_rule_based_churn_score(recency_days, order_count, lifespan_days, frequency_trend)`, classified by `_classify_churn`. It is a rule score, not a fitted model |
| Health score | Weighted mean with 0.20 for each of revenue, engagement, payment, longevity and growth (`_composite_health_score`). `payment_score = 100 - average days to pay` |
| Geography | `_geographic_analysis` by territory |
| Pareto | `_pareto_analysis` |
| Cohorts | Retention by month since first purchase (`_cohort_analysis`) |
| Patterns | Orders by day of week, month of year and quarter |
| Quotation conversion | `_quotation_conversion` |

## Customer detail

Selecting a customer opens `/nakhoda/customer/:customerId` (endpoint `nakhoda.api.intelligence.customer.get_customer_detail`). Tabs: Profile, Purchases, CLV analysis, Recommendations, Risk assessment.

| Block | Content |
|---|---|
| Header figures | Lifetime net sales, Orders, Predicted CLV (12m) |
| Recommendations | Next best actions, Cross-sell recommendations. With none: "No actions recommended at this time: no rule flagged this customer." |
| Risk assessment | Churn risk assessment, Health score and its components |
| Payment behaviour | Average days to pay, outstanding amount, payment score, overdue invoices |
| Credit | Recommended credit limit. "Limit minus outstanding" is expected monthly sales times a repayment factor, rounded |

> **Unverified:** the exact credit-limit formula is described in the UI text (`CustomerDetail.vue`, around lines 740 to 790); the constants were not copied here.

## Permissions

`authorize_dashboard("sales")` and the customer equivalent require read on every DocType the page is built from, and `frappe.has_permission("Sales Invoice", "read", throw=True)` guards the data. Rows are limited to your permitted companies.

## Export and scheduling

No page-level export. The figures feed the [Executive dashboard](executive-dashboard.md) and the sales and customer chat agents.
