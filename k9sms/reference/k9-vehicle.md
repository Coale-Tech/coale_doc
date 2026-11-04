---
title: K9 Vehicle
order: 420
---

A K9 transport vehicle: identity, assigned handler, K9 compartment safety features and optional telematics.

**Module:** K9 Logistics. **Kind:** tracks changes.

![K9 Vehicle list view](../images/k9-vehicle-01-list.png)

## Naming

By field `vehicle_id`: the document name is the value of `vehicle_id`.

Title field: `vehicle_id`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Vehicle ID** | `vehicle_id` | Data | v |  |  | Unique, list view. |
| **Vehicle Type** | `vehicle_type` | Select | v |  | `SUV`, `Sedan`, `Van`, `Truck`, `Motorcycle`, `Other` | List view, list filter. |
| **Make** | `make` | Data |  |  |  |  |
| **Model** | `model` | Data |  |  |  |  |
| **Year** | `year` | Int |  |  |  |  |
| **License Plate** | `license_plate` | Data |  |  |  |  |
| **VIN** | `vin` | Data |  |  |  |  |
| **Status** | `status` | Select |  | Active | `Active`, `Maintenance`, `Retired` | List view, list filter. |
| **Assigned Handler** | `assigned_handler` | Link |  |  | -> Employee |  |

### K9 Compartment

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Has K9 Compartment** | `has_k9_compartment` | Check |  | 1 |  |  |
| **Heat Alarm Installed** | `heat_alarm_installed` | Check |  |  |  |  |
| **Remote Door Release** | `remote_door_release` | Check |  |  |  |  |
| **Last Sanitization** | `last_sanitization` | Date |  |  |  |  |
| **Next Maintenance Due** | `next_maintenance_due` | Date |  |  |  |  |

### Telematics

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **GPS Tracker ID** | `gps_tracker_id` | Data |  |  |  |  |
| **Temperature Sensor ID** | `temp_sensor_id` | Data |  |  |  |  |
| **Current Temperature (°C)** | `current_temperature` | Float |  |  |  | Read-only. |
| **Last Known Location** | `last_location` | Geolocation |  |  |  | Read-only. |
| **Amended From** | `amended_from` | Link |  |  | -> K9 Vehicle | Hidden. |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v | v | v | v |  |  |
| K9 System Manager | v | v | v | v |  |  |  | v | v | v | v | v |
| K9 Unit Commander | v | v | v |  |  |  |  | v | v | v | v |  |
| K9 Quartermaster | v | v | v |  |  |  |  | v | v | v | v |  |
| K9 Handler | v |  |  |  |  |  |  | v | v | v | v |  |

## Linked DocTypes

- `Employee` (stock Frappe/ERPNext DocType): via `assigned_handler`

## Behaviour

- The Python controller has one whitelisted helper, `check_maintenance_due()`, returning vehicles whose `next_maintenance_due` is due or overdue (used by the Vehicle Utilization dashboard numbers).
- Form script: indicators for maintenance (overdue, due within 7 days, later) and K9 safety features; setting `vehicle_type` to Motorcycle clears `has_k9_compartment`, SUV or Van ticks it.

> **Known defect (observed):** on the sandbox the form shows only empty section headings. The browser console reports `TypeError: Cannot set properties of undefined (setting 'K9 Vehicle')` at the end of `k9_vehicle.js`, which assigns to `frappe.list_link_settings['K9 Vehicle']`, an object this Frappe version does not define. Records can still be created and listed through the API and list view. See [Troubleshooting](../administration/troubleshooting.md).

## Related pages

- [K9 Profile (assigned vehicle)](k9-profile.md)
- [Logistics and feeding workflow](../workflows/logistics-and-feeding.md)
- [Reference index](README.md)
