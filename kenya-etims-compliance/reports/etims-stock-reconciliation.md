---
title: eTIMS Stock Reconciliation
order: 50
---

# eTIMS Stock Reconciliation

Compares KRA stock movement records in `eTIMS Stock Register Entry` with the ERPNext **Stock Ledger** (`tabStock Ledger Entry`) per item. The report lists items where KRA's in/out quantities and your ledger's in/out quantities differ.

![eTIMS Stock Reconciliation report](../images/etims-stock-reconciliation-01-report.png)

> **Important:** No code in the app creates `eTIMS Stock Register Entry` records. There is no scheduler job or button that pulls KRA stock data into it. Unless you populate that DocType yourself, the KRA side is always empty. Every item with stock movements in the period then appears as `Not in KRA`, with the variance equal to the local quantity.

**Access:** System Manager, Stock Manager.

## Filters

| Filter | Type | Required | Default | Description |
|---|---|---|---|---|
| **From Date** | Date | Yes | Today minus 1 month | Start of the range (KRA `movement_date`, ledger `posting_date`) |
| **To Date** | Date | Yes | Today | End of the movement date range |
| **Branch** | Link → Tax Branch Office | No | — | Restrict to one branch |
| **Status** | Select | No | — | Filter to one status: `Matched`, `Variance`, `Not in KRA` |

If either date is missing, the report returns no rows.

## Columns

| Column | Field | Description |
|---|---|---|
| **Item Code** | `item_code` | ERPNext Item. KRA rows are mapped from the eTIMS item code (`custom_item_code` on enabled Items) to the Item name; unmapped codes are shown as-is |
| **Item** | `item_name` | From the KRA entry, or from the Item for ledger-only rows |
| **Branch** | `branch` | Branch of the KRA entry. Empty for `Not in KRA` rows |
| **KRA In** | `kra_qty_in` | Sum of `quantity` for KRA movement types `02`, `04`, `06` |
| **KRA Out** | `kra_qty_out` | Sum of `quantity` for KRA movement types `11`, `03`, `12`, `13` |
| **Local In** | `local_qty_in` | Sum of positive `actual_qty` in non-cancelled Stock Ledger Entries |
| **Local Out** | `local_qty_out` | Sum of the absolute negative `actual_qty` |
| **Var In** | `variance_in` | `local_qty_in − kra_qty_in` |
| **Var Out** | `variance_out` | `local_qty_out − kra_qty_out` |
| **Status** | `status` | `Matched`, `Variance` or `Not in KRA` |

Movement-type codes as commented in the code: `02` Purchase, `04` Transfer In, `06` Material Receipt (in); `11` Sales, `03` Sales Return, `12` Purchase Return, `13` Transfer Out (out). Other codes are ignored.

> **Note:** The code counts `03` (Sales Return) as an outgoing movement, although a sales return brings stock back in. The report applies the mapping exactly as written.

## Calculation logic

The report calls `run_stock_reconciliation(from_date, to_date, branch)` in `custom_methods/stock_reconciliation_etims.py`. It returns no rows if the eTIMS Stock Register Entry DocType does not exist.

1. **KRA side.** Loads up to 10,000 eTIMS Stock Register Entries with `movement_date` in the range (and `branch` if set), and sums them per item code and branch.
2. **Ledger side.** Sums Stock Ledger Entries with `posting_date` in the range and `is_cancelled = 0`, per item. With a **Branch** filter, only the `default_sales_warehouse` and `default_stores_warehouse` of the branch's active TIS Device Initialization are included. If the device has neither warehouse, all warehouses are included.
3. **Rows for KRA items.** For each KRA item and branch, computes the variances against the ledger totals of the mapped Item.
   - `Matched` when both variances are within 0.01.
   - Otherwise `Variance` when either variance exceeds the larger of 1% of the KRA quantity and 1 unit.
   - Otherwise `Matched`.
4. **Rows for ledger-only items.** Items with movements in the ledger but no KRA entry become `Not in KRA` (items whose in and out are both zero are skipped).
5. **Sort.** Non-matched rows come first, then rows by item code.

The **Status** filter is applied in Python after the comparison. The summary cards and chart therefore count only the rows that pass the filter.

## Summary cards

| Card | Value |
|---|---|
| Total Items | Total rows |
| Matched | Rows with status `Matched` |
| Variance | Rows with status `Variance` |
| Not in KRA | Rows with status `Not in KRA` |
| Total Var In | Sum of absolute `variance_in` for non-Matched rows |
| Total Var Out | Sum of absolute `variance_out` for non-Matched rows |

## Chart

Donut chart showing counts of Matched, Variance, and Not in KRA items.

## Related pages

- [Stock Movements](../workflows/stock-movements.md) — how Stock Entry sends data to KRA
- [eTIMS Purchase Reconciliation](etims-purchase-reconciliation.md) — equivalent report for purchases
