---
title: eTIMS Item Classification
order: 180
---

# eTIMS Item Classification

KRA's item classification codes (`itemClsCd`). The Item field **Item Classification Code** (`custom_item_classification_code`) links here, and an item is registered with KRA under that code. Open it from **Master Data > eTIMS Item Classification** in the eTIMS sidebar.

![eTIMS Item Classification list](../images/etims-item-classification-01-list.png)

## DocType properties

| Property | Value |
|---|---|
| Module | Kenya Etims Compliance |
| Naming | `format:{item_class_code}`, naming rule "Expression" |
| Title field | `item_class_name`, shown in Link fields (`show_title_field_in_link: 1`) |
| Search fields | `item_class_name` |
| Allow Rename | No |
| Track Changes | Yes |

## Fields

| Label | Fieldname | Type | KRA key | Notes |
|---|---|---|---|---|
| Item Classification Code | `item_class_code` | Data (10) | `itemClsCd` | Record name. List view, standard filter |
| Item Classification Name | `item_class_name` | Small Text (200) | `itemClsNm` | List view, standard filter |
| Item Classification Level | `item_class_level` | Data | `itemClsLvl` | Standard filter |
| Taxation Type Code | `taxation_type_code` | Data (5) | `taxTyCd` | List view, standard filter |
| Is Major Target | `is_major_target` | Data (1) | `mjrTgYn` | Standard filter. Filled only by the eTIMS Item Information search |
| Used/UnUsed | `usedunused` | Data (1) | `useYn` | List view, standard filter |

No field is required.

## Permissions

| Role | Read | Write | Create | Delete | Export | Report | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Sales User | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

## How records are created

The DocType's controller and form script are empty. Records are created from KRA's `selectItemClsList` by two routines:

| Caller | Request | Duplicate check | Notes |
|---|---|---|---|
| Setup Wizard step 5 (`step5_fetch_classifications`) | `lastReqDt: 20200101000000` | Record name exists | `ignore_permissions`. Does not fill `is_major_target`. Default `useYn` is `Y`. The whole step rolls back on error |
| eTIMS Item Information (`process_item_cls_info`) | Date chosen on the form | `item_class_code` exists | Fills all six fields. Throws "No code data found for this period please try an earlier date" if KRA returns no list |

Existing records are never updated. The documentation site holds more than 1,000 codes.

> **Unverified:** not exercised (production device).

## Related pages

- [Setup Wizard](../getting-started/setup-wizard.md)
- [Item registration](../workflows/item-registration.md)
