---
title: eTIMS Stock Movement Item
order: 360
---

# eTIMS Stock Movement Item

`eTIMS Stock Movement Item` is the child table **Stock Movement Items** on [eTIMS Stock Movement](etims-stock-movement.md). Each row is one `itemList` entry of a KRA stock movement.

## Fields

| Field label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| Item Sequence | `item_sequence` | Int | No | Length 3 |
| Item Code | `item_code` | Data | No | Length 20; In list view |
| Item Class Code | `item_class_code` | Data | No | Length 10; In list view |
| Item Name | `item_name` | Data | No | In list view |
| Barcode | `barcode` | Data | No | Length 20 |
| Package Unit Code | `package_unit_code` | Data | No | Length 5 |
| Package Quantity | `package_quantity` | Float | No |  |
| Unit Quantity Code | `unit_quantity_code` | Data | No | Length 5 |
| Unit Quantity | `unit_quantity` | Float | No |  |
| Item Expired Date | `item_expired_date` | Datetime | No |  |
| Unit Price | `unit_price` | Float | No | In list view |
| Supply Amount | `supply_amount` | Float | No | In list view |
| Discount Rate | `discount_rate` | Float | No |  |
| Taxable Amount | `taxable_amount` | Int | No | In list view |
| Taxation Type Code | `taxation_type_code` | Data | No | Length 5; In list view |
| Tax Amount | `tax_amount` | Float | No | In list view |
| Total Amount | `total_amount` | Float | No | In list view |
| Stock Updated | `stock_updated` | Check | No | Default `0` |

## DocType properties

| Property | Value |
|---|---|
| Module | Kenya Etims Compliance |
| Is Single | No |
| Is Child Table | Yes |
| Submittable | No |
| Track Changes | No |
| Naming | `hash` |
| Title field | none |
| Sort | `modified` DESC |

Linked DocTypes: none.

## Permissions

Child table: no permissions of its own. Access follows the parent document.

## Controller behaviour

No controller logic. `create_stock_mvnt_doc` fills the rows; `itemExprDt` maps to **Item Expired Date** only when KRA sends it. **Taxable Amount** is an **Int** field, so fractional taxable amounts from KRA are truncated to whole numbers.

## Related pages

- [eTIMS Stock Movement](etims-stock-movement.md)
