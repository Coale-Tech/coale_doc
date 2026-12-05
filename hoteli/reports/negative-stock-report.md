---
title: Negative Stock Report
order: 150
---

The Negative Stock Report lists every item and warehouse combination whose book quantity is below zero, with the valuation rate and the resulting stock value. A negative balance means more stock was issued or sold than was received into that warehouse on the books, usually because purchase receipts, transfers or stock counts were posted late. Store managers and accountants use it before a stock count or month end to find the items that need a receipt, a transfer or a reconciliation. Open it at `/desk/query-report/Negative Stock Report`.

![Negative Stock Report listing items with negative quantity, valuation rate and stock value, with a total row](../images/negative-stock-report-01-report.png)

## Roles

Stock User, Stock Manager, Accounts Manager, Auditor, System Manager. The report reads **Bin** records (one per item and warehouse) and is a query report with a total row.

## Filters

The report has no filters. It always lists the whole site. Use the column filters in the table header, or the **Group By** option under the settings menu, to narrow it by warehouse or item.

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Item | `item_code` | Link (Item) | Item code. |
| Item Name | `item_name` | Data | Name of the item. |
| Warehouse | `warehouse` | Link (Warehouse) | Warehouse holding the negative balance. |
| Qty | `actual_qty` | Float | Current book quantity (below zero). |
| UOM | `stock_uom` | Link (UOM) | Stock unit of measure of the item. |
| Valuation Rate | `valuation_rate` | Currency | Valuation rate recorded on the Bin. |
| Stock Value | `stock_value` | Currency | Value of the negative stock recorded on the Bin (a negative amount). |

## How the numbers are calculated

- A row is included for each Bin whose **Qty** is below zero. Items with zero or positive stock never appear.
- All columns are read from the Bin and the Item. The report adds no calculation of its own.
- Rows are ordered by **Stock Value**, lowest first, so the largest negative value is at the top.
- The **Total** row at the bottom adds up Qty and Stock Value across all rows. Read the total of Qty only when every row uses the same unit; the total of Valuation Rate has no meaning and can be ignored.

## Export and print

Use **Actions > Export** for CSV or Excel, or the printer icon for a PDF. The report prints as shown on screen. The query has a 120 second timeout.

## Related pages

- [Repack Yield Report](repack-yield-report.md), [User Warehouse Assignment](../reference/user-warehouse-assignment.md).
- [Chef dashboard and production](../workflows/chef-dashboard-and-production.md), [Chef Settings](../reference/chef-settings.md).
