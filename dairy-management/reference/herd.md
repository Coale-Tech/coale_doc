---
title: Herd
order: 180
---

A group of animals kept together at a farm site, with type, production stage and supervisor.

**Module:** Herd Management. **Kind:** standard.

![Herd list](../images/herd-management-05-herd-list.png)

![Herd form](../images/herd-management-02-herd-form.png)

## Naming

Named by the value of the `herd_name` field. Title field: `herd_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Herd Name** | `herd_name` | Data | v |  |  | List view. Unique. |
| **Company** | `company` | Link | v |  | -> Company | List view. |
| **Farm Site** | `farm_site` | Link |  |  | -> Farm Site |  |
| **Herd Type** | `herd_type` | Select |  |  | Milking, Dry, Heifers, Calves, Bulls, Maternity, Quarantine, Other |  |
| **Production Stage** | `production_stage` | Select |  |  | In Milk, Dry, Replacement, Growing, Breeding, Other |  |
| **Supervisor** | `supervisor` | Link |  |  | -> Employee |  |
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

- `Company` (stock Frappe/ERPNext DocType): via `company`
- [Farm Site](farm-site.md): via `farm_site`
- `Employee` (stock Frappe/ERPNext DocType): via `supervisor`

## Behaviour

- `validate()` trims `herd_name` and checks that the farm site belongs to the same company.
- The form shows a connection to the animals in the herd.

## Validation messages

| Message | When |
|---|---|
| Farm Site {0} belongs to company {1}, not {2}. | Farm site company differs |

## Related pages

- [Herd management](../workflows/herd-management.md)
