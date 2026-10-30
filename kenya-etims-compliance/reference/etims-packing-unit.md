---
title: eTIMS Packing Unit
order: 220
---

# eTIMS Packing Unit

KRA packing unit codes (class "Packing Unit" in KRA's code list). The Item field **Default Packing Unit** (`custom_default_packing_unit`) links here. When an item is sent to KRA, `get_item_pkg_unit_codes` in `custom_methods/item.py` loads the linked record and sends its `etims_code` (for example `TN`). Open it from **Master Data > eTIMS Packing Unit** in the eTIMS sidebar.

![eTIMS Packing Unit list](../images/etims-packing-unit-01-list.png)

## DocType properties

| Property | Value |
|---|---|
| Module | Kenya Etims Compliance |
| Naming | `format:{etims_code_name}`, naming rule "Expression". The record name is the unit's name, not its code |
| Allow Rename | Yes |
| Track Changes | Yes |

## Fields

| Label | Fieldname | Type | KRA key | Notes |
|---|---|---|---|---|
| Code | `etims_code` | Data | `cd` | Sent to KRA. List view, standard filter |
| Code Name | `etims_code_name` | Data | `cdNm` | Record name. List view, standard filter |
| Code Description | `description` | Small Text | (`cdDesc`) | List view. Never filled; see below |
| Sort Order | `sort_order` | Data | `srtOrd` | |
| User Define Code 1 | `user_define_code_1` | Data | `userDfnCd1` | |
| User Define Code 2 | `user_define_code_2` | Data | `userDfnCd2` | |
| User Define Code 3 | `user_define_code_3` | Data | `userDfnCd3` | |
| Use Yes or No | `use_yes_or_no` | Data | `useYn` | List view |

No field is required.

## Permissions

| Role | Read | Write | Create | Delete | Export | Report | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Sales User | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

## How records are created

The DocType's controller and form script are empty. `create_packing_units` in [eTIMS Code Information](etims-code-information.md) runs after a code search. From KRA's `selectCodeList` result it takes the class whose `cdClsNm` is "Packing Unit" and inserts one record per code whose `etims_code_name` does not exist yet. Existing records are not updated.

The routine writes `cdDesc` to `code_description`, but the field is named `description`, so **Code Description** stays empty. The documentation site holds 51 records.

If an item's packing unit cannot be loaded, `get_item_pkg_unit_codes` logs **eTIMS: item - item error** and returns nothing.

## Related pages

- [eTIMS Quantity Unit](etims-quantity-unit.md)
- [Item registration](../workflows/item-registration.md)
