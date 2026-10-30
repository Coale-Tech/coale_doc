---
title: eTIMS Item Information
order: 190
---

# eTIMS Item Information

`eTIMS Item Information` is the **Data Search** form for two KRA lookups: the item classification list (`selectItemClsList`) and the list of items registered under your PIN (`selectItemList`). It is a normal (non-Single) DocType named by hash, so every saved search is a separate record. Open it from **eTIMS → Data Search → Item Information**.

> **Unverified:** the KRA calls on this page were read from code only. The documentation site's only active TIS device runs in Production mode, so the buttons were not exercised (except where a screenshot says otherwise).

![eTIMS Item Information record with the Item Classification Search and Item Search sections and an empty Registered Items table](../images/etims-item-information-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| *1. Item Classification Search* | `1_item_classification_search_section` | Section Break | | Layout |
| Last Search Date and Time | `last_search_date_and_time` | Datetime | No | Read-only |
| Start Search From | `search_datetime` | Datetime | No |  |
| Search Item Classification | `search_item_classification` | Button | No |  |
| View Response | `view_itemcls_search_response` | Button | No |  |
| *2. Item Search* | `2_item_search_section` | Section Break | | Layout |
| Last Search Date and Time | `item_last_search_date_and_time` | Datetime | No | Read-only |
| Start Search From | `item_request_datetime` | Datetime | No |  |
| Request Items | `request_items` | Button | No |  |
| Registered Items | `registered_items` | Table | No | → eTIMS Registered Items |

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

Linked DocTypes: `eTIMS Registered Items`.

## Permissions

| Role | Read | Write | Create | Delete | Submit | Export | Print | Report | Email | Share |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes |  |  | Yes |  | Yes | Yes |
| Sales User | Yes | Yes | Yes | Yes |  |  | Yes |  | Yes | Yes |

## Controller behaviour

- **Search Item Classification** (`search_item_classification`) calls `itemClsSearchReq`. It checks `can_sync_to_etims`, posts `selectItemClsList` with `{bhfId, lastReqDt}` (from **Start Search From**), and enqueues `process_item_cls_info` on the `long` queue. That job creates [eTIMS Item Classification](etims-item-classification.md) records (`item_class_code`, `item_class_name`, `item_class_level`, `taxation_type_code`, `is_major_target`, `usedunused`) or throws "No code data found for this period please try an earlier date". The method saves `last_search_date_and_time` and returns "Item classification search completed".
- **View Response** (`view_itemcls_search_response`) shows the stored response of the last search.
- **Request Items** (`request_items`) calls `itemSearchReq`, which posts `selectItemList` with `{lastReqDt}`. `process_registered_items` calls `create_new_item_doctype` for each KRA item: when no ERPNext Item with `item_code = itemNm` exists it creates one (stock UOM `Nos`, registered flag set, registration and modifier ID set to the session user, tax template from `taxTyCd`, a **Standard Selling** Item Price at `dftPrc`). Rows not already in **Registered Items** are appended. It returns "Item search completed"; on failure it logs "eTIMS: Item Search failed" and returns "Oops Bad Request!".
- When KRA returns no data (`resultCd 001`), `Success` is `None`. The stock-movement search on this site crashed on exactly that case (see [Stock Movements](../workflows/stock-movements.md)); `itemSearchReq` uses the same pattern. `[INFERENCE]`: it fails the same way.
- Dead code: the controller also has `consolidate_item_bom` and `itemSaveComposition`, and the form script has `consolidate_bom_items` / `save_item_composition` handlers. They use fields (`item`, `bom_items`, `etims_item_code`) that this DocType does not have, so they cannot run. BOM composition is sent from the BOM form instead ([BOM Sync](../workflows/bom-sync.md)).
- Layout note: the section break `2_item_search_section` is the last entry in the JSON field list, but `field_order` places it before the item search fields, which is how it renders.

## Related pages

- [Item Registration](../workflows/item-registration.md)
- [eTIMS Registered Items](etims-registered-items.md)
- [eTIMS Item Classification](etims-item-classification.md)
- [Item custom fields](item-custom-fields.md)
