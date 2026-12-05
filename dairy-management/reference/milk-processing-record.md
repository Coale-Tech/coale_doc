---
title: Milk Processing Record
order: 150
---

A processing batch such as pasteurization: input and output item, quantities and warehouses, the measured process parameters, and the loss.

**Module:** Processing and Stock. **Kind:** submittable.

![Milk Processing Record list](../images/milk-processing-record-02-list.png)

![Submitted Milk Processing Record](../images/milk-processing-record-01-form.png)

## Naming

Naming series (`naming_series` field, hidden), default `MPR-.YYYY.-.####`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Naming Series** | `naming_series` | Data |  | MPR-.YYYY.-.#### |  | Hidden. |
| **Company** | `company` | Link | v |  | -> Company | List view. |
| **Processing Date** | `processing_date` | Date | v | Today |  | List view. |
| **Process Type** | `process_type` | Select | v |  | Pasteurization, UHT, Fermentation, Separation, Other | List view. |
| **Batch No** | `batch_no` | Data |  |  |  |  |
| **Status** | `status` | Select |  | Draft | Draft, In Progress, Completed, Cancelled | Read-only. |
| **Stock Entry** | `stock_entry` | Link |  |  | -> Stock Entry | Read-only. |

### Processing Parameters

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Processing Parameters** | `processing_parameters` | Table |  |  | -> Processing Parameter Detail |  |

### Input / Output

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Input Item (Raw Milk)** | `input_item` | Link | v |  | -> Item |  |
| **Input Quantity (Litres)** | `input_qty` | Float | v |  |  |  |
| **Input Warehouse** | `input_warehouse` | Link | v |  | -> Warehouse |  |
| **Output Item** | `output_item` | Link |  |  | -> Item |  |
| **Output Quantity** | `output_qty` | Float |  |  |  |  |
| **Output Warehouse** | `output_warehouse` | Link |  |  | -> Warehouse |  |
| **Loss Quantity (Litres)** | `loss_quantity` | Float |  |  |  | Read-only. |
| **Loss %** | `loss_percentage` | Percent |  |  |  | Read-only. |

### Input / Output

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Remarks** | `remarks` | Small Text |  |  |  |  |
| **Amended From** | `amended_from` | Link |  |  | -> Milk Processing Record | Read-only. |

## Child table: Processing Parameter Detail

Rows of the `processing_parameters` table. A child table has no list view of its own.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Parameter** | `parameter` | Data | v |  |  | List view. |
| **Value** | `value` | Float | v |  |  | List view. |
| **Unit** | `unit` | Data |  |  |  | List view. |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v | v | v | v |
| Dairy System Manager | v | v | v | v | v | v | v | v | v | v |
| Dairy Operations Manager | v | v | v |  | v | v | v | v | v | v |
| Stock Manager | v |  |  |  |  |  |  | v | v | v |
| Dairy Executive | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- `Company` (stock Frappe/ERPNext DocType): via `company`
- `Stock Entry` (stock Frappe/ERPNext DocType): via `stock_entry`
- `Item` (stock Frappe/ERPNext DocType): via `input_item`
- `Warehouse` (stock Frappe/ERPNext DocType): via `input_warehouse`
- `Item` (stock Frappe/ERPNext DocType): via `output_item`
- `Warehouse` (stock Frappe/ERPNext DocType): via `output_warehouse`

## Behaviour

- `validate()` sets `Loss Quantity` to the input minus the output (never below 0) and `Loss %` to that loss as a percentage of the input.
- `on_submit()` creates and submits a Manufacture Stock Entry that issues the input quantity from the input warehouse and receives the output quantity (as the finished item) in the output warehouse, links it in `Stock Entry` and sets `Status` to Completed. Nothing is posted when no output item or quantity is set.
- `on_cancel()` cancels the linked Stock Entry and sets `Status` to Cancelled.
- Warehouses used by the Stock Entry need an inventory account on the company or the warehouse, as for any ERPNext stock posting.

## Related pages

- [Cooling and processing](../workflows/cooling-and-processing.md)
