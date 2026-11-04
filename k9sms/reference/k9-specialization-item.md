---
title: K9 Specialization Item
order: 290
---

Child table row on [K9 Specialization](k9-specialization.md) listing a standard training aid for that specialization.

**Module:** K9 Management. **Kind:** child table.

## Naming

Child table. Rows are named automatically by Frappe and are only reachable through the parent document.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Specialization** | `specialization` | Link | v |  | -> K9 Specialization | List view. |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |

Used as a child table in: [K9 Breed](k9-breed.md).

## Linked DocTypes

- [K9 Specialization](k9-specialization.md): via `specialization`

## Behaviour

- No controller logic.

## Related pages

- [K9 Specialization](k9-specialization.md)
- [Reference index](README.md)
