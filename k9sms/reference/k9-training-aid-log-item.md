---
title: K9 Training Aid Log Item
order: 330
---

Child table of [K9 Training Log](k9-training-log.md): training aid used in the session (type, description, quantity or weight).

**Module:** K9 Training. **Kind:** child table.

![K9 Training Aid Log Item training aids](../images/k9-training-log-04-training-aids.png)

## Naming

Child table. Rows are named automatically by Frappe and are only reachable through the parent document.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Aid Type** | `aid_type` | Select | v |  | `Narcotic`, `Explosive`, `Currency`, `Article`, `Decoy`, `Other` | List view. |
| **Description** | `aid_description` | Data |  |  |  | List view. |
| **Quantity/Weight** | `quantity_weight` | Data |  |  |  | List view. |
| **Placement** | `placement` | Data |  |  |  |  |
| **Hide Time (min)** | `hide_time_minutes` | Int |  |  |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |

Used as a child table in: [K9 Training Log](k9-training-log.md).

## Behaviour

- No controller logic.

## Related pages

- [K9 Training Log](k9-training-log.md)
- [Reference index](README.md)
