---
title: K9 Training Aid Item
order: 320
---

Child table: a training aid (name, type) attached to a [K9 Specialization](k9-specialization.md).

**Module:** K9 Training. **Kind:** child table.

## Naming

Child table. Rows are named automatically by Frappe and are only reachable through the parent document.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Aid Name** | `aid_name` | Data | v |  |  | List view. |
| **Type** | `aid_type` | Select |  |  | `Narcotic`, `Explosive`, `Currency`, `Scent Article`, `Decoy`, `Other` | List view. |
| **Description** | `description` | Small Text |  |  |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |

Used as a child table in: [K9 Specialization](k9-specialization.md).

## Behaviour

- No controller logic.

## Related pages

- [K9 Specialization](k9-specialization.md)
- [Reference index](README.md)
