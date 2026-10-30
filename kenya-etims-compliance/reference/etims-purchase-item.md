---
title: eTIMS Purchase Item
order: 70
---

# eTIMS Purchase Item

## Purpose

**eTIMS Purchase Item** is the child table (`istable = 1`) behind the `items` field of [eTIMS Purchase Invoice](etims-purchase-invoice.md). Each row is one line of KRA's `itemList` for a purchase, filled by `assign_purchase_item` during the [KRA purchase pull](../workflows/kra-purchase-pull.md). It has no list or form of its own. The parent page has the screenshot and the full controller behaviour.

## Fields

| Field label | Fieldname | Type | Required | KRA key | Description |
|---|---|---|---|---|---|
| Item Sequence Number | `item_sequence_number` | Int | No | `itemSeq` | Line number. |
| Item Code | `item_code` | Data | No | `itemCd` | KRA item code. In list view. |
| Item Classification Code | `item_classification_code` | Data | No | `itemClsCd` | In list view. |
| Item Name | `item_name` | Data | No | `itemNm` | In list view. Used as the ERPNext `item_code` when the PI is generated. |
| Barcode | `barcode` | Data | No | `bcd` | |
| Packing Unit Code | `packing_unit_code` | Data | No | `pkgUnitCd` | |
| Quantity Unit Code | `quantity_unit_code` | Data | No | `qtyUnitCd` | |
| Package | `package` | Float | No | `pkg` | |
| Unit Price | `unit_price` | Float | No | `prc` | In list view. Written to the Standard Buying Item Price. |
| Supply Amount | `supply_amount` | Float | No | `splyAmt` | |
| Discount Rate | `discount_rate` | Float | No | `dcRt` | |
| Discount Amount | `discount_amount` | Float | No | `dcAmt` | |
| Taxation Type Code | `taxation_type_code` | Data | No | `taxTyCd` | In list view. |
| Taxable Amount | `taxable_amount` | Float | No | `taxblAmt` | In list view. |
| Tax Amount | `tax_amount` | Float | No | `taxAmt` | In list view. |
| Total Amount | `total_amount` | Float | No | `totAmt` | In list view. |
| Purchase Invoice Created | `purchase_invoice_created` | Check | No | — | Default 0. Set to 1 by the parent's `after_insert` once the row is added to the ERPNext PI. |
| Quantity | `quantity` | Float | No | `qty` | In list view. |

`column_break_jibm` is a layout-only Column Break.

## Naming and permissions

- Child table: rows are named by Frappe's hash naming and have no permissions of their own. Access follows the parent [eTIMS Purchase Invoice](etims-purchase-invoice.md#permissions).
- The controller `etims_purchase_item.py` is an empty `Document` subclass.

## Related

- [eTIMS Purchase Invoice](etims-purchase-invoice.md)
- [KRA purchase pull](../workflows/kra-purchase-pull.md)
