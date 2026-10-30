---
title: POS Daily Sales Summary
order: 10
---

The **POS Daily Sales Summary** report provides a day-by-day view of all POS sales within the selected date range. It is the standard end-of-day finance review for store managers and accountants.

## Who uses it

- Store managers reviewing daily performance.
- Accountants reconciling daily cash and M-Pesa receipts.
- Finance teams comparing periods.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **From Date** | Date | ✓ | Start of the reporting period. |
| **To Date** | Date | ✓ | End of the reporting period. |
| **Company** | Link → Company | — | Limits the report to one legal entity. If empty, includes all companies. |
| **POS Profile** | Link → POS Profile | — | Limits the report to one terminal. If empty, includes all POS profiles. |
| **User** | Link → User | — | Filters to a single cashier (`si.owner = %(user)s`). |

The report raises `frappe.throw` if `from_date > to_date`.

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Date** | `posting_date` | Date | Posting date of the invoices. One row per day. |
| **Total Invoices** | `invoice_count` | Int | Count of distinct submitted POS invoices (`docstatus = 1`, `is_pos = 1`). Includes both sales and return invoices. |
| **Gross Sales** | `gross_sales` | Currency | Sum of `grand_total` for non-return invoices only (`is_return = 0`). |
| **Returns** | `returns` | Currency | Sum of `ABS(grand_total)` for return invoices (`is_return = 1`). |
| **Net Sales** | `net_sales` | Currency | Gross Sales − Returns (computed as `SUM(CASE WHEN is_return=0 THEN grand_total ELSE -ABS(grand_total) END)`). |
| **Cash** | `cash_amount` | Currency | Total paid via payment methods whose name contains "cash" (case-insensitive). Non-return invoices only. |
| **Card** | `card_amount` | Currency | Total paid via methods whose name contains "card", "visa", or "master". Non-return invoices only. |
| **M-Pesa** | `mpesa_amount` | Currency | Total paid via methods whose name contains "mpesa" or "m-pesa". Non-return invoices only. |
| **Other** | `other_amount` | Currency | All other payment methods not captured in Cash, Card, or M-Pesa. |
| **Avg Transaction** | `avg_transaction` | Currency | `net_sales / invoice_count`. |

## How numbers are calculated

The report uses two SQL queries:

**Query 1** — daily totals from `tabSales Invoice` grouped by `posting_date`.

**Query 2** — payment breakdown from `tabSales Invoice Payment` joined to `tabSales Invoice`, grouped by `posting_date` and `mode_of_payment`.

The two result sets are merged in Python. Payment method classification is done by string-matching the `mode_of_payment` name:

```python
if "cash" in mode:        → cash_amount
elif "card" or "visa" or "master" in mode:  → card_amount
elif "mpesa" or "m-pesa" in mode:  → mpesa_amount
else:                      → other_amount
```

> **Known issue:** Payment methods that contain none of the above keywords (e.g. "Bank Transfer", "Cheque", "Store Credit") land in `other_amount`. There is no way to change this mapping without modifying the report script.

## Chart

An axis-mixed chart shows **Net Sales** as bars and **Invoice Count** as a line, sorted in chronological order. The chart shows only the rows returned by the current filter — scroll to the bottom of the report to see it.

## Report summary (KPI cards)

The report summary row shows eight cards:

| Card | Value |
|---|---|
| Total Invoices | Sum of `invoice_count` |
| Gross Sales | Sum of `gross_sales` |
| Returns | Sum of `returns` (red indicator) |
| Net Sales | Sum of `net_sales` (green indicator) |
| Daily Average | `net_sales / number_of_days_in_range` |
| Cash Total | Sum of `cash_amount` |
| Card Total | Sum of `card_amount` |
| M-Pesa Total | Sum of `mpesa_amount` |

The daily average uses the number of calendar days in the selected range (`date_diff(to_date, from_date) + 1`), not the number of days with sales, so it can appear low for sparse periods.

## Screenshot

![POS Daily Sales Summary](../images/pos-daily-sales-summary-01-report.png)

The screenshot above shows the report for the sandbox site (01-01-2026 to 30-10-2026): 22 invoices, Gross Sales KES 29,400, Returns KES 1,200, Net Sales KES 28,200. The chart shows sales concentrated on four dates in September 2026.

## Export and scheduling

Use **Actions → Export** to download to Excel or CSV. For scheduled delivery configure **Auto Email Report** in the Desk.
