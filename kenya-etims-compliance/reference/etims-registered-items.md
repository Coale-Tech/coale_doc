---
title: eTIMS Registered Items
order: 300
---

# eTIMS Registered Items

`eTIMS Registered Items` is the child table **Registered Items** on [eTIMS Item Information](etims-item-information.md). Each row is one item returned by KRA's `selectItemList`. Rows are written by `itemSearchReq`; you do not normally edit them.

The sidebar entry **eTIMS → Master Data → Registered Items** points at this child table. Child tables have no list view of their own, so that link does not show the rows. Open the parent **Item Information** record instead.

## Fields

| Field label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| Pin | `pin` | Data | No | Length 11 |
| Item Classification Code | `item_classification_code` | Data | No | Length 10; In list view |
| Item Code | `item_code` | Data | No | Length 20; In list view |
| Item Type Code | `item_type_code` | Data | No | Length 5 |
| Item Name | `item_name` | Data | No | Length 200; In list view |
| Item Standard Name | `item_standard_name` | Data | No | Length 200 |
| Origin Place Code (Nation) | `origin_place_code_nation` | Data | No | Length 5 |
| Packing Unit Code | `packing_unit_code` | Data | No | Length 5 |
| Quantity Unit Code | `quantity_unit_code` | Data | No | Length 5 |
| Taxation Type Code | `taxation_type_code` | Data | No | Length 5 |
| Batch Number | `batch_number` | Data | No | Length 10 |
| Regist Branch Office ID | `regist_branch_office_id` | Data | No | Length 2 |
| Barcode | `barcode` | Data | No | Length 20 |
| Default Unit Price | `default_unit_price` | Float | No | Length 18; In list view |
| Group1 Unit Price | `group1_unit_price` | Float | No | Length 18 |
| Group2 Unit Price | `group2_unit_price` | Float | No | Length 18 |
| Group3 Unit Price | `group3_unit_price` | Float | No | Length 18 |
| Group4 Unit Price | `group4_unit_price` | Float | No | Length 18 |
| Group5 Unit Price | `group5_unit_price` | Float | No | Length 18 |
| Add Information | `add_information` | Data | No | Length 7 |
| Safety Quantity | `safety_quantity` | Float | No | Length 13 |
| Insurance Appicable Y/N | `insurance_appicable_yn` | Data | No | Length 1 |
| KRA Modify Y/N (Item Classification Code) | `kra_modify_yn_item_classification_code` | Data | No | Length 1 |
| Used/UnUsed | `usedunused` | Data | No | Length 1 |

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

No controller logic. `itemSearchReq` on the parent maps KRA keys to these fields (for example `itemCd` → `item_code`, `itemClsCd` → `item_classification_code`, `dftPrc` → `default_unit_price`) and appends only rows whose item is not already in the table.

## Related pages

- [eTIMS Item Information](etims-item-information.md)
- [Item Registration](../workflows/item-registration.md)
