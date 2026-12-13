---
title: Risk
order: 130
---

The Risk dashboard (route `/nakhoda/risk-intelligence`) rolls credit, payables, cash flow, operational and compliance exposure into one score, then lets you drill into each. It reads Sales and Purchase Invoices, the General Ledger, stock and supplier delivery history.

## Who uses it

Finance directors, credit controllers and internal audit.

## Filters

None are applied. The endpoint `risk_intelligence(refresh, date_filter="12m")` accepts a `date_filter` but the cache key `insights_ml_risk_intelligence` does not include it, and the window is the last 12 months. Use **Refresh** to recompute.

## Overall score

The overall score is the weighted mean of the components that could be measured, re-normalised over those present (`WEIGHTS`):

| Component | Weight |
|---|---|
| Credit | 0.30 |
| Cash flow | 0.30 |
| Operational | 0.25 |
| Compliance | 0.15 |

Bands (`RISK_THRESHOLDS`): **low** 0 to 25, **medium** 26 to 50, **high** 51 to 75, **critical** 76 to 100. Empty state: "No risk scores yet" with "Scores appear once the last 12 months hold invoices and ledger entries."

## Tabs

| Tab | Content |
|---|---|
| Overview | Exposure (receivables and payables), risk components with weight and contribution, a heat map (likelihood against impact), customers by risk tier, **Needs attention** |
| Credit risk | Total receivables, overdue over 30 days, high and critical customers, average days overdue, per-customer scores (weighted exposure, average and maximum overdue days), receivables ageing, overdue-days trend |
| Payables risk | Total payables, high-risk suppliers, average days overdue, overdue 90+ days, supplier risk scores, payables ageing |
| Cash flow risk | Liquid cash, runway in months, working capital ratio, top customer share (revenue concentration), cash balance actual and forecast with bounds. "The forecast is below zero from {date}" when it applies |
| Operational risk | Stockout rate, remaining stock value, suppliers delivering late, invoice error rate, inventory risk by item group, delivery reliability and process indicators |
| Compliance risk | See the mismatch below |
| Predictive analytics | Forecast change, high-risk customers, invoice-day anomalies, early warnings, payment-delay risk forecast |
| Ledger anomalies | The `gl_anomaly` model; needs 500 or more ledger entries in the window. See [Machine learning](machine-learning.md) |

Specific rules visible in code:

- Supplier delay score: `min(100, delay_avg / 30 x 50 + cancel_rate x 50)`.
- A critical cash alert has severity `critical` when cash is under 500,000 and `high` otherwise. This number is hard-coded in `risk_intelligence.py`.
- Anomaly severity is `medium` when `abs(v - mean) < 3 x std`, otherwise `high`.

> **Code mismatch:** the **Compliance risk** tab reports GST compliance (GSTR-1, GSTR-3B, e-invoice coverage, pending value), document completeness, and GST and PAN registration. That is India-specific. See [Tax](tax.md).

> **Unverified:** the `critical` anomaly severity branch (around line 1696 of `risk_intelligence.py`) was not examined, and the per-customer score weights were not traced.

## Permissions

Read on Sales Invoice (`frappe.has_permission("Sales Invoice", "read")`). Without access: "Ask an administrator for risk read access."
