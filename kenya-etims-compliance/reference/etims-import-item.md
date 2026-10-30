---
title: eTIMS Import Item
order: 140
---

# eTIMS Import Item

`eTIMS Import Item` stores one customs import line that KRA returns from `selectImportItemList`, keyed by task code. Inserting one creates and links a draft ERPNext Material Receipt. Open the list from **eTIMS → Transactions → Import Items**.

![New eTIMS Import Item form showing the import fields and the Transactions menu in the sidebar](../images/etims-import-item-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| Task Code | `task_code` | Data | No | Length 50; In list view |
| Declaration Date | `declaration_date` | Data | No | In list view |
| Item Sequence | `item_sequence` | Int | No | Length 10 |
| Declaration Number | `declaration_number` | Data | No | Length 50 |
| HS Code | `hs_code` | Data | No | Length 17; In list view |
| Item Name | `item_name` | Link | No | → Item; In list view |
| Import Item Status Code | `import_item_status_code` | Data | No | Length 5; In list view |
| Origin Nation Code | `origin_nation_code` | Data | No | Length 5; In list view |
| Export Nation Code | `export_nation_code` | Data | No |  |
| Package | `package` | Float | No | Length 5 |
| Packaging Unit Code | `packaging_unit_code` | Data | No |  |
| Quantity | `quantity` | Float | No | Length 5; In list view |
| Quantity Unit Code | `quantity_unit_code` | Data | No |  |
| Gross Weight | `gross_weight` | Float | No |  |
| Net Weight | `net_weight` | Float | No |  |
| Tax Rate | `tax_rate` | Data | No |  |
| Supplier Name | `supplier_name` | Small Text | No |  |
| Agent name | `agent_name` | Small Text | No |  |
| Invoice Foreign Currency Amount | `invoice_foreign_currency_amount` | Float | No | In list view |
| Invoice Foreign Currency | `invoice_foreign_currency` | Data | No |  |
| Invoice Foreign Currency CRT | `invoice_foreign_currency_crt` | Float | No |  |
| Stock Entry Created | `stock_entry_created` | Check | No | Default `0`; In list view |
| Stock Entry  | `stock_entry` | Link | No | → Stock Entry |

## DocType properties

| Property | Value |
|---|---|
| Module | Kenya Etims Compliance |
| Is Single | No |
| Is Child Table | No |
| Submittable | No |
| Track Changes | Yes |
| Naming | `format:{task_code}` (rule: Expression) |
| Title field | `item_name` |
| Sort | `declaration_date` DESC |

Linked DocTypes: `Item`, `Stock Entry`.

## Permissions

| Role | Read | Write | Create | Delete | Submit | Export | Print | Report | Email | Share |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |
| Sales User | Yes | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |
| eTIMS Administrator | Yes | Yes |  |  |  | Yes | Yes | Yes | Yes |  |
| eTIMS Store Keeper | Yes |  |  |  |  | Yes | Yes | Yes | Yes |  |
| eTIMS Auditor | Yes |  |  |  |  | Yes | Yes | Yes |  |  |

## Controller behaviour

- `after_insert` → `create_and_link_erpnext_stock_entry`. It skips if a Stock Entry with the same `custom_task_code` and `custom_is_import_stock = 1` exists. Otherwise it builds a **Material Receipt** into the **Stores** warehouse whose `custom_tax_branch_office` is the user's default Tax Branch Office (User Permission) and saves it as a draft. Then it sets **Stock Entry** and **Stock Entry Created** with `db.set_value`. On error it logs "eTIMS: Import item stock entry failed" and throws the traceback, which rolls back the import record too.
- **Observed defect (documentation site):** **Package** and **Quantity** are Float fields with `length 5`, which MariaDB creates as `decimal(5,5)`. The largest value they can hold is `0.99999`. Inserting `5` failed with `DataError: (1264, "Out of range value for column 'package'")`. With a fraction such as `0.5` the stock entry then fails with "Quantity (0.5) cannot be a fraction" for UOM `Nos`. With no quantity it fails with "Quantity for Item ... cannot be zero". So on a site with this schema, no realistic import line can be stored.
- **Item Name** is a Link to Item, so it must be an existing item code. The daily job writes KRA's raw `itemNm` into it (see [Import Items](../workflows/import-items.md)).
- `create_supplier` and `create_buying_price_list` exist in the controller but are not called from `after_insert` `[INFERENCE]`.

## Related pages

- [Import Items](../workflows/import-items.md)
- [eTIMS Import Item Information](etims-import-item-information.md)
- [Stock Entry custom fields](stock-entry-custom-fields.md)
