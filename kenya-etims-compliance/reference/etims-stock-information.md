---
title: eTIMS Stock Information
order: 330
---

# eTIMS Stock Information

`eTIMS Stock Information` is the **Data Search** form for stock. Section 1 pulls the stock movements KRA has recorded for your branch (`selectStockMoveList`) into [eTIMS Stock Movement](etims-stock-movement.md) records. Section 2 sends on-hand quantities to KRA's stock master (`saveStockMaster`). It is a normal DocType named by hash, not a Single. Open it from **eTIMS → Data Search → Stock Information**.

![New eTIMS Stock Information form with the Search Stock Movement and Stock Master Save sections](../images/etims-stock-information-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| *1. Search Stock Movement* | `search_stock_movement_section` | Section Break | | Layout |
| Last Search Date and Time | `last_search_date_and_time` | Datetime | No |  |
| From Date and Time | `from_date_and_time` | Datetime | No |  |
| Search Stock Movement | `search_stock_movement` | Button | No |  |
| View Stock Movement | `view_stock_movement` | Button | No |  |
| *2. Stock Master Save* | `stock_master_save_section` | Section Break | | Layout |
| Consolidate Stock | `consolidate_stock` | Button | No |  |
| Items | `items` | Table | No | → eTIMS Stock Item |
| Save Stock | `save_stock` | Button | No |  |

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

Linked DocTypes: `eTIMS Stock Item`.

## Permissions

| Role | Read | Write | Create | Delete | Submit | Export | Print | Report | Email | Share |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes |  |  | Yes |  | Yes | Yes |
| Sales User | Yes | Yes | Yes | Yes |  |  | Yes |  | Yes | Yes |

## Controller behaviour

- **Search Stock Movement** calls `stockMoveReq`. It checks `can_sync_to_etims` ("Permission Denied: you do not have permission to sync to eTIMS."), posts `selectStockMoveList` with `lastReqDt` from **From Date and Time**, and passes the result to `create_stock_mvnt_doc`. That function creates one eTIMS Stock Movement per `sarNo` not already stored (deduplicated on `stored_and_released_number`). It runs every KRA item through `eTIMS.map_new_item` and maps `itemExprDt` when present. It then sets **Last Search Date and Time**, saves, and returns "Stock move search completed".
- **Observed defect:** when KRA has no movements for the period, the KRA client returns `{"Success": None}` and `create_stock_mvnt_doc` fails with `AttributeError: 'NoneType' object has no attribute 'get'` (screenshot on [Stock Movements](../workflows/stock-movements.md)). Choose an earlier date only if you know movements exist; otherwise the error simply means "no data".
- **Consolidate Stock** (`consolidate_stock`) calls `insert_items`. It takes every Item with `custom_registered_in_tims = 1` and `disabled = 0` and adds or updates an [eTIMS Stock Item](etims-stock-item.md) row with the item's eTIMS code and bin quantity. The quantity comes from this module's own `get_bin_qty`, which looks up the **Stores** leaf warehouse whose **Tax Branch Office** is the user's branch. If no such warehouse exists, it raises `IndexError` (`store_warehouse[0]`). On the documentation site no warehouse has a Tax Branch Office, so this button fails there `[INFERENCE from code]`.
- **Save Stock** (`save_stock`) calls `stockMasterSaveReq`. For the first row with `saved = 0` it posts `saveStockMaster` `{itemCd, rsdQty, regrId/regrNm = owner, modrId/modrNm = modified_by}`, sets `saved = 1`, saves, and calls itself again for the next row. It returns "Stock master saved", or the KRA error of the first failing row. On an exception it logs "eTIMS: Stock Master Save failed" and returns "Oops Bad Request!".

> **Unverified:** Consolidate Stock and Save Stock were not exercised (production device on the documentation site).

## Related pages

- [Stock Movements](../workflows/stock-movements.md)
- [eTIMS Stock Movement](etims-stock-movement.md)
- [eTIMS Stock Item](etims-stock-item.md)
