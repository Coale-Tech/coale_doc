---
title: Breed
order: 170
---

A breed master (name, species, productivity notes) used by animals.

**Module:** Herd Management. **Kind:** standard.

![Breed list](../images/herd-management-01-breed-list.png)

## Naming

Named by the value of the `breed_name` field. Title field: `breed_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Breed Name** | `breed_name` | Data | v |  |  | List view. Unique. |
| **Species** | `species` | Select | v |  | Cattle, Goat, Sheep, Other | List view. |
| **Productivity Notes** | `productivity_notes` | Small Text |  |  |  |  |
| **Active** | `active` | Check |  | 1 |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v |  |  |  | v | v | v |
| Dairy System Manager | v | v | v | v |  |  |  | v | v | v |
| Dairy Operations Manager | v | v | v | v |  |  |  | v | v | v |
| Farm Supervisor | v | v | v |  |  |  |  |  |  |  |
| Herd Records Officer | v | v | v |  |  |  |  |  |  |  |
| Animal Health Officer | v |  |  |  |  |  |  |  |  |  |
| Milk Collection Clerk | v |  |  |  |  |  |  |  |  |  |
| Quality Lab User | v |  |  |  |  |  |  |  |  |  |
| Settlement Officer | v |  |  |  |  |  |  |  |  |  |
| Dairy Compliance Officer | v |  |  |  |  |  |  |  |  |  |
| Dairy Executive | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- None.

## Behaviour

- Breed has no controller logic; it is a plain master record.
- The [Animal](animal.md) form links to it.

## Related pages

- [Herd management](../workflows/herd-management.md)
