---
title: POS Item Sales
order: 30
---

The **POS Item Sales** report shows how each item performed at the POS over the selected period — quantity sold, value, average price, return rate, and share of total sales. Use it for ranging, markdown decisions, and reorder planning.

## Who uses it

- Buyers deciding which items to restock or discontinue.
- Managers reviewing category performance.
- Sales teams identifying best-sellers and slow movers.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **From Date** | Date | ✓ | Start of the period. |
| **To Date** | Date | ✓ | End of the period. |
| **Company** | Link → Company | — | Limits to one legal entity. |
| **POS Profile** | Link → POS Profile | — | Limits to one terminal. |
| **Item Group** | Link → Item Group | — | Limits to one item group (`sii.item_group = %(item_group)s`). |
| **Item Code** | Link → Item | — | Limits to a single item. |
| **Limit** | Int | — | If set, truncates the result to the top-N items by `total_sales` after ranking. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Item Code** | `item_code` | Link → Item | ERPNext item code. |
| **Item Name** | `item_name` | Data | Item name as on the Sales Invoice line. |
| **Item Group** | `item_group` | Link → Item Group | Item category from the invoice line. |
| **Qty Sold** | `qty_sold` | Float | Sum of `qty` from non-return invoice lines. |
| **UOM** | `stock_uom` | Link → UOM | Stock unit of measure. |
| **Total Sales** | `total_sales` | Currency | Sum of `amount` (line-level net) from non-return lines. |
| **% of Total** | `sales_percentage` | Percent | `total_sales / grand_total_all_items * 100`. |
| **Avg Price** | `avg_price` | Currency | `total_sales / qty_sold`. Zero when `qty_sold = 0`. |
| **Transaction Count** | `transaction_count` | Int | Number of distinct invoices that included this item (counts both sales and returns). |
| **Returns** | `return_qty` | Float | Sum of `ABS(qty)` from return invoice lines for this item. |

Results are ordered by `total_sales DESC` before the optional limit is applied.

## How numbers are calculated

A single SQL query joins `tabSales Invoice Item` to `tabSales Invoice`:

```sql
SELECT
    sii.item_code,
    sii.item_name,
    sii.item_group,
    sii.stock_uom,
    SUM(CASE WHEN si.is_return = 0 THEN sii.qty ELSE 0 END) as qty_sold,
    SUM(CASE WHEN si.is_return = 1 THEN ABS(sii.qty) ELSE 0 END) as return_qty,
    SUM(CASE WHEN si.is_return = 0 THEN sii.amount ELSE 0 END) as total_sales,
    COUNT(DISTINCT si.name) as transaction_count
FROM `tabSales Invoice Item` sii
INNER JOIN `tabSales Invoice` si ON si.name = sii.parent
WHERE si.docstatus = 1 AND si.is_pos = 1 ...
GROUP BY sii.item_code, sii.item_name, sii.item_group, sii.stock_uom
ORDER BY total_sales DESC
```

`sales_percentage` and `avg_price` are computed in Python after the query. The `total_sales` used for `sales_percentage` is the sum across the full result set before the `limit` filter is applied — so percentages always add up to 100% even if you request only the top 10 items.

## Chart

A bar chart of the top-10 items by `total_sales` (truncated at 20 characters in the label). The chart does not respond to the **Limit** filter.

## Report summary (KPI cards)

| Card | Value |
|---|---|
| Unique Items Sold | Count of distinct item codes in the result |
| Item Groups | Count of distinct item groups |
| Total Qty Sold | Sum of `qty_sold` |
| Total Sales | Sum of `total_sales` (green) |
| Top Item | `item_name` of the first (highest-sales) row |
| Top Item Sales | `total_sales` of the top item |
| Total Returns | Sum of `return_qty` (red) |
| Avg Items/Transaction | `total_qty_sold / total_transactions` |

## Screenshot

![POS Item Sales](../images/pos-item-sales-01-report.png)

## Export and scheduling

Use **Actions → Export** (Excel/CSV). Schedule via **Auto Email Report**.
