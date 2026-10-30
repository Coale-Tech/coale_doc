---
title: eTIMS Stock Movement
order: 350
---

# eTIMS Stock Movement

`eTIMS Stock Movement` stores one stock movement as KRA recorded it: a stored-and-released (SAR) number, the counterparty TIN and branch, totals and item lines. Records are created by **Search Stock Movement** on [eTIMS Stock Information](etims-stock-information.md). Open the list from **eTIMS → Transactions → Stock Movement**.

![eTIMS Stock Movement sandbox record (hand-entered sample, not from KRA) with totals and one Stock Movement Items row](../images/etims-stock-movement-01-form.png)

The screenshot shows a sample record created for this page with dummy values (`P000000000X`, SAR `9001`). It did not come from KRA.

## Fields

| Field label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| Customer TIN | `customer_tin` | Data | No | Length 11; Read-only; In list view |
| Customer Branch | `customer_branch` | Data | No | Length 2; Read-only |
| Stored and Released Number | `stored_and_released_number` | Int | No | Length 38; Read-only |
| Occurred Date | `occurred_date` | Date | No | Read-only; In list view |
| Total Item Count | `total_item_count` | Int | No | Length 10; Read-only |
| Stock Updated | `stock_updated` | Check | No | Default `0`; In list view |
| Stock Entry | `stock_entry` | Link | No | → Stock Entry |
| Total Supply Price | `total_supply_price` | Float | No | Read-only; In list view |
| Total VAT | `total_vat` | Float | No | Read-only; In list view |
| Total Amount | `total_amount` | Float | No | Read-only; In list view |
| Remark | `remark` | Small Text | No | Length 400; Read-only |
| *Items* | `items_section` | Section Break | | Layout |
| Stock Movement Items | `items` | Table | No | → eTIMS Stock Movement Item; Read-only |

## DocType properties

| Property | Value |
|---|---|
| Module | Kenya Etims Compliance |
| Is Single | No |
| Is Child Table | No |
| Submittable | No |
| Track Changes | Yes |
| Naming | `hash` |
| Title field | none |
| Sort | `creation` DESC |

Linked DocTypes: `Stock Entry`, `eTIMS Stock Movement Item`.

## Permissions

| Role | Read | Write | Create | Delete | Submit | Export | Print | Report | Email | Share |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |
| Sales User | Yes | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |
| eTIMS Administrator | Yes | Yes |  |  |  | Yes | Yes | Yes | Yes |  |
| eTIMS Store Keeper | Yes |  |  |  |  | Yes | Yes | Yes | Yes |  |
| eTIMS Auditor | Yes |  |  |  |  | Yes | Yes | Yes |  |  |

## Controller behaviour

- `after_insert` does nothing: the call to `create_stock_trns_entry` is commented out. Importing a movement therefore does **not** create an ERPNext Stock Entry, and **Stock Updated** and **Stock Entry** stay empty unless you set them yourself.
- The unused helpers `create_stock_trns_entry` and `get_source_and_target_warehouse` (errors "User Not Permitted Tax Branch Oficce {}" and "Warehouse not found for tax branch!") remain in the controller.

## Related pages

- [Stock Movements](../workflows/stock-movements.md)
- [eTIMS Stock Movement Item](etims-stock-movement-item.md)
- [eTIMS Stock Information](etims-stock-information.md)
