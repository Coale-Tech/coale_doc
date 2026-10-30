---
title: eTIMS Purchase Invoice
order: 60
---

# eTIMS Purchase Invoice

## Purpose

An **eTIMS Purchase Invoice** is a raw copy of a purchase (a supplier's sale to you) that KRA returns from `selectTrnsPurchaseSalesList`. A record is created when you click **Search Purchases** on [eTIMS Purchase Information](etims-purchase-information.md) (see [KRA purchase pull](../workflows/kra-purchase-pull.md)). When the record is inserted, the controller creates a Supplier if needed and a **draft** ERPNext Purchase Invoice linked back to it.

Desk URL: `/desk/etims-purchase-invoice`

![eTIMS Purchase Invoice list (empty on the documentation site)](../images/purchase-invoice-sync-03-etims-invoice-list.png)

The documentation site holds no records because the pull was not run (the only TIS device is a production device). Nearly every field is read-only, so a new blank form shows only the two editable link fields.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Supplier PIN | `supplier_pin` | Data | No | Read-only. KRA `spplrTin`. |
| Supplier Name | `supplier_name` | Data | No | Read-only. KRA `spplrNm`. Used as the Supplier name on the generated Purchase Invoice. |
| Supplier Branch ID | `supplier_branch_id` | Data | No | Read-only. KRA `spplrBhfId`. |
| Receipt Type Code | `receipt_type_code` | Data | No | Read-only. `S`/`P` produce a normal PI; any other value produces a return (`is_return = 1`). |
| Payment Type Code | `payment_type_code` | Data | No | Read-only. Copied to PI `custom_payment_type_code`. |
| Validated Date | `validated_date` | Datetime | No | Read-only. KRA validation timestamp. |
| Sale Date | `sale_date` | Date | No | Read-only. Copied to PI `bill_date`. |
| Stock Released Date | `stock_released_date` | Datetime | No | Read-only. |
| Total Item Count | `total_item_count` | Int | No | Read-only. |
| Taxable Amount A–E | `taxable_amount_a` … `taxable_amount_e` | **Data** | No | Read-only. Taxable amount per KRA tax band. Stored as text, not Currency. |
| Tax Rate A–E | `tax_rate_a` … `tax_rate_e` | Float | No | Read-only. |
| Tax Amt A–E | `tax_amt_a` … `tax_amt_e` | Float | No | Read-only. |
| Total Taxable Amount | `total_taxable_amount` | Float | No | Read-only. |
| Total Tax Amount | `total_tax_amount` | Float | No | Read-only. |
| Total Amount | `total_amount` | **Data** | No | Read-only. Stored as text. |
| Remark | `remark` | Small Text | No | Read-only. |
| Items | `items` | Table ([eTIMS Purchase Item](etims-purchase-item.md)) | No | Read-only. One row per KRA `itemList` line. |
| ERPNext Purchase Invoice Updated | `erpnext_purchase_invoice_updated` | Check | No | Editable. Set to 1 once the PI has been created. If it is already 1 on insert, no PI is created. |
| ERPNext Purchase Invoice | `erpnext_purchase_invoice` | Link (Purchase Invoice) | No | Editable, in standard filter. The generated PI. |
| Supplier Invoice Number | `supplier_invoice_number` | **Int** | No | Read-only, in list view and filter. KRA `spplrInvcNo`. It is used to skip duplicates during the pull. |

## Naming and structure

- Naming: hash (no `autoname`). Title field `supplier_name`. Sorted by `creation` descending. Track changes is on.
- Not submittable. Not a child table. Has one child table, [eTIMS Purchase Item](etims-purchase-item.md).

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Email, Export, Print, Report, Share |
| Sales User | Yes | Yes | Yes | Yes | Email, Export, Print, Report, Share |
| eTIMS Manager | Yes | Yes | No | No | Email, Export, Print, Report |
| eTIMS Purchase Clerk | Yes | No | No | No | Email, Export, Print, Report |
| eTIMS Auditor | Yes | No | No | No | Export, Print, Report |

> **Note:** Sales User has full rights, including create and delete, on a purchase-side DocType. This looks unintended.

## Controller behaviour

Source: `doctype/etims_purchase_invoice/etims_purchase_invoice.py`. The form script `etims_purchase_invoice.js` is entirely commented out.

`after_insert`:

1. `create_supplier()`. If `supplier_name` is set and no Supplier has that `supplier_name`, it inserts a Supplier with `custom_supplier_pin = supplier_pin` and `custom_branch_id = supplier_branch_id`.
2. If `erpnext_purchase_invoice_updated` is not 1, it runs `create_and_link_erpnext_purchase_invoice()`:
   - It builds a new Purchase Invoice with these values: `supplier = supplier_name`, `custom_purchase_is_from_etims = 1`, `tax_id = supplier_pin`, `custom_purchase_type_code = "N"`, `custom_receipt_type_code` (`P`, or `R` for returns), `custom_payment_type_code`, `bill_no = supplier_invoice_number`, `bill_date = sale_date`, `custom_etims_purchase_invoice = name`, `update_stock = 1`, and `is_return = 1` when the receipt type is `R`. `custom_update_purchase_in_tims` is **not** set; that line is commented out.
   - For each item it upserts an **Item Price** on `Standard Buying` with `item_code = item_name` and `rate = unit_price`.
   - Each item row not yet flagged `purchase_invoice_created` is appended with `item_code` and `item_name` from the KRA item name, `qty`, `discount_rate` (read from `discount_percentage`, a key the item row does not have, so it is always empty) and `item_tax_template` (the first tax template on the Item). The PI is saved, the item row is flagged `purchase_invoice_created = 1`, and this record's `erpnext_purchase_invoice_updated` / `erpnext_purchase_invoice` are set.
   - The PI is saved, **never submitted**. A user must review and submit it.
   - On `ValidationError` / `DoesNotExistError` it logs "eTIMS: Purchase invoice processing error" and throws the traceback, which rolls back the insert.

An `on_update` hook for this DocType in `hooks.py` is commented out.

> **Unverified:** not exercised (production device). No record exists on the documentation site, so this behaviour comes from the code only.

## Related

- [KRA purchase pull](../workflows/kra-purchase-pull.md)
- [eTIMS Purchase Item](etims-purchase-item.md)
- [eTIMS Purchase Information](etims-purchase-information.md)
- [Purchase Invoice sync](../workflows/purchase-invoice-sync.md)
- [Purchase Invoice custom fields](purchase-invoice-custom-fields.md)
