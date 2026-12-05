---
title: Repack Yield Report
order: 160
---

The Repack Yield Report compares what each repack consumed with what the output should have used. A repack turns one bulk item into smaller items, for example a 10 kg beef block into 500 g steaks and 1 kg mince packs. For every target item the report works out how many units of the source item the quantity produced should have taken, compares that with the quantity actually consumed and flags the difference as `Short`, `Over` or `Exact`. Kitchen managers and stock controllers use it to find butchery and portioning losses. The repacks themselves are created from the **Repack** tab of the chef dashboard (see [Chef dashboard and production](../workflows/chef-dashboard-and-production.md)) or as Stock Entries of type Repack. Open the report at `/desk/query-report/Repack Yield Report`.

![Repack Yield Report in Summary view showing a source item, its targets, expected source units, variance and status](../images/repack-yield-report-01-summary.png)

## Roles

Stock User, Stock Manager, Accounts Manager, Auditor, System Manager. The report reads submitted **Stock Entry** records of type Repack and is a script report.

## Filters

| Filter | Fieldname | Type | Default | Mandatory | Description |
|---|---|---|---|---|---|
| From Date | `from_date` | Date | Today minus 1 month | Yes | First posting date of the Stock Entries included. |
| To Date | `to_date` | Date | Today | Yes | Last posting date included. |
| View | `view` | Select | `Summary` | Yes | `Summary` shows one tree per source item. `Transactions` shows one block of rows per Stock Entry. |
| Source Item | `source_item` | Link (Item) | none | No | Limits the report to repack entries that consume this item. Only stock items are offered. |
| Warehouse | `warehouse` | Link (Warehouse) | none | No | Keeps entries that use this warehouse as the source or target warehouse of a row. |
| Company | `company` | Link (Company) | The user's default company | No | Keeps entries of this company. |
| Only Short / Over | `only_short_or_over` | Check | Unticked | No | Hides `Exact` rows and rows without a target. |

There are no dependent filters. The report stops with `From Date and To Date are required` when a date is empty and with `From Date must be on or before To Date` when the dates are in the wrong order.

## Columns

### Summary view

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Item | `item_code` | Link (Item) | Source item at the top level, target items indented below it. |
| Item Name | `item_name` | Data | Name of the item. |
| Role | `role` | Data | `Source` or `Target`. |
| Qty Consumed | `qty_consumed` | Float | On a source row, the quantity consumed in the period. On a target row, the quantity produced. |
| UOM | `uom` | Link (UOM) | Stock unit of measure. |
| Expected Source Units | `expected_portions` | Float | Units of the source item the produced targets should have taken. |
| Variance | `variance_qty` | Float | Expected Source Units minus Qty Consumed. A negative number means more was consumed than expected. |
| Variance % | `variance_pct` | Percent | Variance divided by Expected Source Units, times 100. Shown red at -5 or lower and orange at 5 or higher. |
| Status | `status` | Data | `Short`, `Over`, `Exact` or `No Target` (see below). |
| Source Value | `source_value` | Currency | Value of the consumed source stock. |
| Target Value | `target_value` | Currency | Value of the produced targets. |
| Entries | `entry_count` | Int | Number of Stock Entries that contribute. |

The cards above the table show Source Items, Short, Over, Exact, Source Value, Target Value and Value Yield %. **Value Yield %** is the total target value divided by the total source value of the top-level source items, times 100.

### Transactions view

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Date | `posting_date` | Date | Posting date of the Stock Entry. |
| Stock Entry | `stock_entry` | Link (Stock Entry) | The repack entry. |
| Role | `role` | Data | `Source` or `Target`. |
| Item | `item_code` | Link (Item) | Item of the row. |
| Item Name | `item_name` | Data | Name of the item. |
| Qty | `qty` | Float | Quantity consumed (source) or produced (target). |
| UOM | `uom` | Link (UOM) | Unit of measure. |
| Rate | `valuation_rate` | Currency | Basic rate of the row; when it is empty, the item's trusted valuation rate is used. |
| Value | `value` | Currency | Qty times Rate. |
| Expected Source Units | `expected_portions` | Float | As in the summary view, for this entry. |
| Variance | `variance_qty` | Float | Expected Source Units minus the source quantity consumed. |
| Variance % | `variance_pct` | Percent | Variance divided by Expected Source Units, times 100. |
| Status | `status` | Data | `Short`, `Over`, `Exact` or `No Target`. |
| Warehouse | `warehouse` | Link (Warehouse) | Source or target warehouse of the row. |

In this view the cards show Entries, Short, Over and Exact. For each Stock Entry the source rows come first and the target rows follow, indented.

![Repack Yield Report in Transactions view with Only Short / Over ticked, listing two repack entries](../images/repack-yield-report-02-transactions.png)

## How the numbers are calculated

- **Expected Source Units** is the sum, over the target rows, of the target quantity divided by the target's **Units per Source** (see [Item Repack Target](#item-repack-target)). A target that is itself repacked further is converted back to the original source item through the chain.
- **Variance** is Expected Source Units minus Qty Consumed.
- **Status**: a variance within 0.01 of zero is `Exact`. A positive variance, where less source was consumed than the output needs, is `Over`. A negative variance, where more source was consumed than the output accounts for, is `Short`. A row with no expected value (a target without repack setup) shows `No Target`.
- Worked example from the first image: one block of beef is consumed six times in the period (**Qty Consumed** 6.000). The targets are 3 mince packs (6 packs per block) and 105 steaks (20 steaks per block). Expected = 3 / 6 + 105 / 20 = 0.5 + 5.25 = 5.75 blocks. Variance = 5.75 - 6.000 = -0.25, and -0.25 / 5.75 = -4.35 %, so the status is `Short`. The source and target values are both 48,000.00, so **Value Yield %** is 100.
- Worked example from the second image: an entry that consumes 1 block and produces 16 steaks expects 16 / 20 = 0.80 blocks, so the variance is -0.20 and -25.00 %; an entry that produces 19 steaks expects 0.95, so the variance is -0.05 and -5.26 %.

## Item Repack Target

**Item Repack Target** is the child table behind the **Repack Targets** field (`repack_targets`) on the **Item** form; it tells the system what a source item can be repacked into. The field appears when **Can Be Repacked** (`can_be_repacked`) is ticked on the source item, and each target item points back to its source with **Repacked From** (`repacked_from`). The chef dashboard uses the table to offer the target items of a source item, and this report uses **Units per Source** to calculate the expected consumption.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Target Item | `target_item` | Link | Yes | An item that is marked as repacked from this source item. The list offers only items whose **Repacked From** is the source. Link to **Item**. Shown in the list. |
| Units per Source | `units_per_source` | Float | Yes | Units of this target produced per one unit of the source item. Default `1.0`, 3 decimals. |

Module `hoteli`. Table DocType (no list), editable grid, renaming allowed, track changes is on. Example: the source item `DOCS Beef Block 10kg` has the targets `DOCS Beef Steak 500g` with 20 units per source and `DOCS Beef Mince 1kg` with 6 units per source.

## Export and print

Use **Actions > Export** for CSV or Excel, or the printer icon for a PDF. The summary view exports the indented tree as rows; the report has no total row. The query has a 120 second timeout.

## Related pages

- [Chef dashboard and production](../workflows/chef-dashboard-and-production.md), [Production Log](../reference/production-log.md).
- [Negative Stock Report](negative-stock-report.md), [Chef Settings](../reference/chef-settings.md).
