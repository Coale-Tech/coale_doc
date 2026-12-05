---
title: Farm Site
order: 20
---

A physical site such as a farm, hub or depot, with company, territory, default warehouse, cost center and map coordinates. Herds, collection centers and permits can point to it.

**Module:** Dairy Operations. **Kind:** standard.

![Farm Site list](../images/farm-site-02-list.png)

![Farm Site form](../images/farm-site-01-form.png)

## Naming

Named by the value of the `site_code` field. Title field: `site_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Site Name** | `site_name` | Data | v |  |  | List view. |
| **Site Code** | `site_code` | Data | v |  |  | List view. Unique. |
| **Company** | `company` | Link | v |  | -> Company | List view. |
| **Territory** | `territory` | Link |  |  | -> Territory |  |
| **Default Warehouse** | `default_warehouse` | Link |  |  | -> Warehouse |  |
| **Default Cost Center** | `default_cost_center` | Link |  |  | -> Cost Center |  |
| **Manager** | `manager` | Link |  |  | -> Employee |  |
| **Latitude** | `latitude` | Float |  |  |  |  |
| **Longitude** | `longitude` | Float |  |  |  |  |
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
- `Territory` (stock Frappe/ERPNext DocType): via `territory`
- `Warehouse` (stock Frappe/ERPNext DocType): via `default_warehouse`
- `Cost Center` (stock Frappe/ERPNext DocType): via `default_cost_center`
- `Employee` (stock Frappe/ERPNext DocType): via `manager`

## Behaviour

- `validate()` upper-cases and trims `site_code`, trims `site_name`, checks the coordinates and checks that the default warehouse and default cost center belong to the same company as the site.
- The form shows connections to Herd, Collection Center and Dairy Permit records that reference the site.

## Validation messages

| Message | When |
|---|---|
| Latitude must be between -90 and 90 degrees. | `latitude` outside the range |
| Longitude must be between -180 and 180 degrees. | `longitude` outside the range |
| Default Warehouse {0} belongs to company {1}, not {2}. | Warehouse company differs |
| Default Cost Center {0} belongs to company {1}, not {2}. | Cost center company differs |

## Related pages

- [Sites, centers and routes](../workflows/sites-centers-and-routes.md)
