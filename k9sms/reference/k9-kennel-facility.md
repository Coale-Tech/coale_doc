---
title: K9 Kennel Facility
order: 150
---

A kennel, training ground, medical bay, quarantine or storage facility with capacity and status.

**Module:** K9 Management. **Kind:** tracks changes.

![K9 Kennel Facility list view](../images/k9-kennel-facility-01-list.png)

![K9 Kennel Facility form](../images/k9-kennel-facility-02-form.png)

## Naming

By field `facility_name`: the document name is the value of `facility_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Facility Name** | `facility_name` | Data | v |  |  | Unique, list view. |
| **Facility Type** | `facility_type` | Select | v |  | `Primary Kennel`, `Field Kennel`, `Veterinary Facility`, `Training Center`, `Temporary Housing` | List view, list filter. |
| **Status** | `status` | Select |  | Active | `Active`, `Inactive`, `Under Maintenance` | List view, list filter. |
| **K9 Capacity** | `capacity` | Int | v |  |  |  |
| **Linked Warehouse** | `warehouse` | Link |  |  | -> Warehouse | ERPNext warehouse for inventory tracking |

### Location

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Address** | `address` | Small Text |  |  |  |  |
| **GPS Location** | `geolocation` | Geolocation |  |  |  |  |

### Contact Information

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Contact Person** | `contact_person` | Link |  |  | -> User |  |
| **Contact Phone** | `contact_phone` | Data |  |  | `Phone` |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v | v | v | v |  |  |
| K9 System Manager | v | v | v | v |  |  |  | v | v | v | v | v |
| K9 Unit Commander | v | v | v |  |  |  |  | v | v | v | v | v |
| K9 Quartermaster | v | v |  |  |  |  |  | v | v | v | v | v |
| K9 Handler | v |  |  |  |  |  |  | v | v | v | v | v |

## Linked DocTypes

- `Warehouse` (stock Frappe/ERPNext DocType): via `warehouse`
- `User` (stock Frappe/ERPNext DocType): via `contact_person`

## Behaviour

- No controller logic. `K9 Profile.home_kennel` links here.

## Related pages

- [K9 Profile](k9-profile.md)
- [Kennels workflow](../workflows/handler-assignment-and-kennels.md)
- [Reference index](README.md)
