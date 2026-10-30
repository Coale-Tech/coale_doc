---
title: Item custom fields
order: 390
---

# Item custom fields

The app adds an **eTIMS Information** tab and an **Import Item Information** tab to **Item**, plus a few fields on the **Details** tab. It also adds the lookup fields that item registration reads from **Item Group** and **Item Tax Template**. These fields are not fixtures. They ship as `custom/*.json` files (`sync_on_migrate: 1`), so `bench migrate` creates or updates them. The tables below are generated from those files, in `idx` order.

![Item Details tab of a registered item showing the eTIMS fields Is Import Item, Default Quantity Unit, Default Packing Unit and Country of Origin](../images/item-registration-02-details-etims-fields.png)

![eTIMS Information tab of a registered item](../images/item-registration-06-etims-tab-populated.png)

![Import Item Information tab with Is Import Item ticked](../images/import-items-04-item-import-tab.png)

## How the fields are used

- **Update Item To TIMS** (`custom_update_item_to_tims`) is shown only while `custom_registered_in_tims != 1`. The `before_save` hook `item.autofill_tims_info` reads it. See [Item Registration](../workflows/item-registration.md).
- The eTIMS item code (`custom_item_code`) is built from the origin country code, the Item Group's `custom_etims_item_type_code`, the packing unit code, the quantity unit code and a 7-digit sequence.
- The import fields (`custom_task_code`, `custom_declaration_date`, `custom_hs_code`, `custom_import_item_status_code`) are shown and mandatory only when `custom_is_import_item == 1`. The **Update Item** button (`custom_update_item`) sends them to KRA `updateImportItem`. See [Import Items](../workflows/import-items.md).
- `custom_registration_name` and `custom_modifier_name` fetch `full_name` from the User linked in `custom_registration_id` / `custom_modifier_id`. The autofill writes the branch user's `kra_user_id` into those Link-to-User fields. If that ID is not also a User name, link validation fails.

## Item

Source: `kenya_etims_compliance/kenya_etims_compliance/custom/item.json`.

