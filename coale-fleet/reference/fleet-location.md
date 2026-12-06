---
title: Fleet Location
order: 50
---

A Fleet Location is a named place or geozone, such as a depot, a customer yard or a fuel station. Routes use locations as origin, destination and waypoints, and the telematics sync creates them from geozones.

![Fleet Location form with a circular geozone](../images/fleet-location-01-form.png)

- DocType: `Fleet Location` (module Fleet Management), standard.
- Naming: `field:location_name`.
- Track changes: yes.

![Fleet Location list](../images/fleet-location-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Location Name | `location_name` | Data | Yes | Unique name. The document is named after it. Unique. Shown in list view. |
| Ruptela Geozone ID | `ruptela_geozone_id` | Data |  | Filled by the telematics sync. Read-only. |
| Last Sync | `last_sync` | Datetime |  | Last time the geozone was synchronised. Read-only. |
| Description | `description` | Small Text |  |  |
| Is Active | `is_active` | Check |  | Default `1`. |
| Geozone Type | `geozone_type` | Select |  | Circle needs latitude, longitude and radius. Polygon needs polygon coordinates. Options: `Circle`, `Polygon`, `Rectangle`. Default `Circle`. Shown in list view. |
| Latitude | `latitude` | Float |  | Required for Circle geozones. Shown when `eval:doc.geozone_type=='Circle'`. |
| Longitude | `longitude` | Float |  | Required for Circle geozones. Shown when `eval:doc.geozone_type=='Circle'`. |
| Radius (meters) | `radius_meters` | Float |  | Required for Circle geozones. Must be greater than 0. Shown when `eval:doc.geozone_type=='Circle'`. |
| **Location Details** | | Section | | |
| Location | `location` | Geolocation |  | Map data built from the fields above when you save. |
| Polygon Coordinates | `polygon_coordinates` | Code |  | JSON list of at least three [longitude, latitude] pairs, for Polygon geozones. Shown when `eval:doc.geozone_type=='Polygon'`. |
| **Alert Settings** | | Section | | |
| Alert on Entry | `alert_on_entry` | Check |  | Raise an alert when a vehicle enters the zone. Default `1`. |
| Alert on Exit | `alert_on_exit` | Check |  | Raise an alert when a vehicle leaves the zone. Default `1`. |
| Notify Fleet Manager | `notify_fleet_manager` | Check |  | Notify Fleet Managers about those alerts. Default `1`. |
| Send SMS Alert | `send_sms_alert` | Check |  | Also send an SMS. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |

## What happens when you save

How the geozone is checked depends on **Geozone Type**.

| Geozone Type | Required | Error when missing |
|---|---|---|
| Circle | Latitude, Longitude and a Radius greater than 0 | `Latitude and Longitude are required for Circle geozones`, `Radius must be greater than 0 for Circle geozones` |
| Polygon | Polygon Coordinates with at least three points | `Polygon Coordinates are required for Polygon geozones`, `Invalid polygon coordinates JSON: Polygon must have at least 3 coordinate pairs`, and `Invalid polygon coordinates JSON: {0}` for text that is not valid JSON |

On a valid save the **Location** map field is rebuilt from your values (a point with its radius for a circle, an outline for a polygon). Rectangle is available in the list but has no checks and builds no map data.

Polygon Coordinates is a JSON list of `[longitude, latitude]` pairs, for example `[[36.80, -1.28], [36.84, -1.28], [36.84, -1.31]]`.

## How locations are used

- A [Route](route.md) takes its Origin and Destination from locations, and a Route Waypoint points to one.
- The Coale Fleet web app downloads the location list for offline use.
- When the telematics sync reads geozones from the tracking provider, it creates or updates a Fleet Location and stores the provider's geozone ID. Locations you create by hand have no geozone ID.
- The entry and exit alert settings (**Alert on Entry**, **Alert on Exit**, **Notify Fleet Manager**, **Send SMS Alert**) are stored with the location.

> **Unverified:** the entry and exit alert settings could not be exercised, because geofence events come from live telematics data that the documentation environment does not receive. No process in this release reads these four fields.

## See also

- [Route](route.md), [Fleet Region](fleet-region.md)
- [Routes and locations](../workflows/routes-and-locations.md)
- [Telematics Device](telematics-device.md)
