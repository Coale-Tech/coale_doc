---
title: eTIMS Import Item Information
order: 150
---

# eTIMS Import Item Information

`eTIMS Import Item Information` is the **Data Search** form that pulls import items declared to customs under your PIN from KRA (`selectImportItemList`). Open it from **eTIMS → Data Search → Import Item Information**.

![New eTIMS Import Item Information form with Data From Date and the Search Import Item button](../images/etims-import-item-information-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| *1. Search Import Item* | `1_search_import_item_section` | Section Break | | Layout |
| Last Search Date and Time | `last_search_date_and_time` | Datetime | No | Read-only |
| Data From Datetime | `data_from_datetime` | Datetime | No |  |
| Search Import Item | `search_import_item` | Button | No |  |

## DocType properties

| Property | Value |
|---|---|
| Module | Kenya Etims Compliance |
| Is Single | No |
| Is Child Table | No |
| Submittable | No |
| Track Changes | Yes |
| Naming | `hash` |
| Title field | none |
| Sort | `modified` DESC |

Linked DocTypes: none.

## Permissions

| Role | Read | Write | Create | Delete | Submit | Export | Print | Report | Email | Share |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes |  |  | Yes |  | Yes | Yes |
| Sales User | Yes | Yes | Yes | Yes |  |  | Yes |  | Yes | Yes |

## Controller behaviour

- **Search Import Item** calls `importItemSearchReq`, which posts `selectImportItemList` with `lastReqDt`. An empty result returns "No import items found for this date range. Try an earlier date." (seen on the documentation site; see [Import Items](../workflows/import-items.md)).
- For each KRA line, `process_item_information` creates or updates an [eTIMS Import Item](etims-import-item.md) by task code, and creates or updates the matching ERPNext Item and a price list entry. The full mapping is on the workflow page. It returns "Import item search completed"; on failure it logs "eTIMS: Search Import Item failed" and returns "Oops Bad Request!".
- The form script has dead handlers `consolidate_updated_import_items` / `insert_items` and `update_import_items` for fields that do not exist.

## Related pages

- [Import Items](../workflows/import-items.md)
- [eTIMS Import Item](etims-import-item.md)
