---
title: Machine learning
order: 140
---

The Machine Learning page (route `/nakhoda/machine-learning`) is a health console for every model the app trains: whether it has run, whether it has enough data, and whether the libraries it needs are installed. Its subtitle is "Every model the app trains, and the runtime it depends on". It trains nothing automatically; a model that lacks data says so instead of producing a number.

## Who uses it

Administrators and analysts who need to know whether a forecast on another page can be trusted.

## What it shows

One row per model, with a status:

| `state` | Meaning |
|---|---|
| `never_trained` | No run yet |
| `trained` | Ran and produced output |
| `blocked_on_data` | The data gate below is not met |
| `error` | The last run failed |

| Key | Model | Kind | Gate |
|---|---|---|---|
| `sales_forecast` | Sales Forecast | Time series | None. A closed-form linear trend over daily sales; 0 forecast rows below 2 days of history |
| `demand_forecast` | Demand Forecast | Time series | Item-level sales history in the last 24 months |
| `lead_conversion` | Lead Conversion | Weighted score | 50+ won and 50+ lost leads |
| `gl_anomaly` | Ledger Anomalies | Anomaly detection | 500+ ledger entries in the window |
| `payment_model` | Payment Default | Weighted score | None. A weighted rule score over invoice and customer signals |
| `product_recommendations` | Product Recommendations | Co-occurrence | 10+ submitted sales invoices with 2+ line items |
| `customer_segmentation` | Customer Segmentation | Segmentation | None. RFM quintile scoring |

Below the models:

- **ML libraries**: availability of pandas, scikit-learn, scipy and statsmodels (via `ensure_dependencies`, cached for an hour).
- **Row counts** by source DocType: "Every module has data behind it."

## Retrain

Click **Retrain** on a row. The row cache is cleared and the model recomputed synchronously through its `scheduler.train_*` trainer. Toasts: "Recomputed", "Recompute failed", "Not enough data", "Could not recompute", "Recomputed with problems".

Some models are rule-based or statistical rather than fitted: the Sales Forecast is a closed-form linear trend, Payment Default and Lead Conversion are weighted scores, and Customer Segmentation is RFM scoring. "Training" for those recomputes figures from current data.

## Endpoints and permissions

All in `nakhoda.api.intelligence.model_ops`:

| Method | Requires |
|---|---|
| `model_health()` | Read on `Nakhoda Intelligence Settings` |
| `retrain(model)` | Write on `Nakhoda Intelligence Settings` |
| `get_ml_detail(metric, filters)` | Read on the settings and on the drilled DocType |
| `lead_conversion(refresh)` | Read on Lead |
| `gl_anomalies(refresh)` | Read on GL Entry |

Without access: "Ask an administrator for model health read access."

`nakhoda.api.intelligence.general` also exposes `get_ml_status`, `run_all_models`, `payment_risk_analysis`, `get_high_risk_invoices`, `demand_forecast`, `get_reorder_alerts`, `product_recommendations`, `recommend_for_item`, `recommend_for_customer` and `recommend_for_cart`.

> **Unverified:** which of those general endpoints have a screen was not verified.

## The ML operations in Ask

Ask can end a pipeline with `forecast`, `detect_anomalies`, `segment` or `score`. These run fresh on each request and persist nothing; see [Query engine and warehouse](../workflows/query-engine-and-warehouse.md).
