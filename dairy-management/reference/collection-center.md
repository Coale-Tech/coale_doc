---
title: Collection Center
order: 30
---

A milk reception point such as a chilling plant or buying centre. It owns the default raw milk warehouse that receives stock when collections are submitted.

**Module:** Collection and Quality. **Kind:** standard.

![Collection Center list](../images/collection-center-02-list.png)

![Collection Center form](../images/collection-center-01-form.png)

## Naming

Named by the value of the `center_code` field. Title field: `center_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Center Name** | `center_name` | Data | v |  |  | List view. |
| **Center Code** | `center_code` | Data | v |  |  | List view. Unique. |
| **Company** | `company` | Link | v |  | -> Company | List view. |
| **Farm Site** | `farm_site` | Link |  |  | -> Farm Site |  |
| **Route Region** | `route_region` | Data |  |  |  |  |
| **Default Raw Milk Warehouse** | `default_raw_milk_warehouse` | Link |  |  | -> Warehouse |  |
| **Default Quality Template** | `default_quality_template` | Link |  |  | -> Quality Inspection Template |  |
| **Permit Reference** | `permit_reference` | Link |  |  | -> Dairy Permit |  |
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
- [Farm Site](farm-site.md): via `farm_site`
- `Warehouse` (stock Frappe/ERPNext DocType): via `default_raw_milk_warehouse`
- `Quality Inspection Template` (stock Frappe/ERPNext DocType): via `default_quality_template`
- [Dairy Permit](dairy-permit.md): via `permit_reference`

## Behaviour

- `validate()` upper-cases and trims `center_code`, trims `center_name`, and checks that the farm site, default raw milk warehouse and permit reference belong to the same company.
- A Milk Collection cannot post a Stock Entry unless its center has a `Default Raw Milk Warehouse` (see [Milk Collection](milk-collection.md)).
- `Default Quality Template` is stored on the center for reference; no built-in process reads it.

## Validation messages

| Message | When |
|---|---|
| Farm Site {0} belongs to company {1}, not {2}. | Farm site company differs |
| Warehouse {0} belongs to company {1}, not {2}. | Warehouse company differs |
| Permit {0} belongs to company {1}, not {2}. | Permit company differs |

## Related pages

- [Sites, centers and routes](../workflows/sites-centers-and-routes.md)
