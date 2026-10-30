---
title: POS Hourly Trends
order: 20
---

The **POS Hourly Trends** report aggregates sales across all days in the selected period by hour of the day. Use it to identify peak trading hours, plan staffing levels, and set up promotional campaigns for slow periods.

## Who uses it

- Store managers planning shift rosters.
- Marketing teams identifying the best times for in-store promotions.
- Operations teams evaluating whether opening hours should change.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **From Date** | Date | ✓ | Start of the aggregation period. |
| **To Date** | Date | ✓ | End of the aggregation period. |
| **Company** | Link → Company | — | Limits to one legal entity. |
| **POS Profile** | Link → POS Profile | — | Limits to one terminal. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Hour** | `hour_label` | Data | Display string in the format `HH:00 - HH:59` (e.g. `09:00 - 09:59`). |
| **Invoice Count** | `invoice_count` | Int | Number of distinct submitted POS invoices that were started in this hour (`HOUR(posting_time)`). |
| **Total Sales** | `total_sales` | Currency | Net of sales and returns for invoices in this hour. |
| **Avg Transaction** | `avg_transaction` | Currency | `total_sales / invoice_count` for the hour. |
| **Items Sold** | `items_sold` | Float | Sum of `total_qty` across all invoices in the hour (includes return quantities). |
| **% of Daily Sales** | `sales_percentage` | Percent | This hour's `total_sales` as a percentage of the period total. |

The report always has 24 rows (one per hour, 00:00–23:59) even for hours with no activity; those rows show zeroes.

## How numbers are calculated

A single SQL query groups by `HOUR(si.posting_time)` across all submitted POS invoices (`docstatus = 1`, `is_pos = 1`) in the date range:

```sql
SELECT
    HOUR(si.posting_time) as hour,
    COUNT(DISTINCT si.name) as invoice_count,
    SUM(CASE WHEN si.is_return = 0 THEN si.grand_total ELSE -ABS(si.grand_total) END) as total_sales,
    SUM(si.total_qty) as items_sold
FROM `tabSales Invoice` si
WHERE si.docstatus = 1 AND si.is_pos = 1 ...
GROUP BY HOUR(si.posting_time)
```

After the query, missing hours are filled with zero rows. `sales_percentage` is computed as `total_sales / sum(all_total_sales) * 100`.

The aggregation is across all dates in the range: if Monday 9 AM had 5 sales and Tuesday 9 AM had 3 sales, the "09:00" row shows 8 invoices.

## Chart

An axis-mixed chart limited to business hours (06:00–23:59) shows **Sales Amount** as bars and **Transactions** as a line. Hours 00:00–05:59 are excluded from the chart (still in the table).

## Report summary (KPI cards)

| Card | Value |
|---|---|
| Peak Hour | `hour_label` of the hour with the highest `total_sales` |
| Peak Hour Sales | `total_sales` for the peak hour |
| Total Transactions | Sum of `invoice_count` across all hours |
| Active Hours | Count of hours where `invoice_count > 0` |
| Avg Hourly Sales | `total_sales / active_hours` |

## Screenshot

![POS Hourly Trends](../images/pos-hourly-trends-01-report.png)

## Export and scheduling

Use **Actions → Export**. Schedule recurring delivery via **Auto Email Report**.
