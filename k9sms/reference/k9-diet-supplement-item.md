---
title: K9 Diet Supplement Item
order: 60
---

Child table row on [K9 Diet Plan](k9-diet-plan.md): a supplement `Item`, daily amount, frequency and notes.

**Module:** K9 Logistics. **Kind:** child table.

![K9 Diet Supplement Item supplements](../images/k9-diet-plan-03-supplements.png)

## Naming

Child table. Rows are named automatically by Frappe and are only reachable through the parent document.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Supplement** | `supplement_item` | Link | v |  | -> Item | List view. |
| **Daily Amount** | `daily_amount` | Data |  |  |  | List view. |
| **Frequency** | `frequency` | Select |  |  | `Daily`, `Twice Daily`, `Weekly`, `As Needed` | List view. |
| **Notes** | `notes` | Small Text |  |  |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |

Used as a child table in: [K9 Diet Plan](k9-diet-plan.md).

## Linked DocTypes

- `Item` (stock Frappe/ERPNext DocType): via `supplement_item`

## Behaviour

- `validate()` auto-creates the Item master when `supplement_item` does not exist and shows an info message; on failure it shows a warning and asks the user to create the item manually.

## Related pages

- [K9 Diet Plan](k9-diet-plan.md)
- [Reference index](README.md)
