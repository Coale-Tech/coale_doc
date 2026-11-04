---
title: Geofence Zone
order: 110
---

A **Geofence Zone** is a circle (centre latitude/longitude and radius in km) attached to a Journey Plan. An `Inclusion` zone is where the traveller is expected to stay; an `Exclusion` zone is an area to avoid. Every check-in is tested against the active zones of the journey and a breach is recorded.

## Screenshots

![Geofence Zone form](../images/geofence-zone-01-form.png)

![Geofence Zone list](../images/geofence-zone-03-list.png)

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Zone Name | `zone_name` | Data | Yes | Shown in list view. |
| Journey Plan | `journey_plan` | Link | Yes | Link to Journey Plan. Shown in list view. |
| Zone Type | `zone_type` | Select | Yes | Options: Inclusion, Exclusion. Default: `Inclusion`. |
| Center Latitude | `center_latitude` | Float | Yes | Precision 6. |
| Center Longitude | `center_longitude` | Float | Yes | Precision 6. |
| Radius (km) | `radius_km` | Float | Yes | Kilometres; must be greater than 0. Default: `5`. |
| Is Active | `is_active` | Check | No | Default: `1`. |
| Description | `description` | Small Text | No |  |
| Alert on Entry | `alert_on_entry` | Check | No | Default: `0`. |
| Alert on Exit | `alert_on_exit` | Check | No | Default: `1`. |
| Alert Recipients | `alert_recipients` | Small Text | No | Comma-separated emails. |

## Naming and document type

Expression naming `GZ-{zone_name}-{####}`. Not submittable. Track changes is on.

## Permissions

| Role | Permlevel | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Share | Email |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | 0 | Yes | Yes | Yes | Yes | - | - | - | Yes | Yes | Yes | - | - |
| TRM Manager | 0 | Yes | Yes | Yes | Yes | - | - | - | Yes | Yes | Yes | - | - |
| Journey Security Officer | 0 | Yes | Yes | Yes | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey Manager | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |

Roles and what they are used for are explained in [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- **Validation.** `Radius (km) must be greater than 0.`, `Center Latitude must be between -90 and 90.`, `Center Longitude must be between -180 and 180.`
- **Breach rule** (`utils/geo_utils.check_geofence_breach`): distance is the haversine great-circle distance in km. An `Inclusion` zone breaches (`exit`) when the point is outside the radius; an `Exclusion` zone breaches (`entry`) when the point is inside it. Only zones with `is_active` are tested.
- `alert_on_entry`, `alert_on_exit` and `alert_recipients` are stored but **not read by the breach code**: every breach of an active zone is recorded and notified regardless of those flags.

## Related pages

- [Reference index](./README.md)
- [Scheduled check-ins and geofences](../workflows/scheduled-check-ins-and-geofences.md)
