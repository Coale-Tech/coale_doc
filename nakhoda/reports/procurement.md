---
title: Procurement
order: 60
---

The Procurement dashboard (route `/nakhoda/procurement-intelligence`) shows what you buy, from whom, how reliably they deliver, and where your supply base is exposed. It reads Purchase Invoices, Purchase Orders, Purchase Receipts and Stock Ledger Entries.

![Procurement dashboard with spend, active suppliers, on-time delivery and monthly spend](../images/procurement-01-overview.png)

## Who uses it

Procurement managers, buyers and finance staff who approve supplier payments.

## Filters

One period picker (`DEFAULT_DATE_RANGES`, server `date_filter`; see [Shared controls](shared-controls.md)) and **Refresh**.

## Tabs

| Tab | Content |
|---|---|
| Spend overview | Spend, invoices and the attention list |
| Supplier performance | Scores and lead times per supplier |
| Purchase analytics | Spend by category and supplier |
| Purchase prices | Unit price movement |
| Risk analysis | Concentration, single-source, overdue |
| Forecasts and planning | Spend forecast |

KPIs: Invoices, Active suppliers, Average invoice, On-time delivery, PO to receipt, Suppliers scored, Average score, Average on-time rate, Average quality rate, Average lead time, Risk score. The attention list covers supplier concentration, overdue payables, pending POs, single-source items, spend dip and uncategorised spend.

## How it is computed

**Supplier score.** A supplier is scored only with at least 2 purchase orders in the window (`MIN_SUPPLIER_POS`). The score is a weighted sum (`_SCORE_WEIGHTS`):

| Component | Weight |
|---|---|
| On-time delivery | 0.40 |
| Quality | 0.30 |
| Lead time | 0.20 |
| Volume | 0.10 |

**Risk score (0 to 100).** The sum of three parts; no spend gives no score.

| Part | Rule | Cap |
|---|---|---|
| Concentration | 15 for each supplier above 30% of window spend | 35 |
| Single source | Spend on single-source items / window spend x 35 | 35 |
| Overdue | Overdue base value / window spend x 30 | 30 |

**Thresholds in the UI.** On-time delivery is good at 90 or more and poor under 70. Risk is good at 30 or less and warns at 60 or less (lower is better). Pending PO ageing marks are 7 and 14 days.

**Forecast.** Needs at least 6 months of data ("Need at least 6 months of data for forecasting"). A category's three-month forecast is its 12-month total / 12 x 3. The forecast history is a fixed 24 months and ignores the period picker.

Footnote: "Months cut from a monthly chart are named in its numbered notes."

> **Unverified:** how the Quality rate is derived was not traced.

## Permissions

`authorize_dashboard("procurement")` requires read on Purchase Invoice, Purchase Invoice Item, Purchase Order, Purchase Receipt, Purchase Receipt Item and Stock Ledger Entry. Without it the page asks you to contact an administrator.

## Export

None on the page.
