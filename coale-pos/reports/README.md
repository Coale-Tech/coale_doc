---
title: Reports
order: 50
---

Coale POS ships six Script Reports for analysing POS sales and sessions. All reports live under **POS Dashboard → Reports** in the Desk sidebar and query the standard `Sales Invoice`, `Sales Invoice Payment`, and `POS Closing Entry` tables.

## Available reports

| Report | Purpose |
|---|---|
| [POS Daily Sales Summary](./pos-daily-sales-summary.md) | Day-by-day sales totals with payment-method breakdown and returns. |
| [POS Hourly Trends](./pos-hourly-trends.md) | Sales volume and transaction count by hour of day for staffing analysis. |
| [POS Item Sales](./pos-item-sales.md) | Top-selling items by value and quantity. |
| [POS Payment Analysis](./pos-payment-analysis.md) | Payment method usage, amounts, and cash vs. digital split. |
| [POS Sales by Profile](./pos-sales-by-profile.md) | Pivot matrix: rows = mode of payment, columns = POS Profile. |
| [POS Session Reconciliation](./pos-session-reconciliation.md) | Session-level cash reconciliation, expected vs. counted, and variances. |

## Common filters

Most reports accept:

- **From Date / To Date** — required; defaults to today if empty.
- **Company** — filters to a single legal entity.
- **POS Profile** — filters to one terminal or store.

Additional filters vary by report and are documented on each report's page.

## Roles with access

The reports grant access to: **System Manager**, **Accounts Manager**, **Sales Manager**, **Stock User**. They do **not** grant access to **POS Cashier** or **POS Manager** by default; add those roles in the Report permissions if needed.

## Scheduling and export

All reports support **Export to Excel/CSV** via the Actions menu. To schedule a periodic email delivery, use Frappe's standard **Auto Email Report** feature: **Desk → Auto Email Report → New**, select the report, set a schedule, and enter recipient emails.
