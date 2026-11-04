---
title: Kit Item
order: 160
---

**Kit Item** is the child table of [Guard Kit](guard-kit.md) (field `items`): one stock item and quantity in the kit template, plus how often it should be replaced.

![Items grid on a Guard Kit](../images/kit-item-01-items-grid.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Item** | `item` | Link | Yes | ERPNext **Item**. |
| **Item Name** | `item_name` | Data |  | Name for display. Read-only. Fetched from `item.item_name`. |
| **Quantity** | `quantity` | Int | Yes | Quantity per guard. Default 1. Default `1`. |
| **Replacement Cycle (months)** | `replacement_cycle_months` | Int |  | Months after which the item should be replaced. Informational: no code or report reads it. |

## Naming, type and linked DocTypes

Child table (`istable`). Rows have no name of their own that users see; they are edited inside the parent form. Submittable: no.

Child table (`istable = 1`, editable grid) of [Guard Kit](guard-kit.md). Links to the stock **Item**.

## Permissions

The DocType JSON defines no permission rows. A row of this child table is read and written through its parent document, so access follows the parent's permissions.

## Behaviour

No controller. `Guard Asset Issue.populate_from_kit` copies `item`, `item_name` and `quantity`; `events.employee.on_update` copies `item` and `quantity` into the Material Request items.

## Related pages

- [Guard Kit](guard-kit.md)
- [Guard Asset Issue](guard-asset-issue.md)
