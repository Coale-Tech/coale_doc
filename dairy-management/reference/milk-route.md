---
title: Milk Route
order: 40
---

A collection route that groups suppliers under a collection center, with optional vehicle, driver, field officer and schedule days.

**Module:** Collection and Quality. **Kind:** standard.

![Milk Route list](../images/milk-route-02-list.png)

![Milk Route form](../images/milk-route-01-form.png)

## Naming

Named by the value of the `route_code` field. Title field: `route_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Route Name** | `route_name` | Data | v |  |  | List view. |
| **Route Code** | `route_code` | Data | v |  |  | List view. Unique. |
| **Company** | `company` | Link | v |  | -> Company | List view. |
| **Collection Center** | `collection_center` | Link | v |  | -> Collection Center |  |
| **Vehicle** | `vehicle` | Link |  |  | -> Vehicle |  |
| **Driver** | `driver` | Link |  |  | -> Employee |  |
| **Field Officer** | `field_officer` | Link |  |  | -> Employee |  |
| **Schedule Days** | `schedule_days` | Small Text |  |  |  |  |
| **Active** | `active` | Check |  | 1 |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v |  |  |  | v | v | v |
| Dairy System Manager | v | v | v | v |  |  |  | v | v | v |
| Dairy Operations Manager | v | v | v | v |  |  |  | v | v | v |
| Milk Collection Clerk | v |  |  |  |  |  |  |  |  |  |
| Quality Lab User | v |  |  |  |  |  |  |  |  |  |
| Settlement Officer | v |  |  |  |  |  |  |  |  |  |
| Dairy Compliance Officer | v |  |  |  |  |  |  |  |  |  |
| Dairy Executive | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- `Company` (stock Frappe/ERPNext DocType): via `company`
- [Collection Center](collection-center.md): via `collection_center`
- `Vehicle` (stock Frappe/ERPNext DocType): via `vehicle`
- `Employee` (stock Frappe/ERPNext DocType): via `driver`
- `Employee` (stock Frappe/ERPNext DocType): via `field_officer`

## Behaviour

- `validate()` upper-cases and trims `route_code`, trims `route_name` and checks that the collection center belongs to the same company.
- A route filters [Milk Collection](milk-collection.md) lines (a supplier assigned to another route is rejected) and can narrow a [Milk Settlement](milk-settlement.md).

## Validation messages

| Message | When |
|---|---|
| Collection Center {0} belongs to company {1}, not {2}. | Center company differs |

## Related pages

- [Sites, centers and routes](../workflows/sites-centers-and-routes.md)