| Field label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| Is Import Item | `custom_is_import_item` | Check | No | Placed after `stock_uom` |
| Default Quantity Unit | `custom_default_quantity_unit` | Link | No | → eTIMS Quantity Unit; Placed after `custom_is_import_item` |
| Default Packing Unit | `custom_default_packing_unit` | Link | No | → eTIMS Packing Unit; Placed after `custom_default_quantity_unit` |
| Country Of Origin | `custom_country_of_origin` | Link | No | → eTIMS Country; Placed after `custom_default_packing_unit` |
| Update Item To TIMS | `custom_update_item_to_tims` | Check | No | Shown when `eval:doc.custom_registered_in_tims != 1`; Placed after `custom_country_of_origin` |
| *eTIMS Information* | `custom_etims_information` | Tab Break | | Layout |
| Item Code | `custom_item_code` | Data | No | Placed after `custom_etims_information` |
| Item Classification Code | `custom_item_classification_code` | Link | No | → eTIMS Item Classification; Placed after `custom_item_code` |
| Item Classification Name | `custom_item_classification_name` | Small Text | No | Fetched from `custom_item_classification_code.item_class_name` if empty; Placed after `custom_item_classification_code` |
| Item Type Code | `custom_item_type_code` | Data | No | Placed after `custom_item_classification_name` |
| Item Name | `custom_item_name` | Data | No | Placed after `custom_item_type_code` |
| Item Standard Name | `custom_item_standard_name` | Data | No | Placed after `custom_item_name` |
| Origin Place Code (Nation) | `custom_origin_place_code_nation` | Data | No | Fetched from `custom_country_of_origin.code_name` if empty; Placed after `custom_column_break_fblk2` |
| Packaging Unit Code | `custom_packaging_unit_code` | Data | No | Placed after `custom_origin_place_code_nation` |
| Quantity Unit Code | `custom_quantity_unit_code` | Data | No | Placed after `custom_packaging_unit_code` |
| Taxation Type Code | `custom_taxation_type_code` | Data | No | Placed after `custom_quantity_unit_code` |
| Batch Number | `custom_batch_number` | Data | No | Placed after `custom_taxation_type_code` |
| Barcode | `custom_barcode` | Data | No | Placed after `custom_batch_number` |
| Default Unit Price | `custom_default_unit_price` | Data | No | Placed after `custom_barcode` |
| Group1 Unit Price | `custom_group1_unit_price` | Data | No | Placed after `custom_default_unit_price` |
| Group2 Unit Price | `custom_group2_unit_price` | Data | No | Placed after `custom_column_break_yboga` |
| Group3 Unit Price | `custom_group3_unit_price` | Data | No | Placed after `custom_group2_unit_price` |
| Group4 Unit Price | `custom_group4_unit_price` | Data | No | Placed after `custom_group3_unit_price` |
| Group5 Unit Price | `custom_group5_unit_price` | Data | No | Placed after `custom_group4_unit_price` |
| Additional Information | `custom_additional_information` | Data | No | Placed after `custom_group5_unit_price` |
| Safety Quantity | `custom_safety_quantity` | Data | No | Placed after `custom_additional_information` |
| Insurance Appicable(Y/N) | `custom_insurance_appicableyn` | Data | No | Default `N`; Placed after `custom_safety_quantity` |
| Used / UnUsed | `custom_used__unused` | Data | No | Placed after `custom_column_break_8ehuj` |
| Registration ID | `custom_registration_id` | Link | No | → User; Placed after `custom_used__unused` |
| Registration Name | `custom_registration_name` | Data | No | Fetched from `custom_registration_id.full_name` if empty; Placed after `custom_registration_id` |
| Modifier ID | `custom_modifier_id` | Link | No | → User; Placed after `custom_registration_name` |
| Modifier Name | `custom_modifier_name` | Data | No | Fetched from `custom_modifier_id.full_name` if empty; Placed after `custom_modifier_id` |
| Registered In eTIMS | `custom_registered_in_tims` | Check | No | Placed after `custom_modifier_name` |
| Register Item | `custom_register_item` | Button | No | Placed after `custom_registered_in_tims` |
| *Import Item Information* | `custom_update_import_item` | Tab Break | | Layout |
| Task Code | `custom_task_code` | Data | No | Shown when `eval:doc.custom_is_import_item==1`; Mandatory when `eval:doc.custom_is_import_item==1`; Placed after `custom_update_import_item` |
| Declaration Date | `custom_declaration_date` | Date | No | Shown when `eval:doc.custom_is_import_item==1`; Mandatory when `eval:doc.custom_is_import_item==1`; Placed after `custom_task_code` |
| HS Code | `custom_hs_code` | Data | No | Shown when `eval:doc.custom_is_import_item==1`; Mandatory when `eval:doc.custom_is_import_item==1`; Placed after `custom_declaration_date` |
| Import Item Status Code | `custom_import_item_status_code` | Select | No | Options: Unsent / Waiting / Approved / Cancelled; Shown when `eval:doc.custom_is_import_item==1`; Mandatory when `eval:doc.custom_is_import_item==1`; Placed after `custom_hs_code` |
| Remark | `custom_remark` | Small Text | No | Shown when `eval:doc.custom_is_import_item==1`; Placed after `custom_column_break_gxzlb` |
| Update Item | `custom_update_item` | Button | No | Shown when `eval:doc.custom_is_import_item==1`; Placed after `custom_remark` |

Property setters:

| Field | Property | Value |
|---|---|---|
| `(DocType)` | `field_order` | (field order list) |
| `barcodes` | `hidden` | `0` |
| `item_code` | `reqd` | `1` |
| `item_code` | `hidden` | `0` |
| `naming_series` | `hidden` | `1` |
| `naming_series` | `reqd` | `0` |
| `stock_uom` | `depends_on` | `` |

## Item Group

Source: `kenya_etims_compliance/kenya_etims_compliance/custom/item_group.json`.

| Field label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| eTIMS Item Type Code | `custom_etims_item_type_code` | Int | No | In list view; Placed after `item_group_name` |

Property setters:

| Field | Property | Value |
|---|---|---|
| `(DocType)` | `field_order` | (field order list) |

## Item Tax Template

Source: `kenya_etims_compliance/kenya_etims_compliance/custom/item_tax_template.json`.

| Field label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| Code | `custom_code` | Data | No | Placed after `column_break_3` |
| Code Name | `custom_code_name` | Data | No | Placed after `custom_code` |

Property setters:

| Field | Property | Value |
|---|---|---|
| `(DocType)` | `field_order` | (field order list) |

## Item Barcode

Source: `kenya_etims_compliance/kenya_etims_compliance/custom/item_barcode.json`.

Property setters:

| Field | Property | Value |
|---|---|---|
| `barcode` | `hidden` | `0` |

## Related pages

- [Item Registration](../workflows/item-registration.md)
- [Import Items](../workflows/import-items.md)
- [Bulk Operations](../workflows/bulk-operations.md)
- [eTIMS Item Classification](etims-item-classification.md), [eTIMS Packing Unit](etims-packing-unit.md), [eTIMS Quantity Unit](etims-quantity-unit.md), [eTIMS Country](etims-country.md)
