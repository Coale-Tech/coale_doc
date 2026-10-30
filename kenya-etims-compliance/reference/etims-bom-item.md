---
title: eTIMS BOM Item
order: 30
---

# eTIMS BOM Item

`eTIMS BOM Item` is a child table intended for item-composition lines (component item, eTIMS code, quantity, parent BOM). **No parent DocType has a Table field that uses it**, so it never shows up on any form. The live BOM composition feature uses custom fields on **BOM** and **BOM Item** instead ([BOM custom fields](bom-custom-fields.md)).

## Fields

| Field label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| Item Name | `item_name` | Link | No | → Item; In list view |
| eTIMS Item Code | `etims_item_code` | Data | No | Fetched from `item_name.custom_item_code` if empty; In list view |
| Quantity | `quantity` | Float | No | In list view |
| Stock UOM | `stock_uom` | Link | No | → UOM; In list view |
| Parent BOM | `parent_bom` | Link | No | → BOM |
| Saved In eTIMS | `saved_in_etims` | Check | No | Default `0` |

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

Linked DocTypes: `BOM`, `Item`, `UOM`.

## Permissions

Child table: no permissions of its own. Access follows the parent document.

## Controller behaviour

None. The only references are dead functions in [eTIMS Item Information](etims-item-information.md) (`consolidate_item_bom`, `itemSaveComposition`), which use fields that DocType does not have.

## Related pages

- [BOM Sync](../workflows/bom-sync.md)
- [BOM custom fields](bom-custom-fields.md)
