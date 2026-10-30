---
title: BOM custom fields
order: 10
---

# BOM custom fields

The app adds an eTIMS item code, a sync flag and a **Save Item Composition** button to **BOM**, and an eTIMS item code and sync flag to each **BOM Item** row. These fields are not fixtures. They ship as `custom/*.json` files (`sync_on_migrate: 1`), so `bench migrate` creates or updates them. The tables below are generated from those files, in `idx` order.

![Cost Allocation / Process Loss section of a submitted BOM showing Updated to eTIMS and the Save Item Composition button](../images/bom-sync-02-bom-etims-section-submitted.png)

The button and **Updated to eTIMS** sit in the collapsible **Cost Allocation / Process Loss** section, because they are inserted after `set_rate_of_sub_assembly_item_based_on_bom` and `project`. The heading field is named `custom_save_item_composistion_heading` (typo in the app). It is a Heading field and did not render on the submitted BOM. See [BOM Sync](../workflows/bom-sync.md) for the behaviour.

## BOM

Source: `kenya_etims_compliance/kenya_etims_compliance/custom/bom.json`.

| Field label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| eTIMS Item Code | `custom_etims_item_code` | Data | No | Fetched from `item.custom_item_code` if empty; Placed after `item` |
| Updated to eTIMS | `custom_updated_to_etims` | Check | No | Placed after `set_rate_of_sub_assembly_item_based_on_bom` |
| Save Item Composition | `custom_save_item_composistion_heading` | Heading | No | Placed after `project` |
| Save Item Composition | `custom_save_item_composition` | Button | No | Placed after `custom_save_item_composistion_heading` |

Property setters:

| Field | Property | Value |
|---|---|---|
| `(DocType)` | `field_order` | (field order list) |

## BOM Item

Source: `kenya_etims_compliance/kenya_etims_compliance/custom/bom_item.json`.

| Field label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| eTIMS Item Code | `custom_etims_item_code` | Data | No | Fetched from `item_code.custom_item_code` if empty; Placed after `item_code` |
| Updated in eTIMS | `custom_updated_in_etims` | Check | No | Placed after `custom_etims_item_code` |

Property setters:

| Field | Property | Value |
|---|---|---|
| `(DocType)` | `field_order` | (field order list) |

## Related pages

- [BOM Sync](../workflows/bom-sync.md)
- [eTIMS BOM Item](etims-bom-item.md)
