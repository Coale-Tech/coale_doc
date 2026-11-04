---
title: K9 Medical Cost Item
order: 160
---

Child table row on [K9 Medical Record](k9-medical-record.md) that lists one billable item of a veterinary visit (an `Item`, quantity, rate and amount).

**Module:** K9 Health. **Kind:** child table.

![K9 Medical Cost Item cost items](../images/k9-medical-record-04-cost-items.png)

## Naming

Child table. Rows are named automatically by Frappe and are only reachable through the parent document.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Item** | `item` | Link | v |  | -> Item | List view. |
| **Quantity** | `quantity` | Float |  | 1 |  | List view. |
| **Rate** | `rate` | Currency |  |  |  | List view. |
| **Amount** | `amount` | Currency |  |  |  | Read-only. |
| **Description** | `description` | Small Text |  |  |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |

Used as a child table in: [K9 Medical Record](k9-medical-record.md).

## Linked DocTypes

- `Item` (stock Frappe/ERPNext DocType): via `item`

## Behaviour

- The controller is empty. The amount is computed by the parent: `K9 Medical Record.calculate_costs()` sets `amount = quantity * rate` for every row where both are set, and `total_cost` is the sum of the `amount` values.
- The form script also recalculates on the `quantity` and `rate` fields in the grid.

## Related pages

- [K9 Medical Record](k9-medical-record.md)
- [Reference index](README.md)
