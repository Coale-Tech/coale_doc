---
title: eTIMS Stock Item
order: 340
---

# eTIMS Stock Item

`eTIMS Stock Item` is the child table **Items** in section **2. Stock Master Save** of [eTIMS Stock Information](etims-stock-information.md). Each row is one item whose remaining quantity is sent to KRA's `saveStockMaster`.

## Fields

| Field label | Fieldname | Type | Required | Notes |
|---|---|---|---|---|
| Item Code | `item_code` | Link | No | → Item; In list view |
| eTIMS Code | `etims_code` | Data | No | In list view |
| Quantity | `quantity` | Float | No | In list view |
| Saved | `saved` | Check | No | Default `0`; In list view |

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

Linked DocTypes: `Item`.

## Permissions

Child table: no permissions of its own. Access follows the parent document.

## Controller behaviour

No controller of its own. **Consolidate Stock** on the parent fills `item_code`, `etims_code` and `quantity`. **Save Stock** sends each row with `saved = 0` and then sets `saved = 1`, so a row is not sent twice. Clear **Saved** to send a row again.

## Related pages

- [eTIMS Stock Information](etims-stock-information.md)
