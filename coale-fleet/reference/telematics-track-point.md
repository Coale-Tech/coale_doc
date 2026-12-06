---
title: Telematics Track Point
order: 420
---

A Telematics Track Point is one recorded position of a device, with speed, odometer, fuel level and engine data, kept for a limited number of days so that a vehicle's route can be replayed and fuel burned can be estimated.

![Telematics Track Point form: device, vehicle, timestamp, position, speed and sensor values](../images/telematics-track-point-01-form.png)

- DocType: `Telematics Track Point` (module Telematics), standard.
- Naming: `hash`.
- Linked DocTypes: [Telematics Device](telematics-device.md), Vehicle, [Trip](trip.md).

## Retention

Track points are removed by the daily job `cleanup_old_track_points`. It deletes every point whose **Timestamp** is older than **Track History Days** in [Fleet Settings](../getting-started/fleet-settings.md) (30 on the documentation site). Nothing is archived. See [Scheduled jobs](../administration/scheduled-jobs.md).

## How track points are used

- **Route replay.** `get_vehicle_track(device, from_time, to_time)` returns the points of a device in a time window as a list and as GeoJSON, with the device, vehicle, window and `total_points`. See the [API reference](../administration/api-reference.md).
- **Trip Reports.** The SPA Trip Reports page and the vehicle utilization report estimate fuel burned from drops in **Fuel Level** between consecutive points, and distance from positive differences in **Odometer**. See [SPA and API reports](../reports/spa-and-api-reports.md).
- **Last location.** The vehicle utilization report returns the most recent point as `last_location`.

## How track points get created

The Ruptela importer contains a helper, `create_track_point`, that builds a track point from a position record, finds the matching [Trip](trip.md) for the vehicle and time, and inserts the document. In this version no scheduled job, button or API method calls the helper, and nothing writes **Last Track Sync** on the device. Track points therefore exist only when they are created by hand or loaded in bulk; the six points on the documentation site, used for the screenshot, were inserted directly.

The administrator method `link_events_to_trips` is a one-off backfill. It matches events and track points that have a vehicle and a time but no trip to the trip that covers that time, and recalculates the telematics totals on the affected trips. It is meant to be started from [Fleet Settings](../getting-started/fleet-settings.md) and touches every unlinked record, so run it deliberately.

> **Unverified:** the backfill was not run on the documentation site, because it rewrites records across the whole database.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Device | `device` | Link | Yes | Telematics Device that recorded the point. Links to [Telematics Device](telematics-device.md). |
| Vehicle | `vehicle` | Link |  | Vehicle the device was fitted to. Links to Vehicle. |
| Timestamp | `timestamp` | Datetime | Yes | Time the tracker recorded the point. The daily cleanup deletes points whose timestamp is older than the Track History Days setting. Shown in list view. |
| Latitude | `latitude` | Float | Yes | Latitude in decimal degrees. Shown in list view. |
| Longitude | `longitude` | Float | Yes | Longitude in decimal degrees. Shown in list view. |
| Altitude (m) | `altitude` | Float |  | Altitude in metres. |
| Speed (Km/h) | `speed` | Float |  | Speed in km/h. Shown in list view. |
| Heading (deg) | `heading` | Float |  | Compass heading in degrees. |
| Satellites | `satellites` | Int |  | Number of GPS satellites in the fix. |
| **Telemetry Data** | | Section | | |
| Odometer (Km) | `odometer` | Float |  | Odometer in km. The Trip Reports API uses positive differences between consecutive points as distance. Shown in list view. |
| Fuel Level (L) | `fuel_level` | Float |  | Fuel level in litres. The Trip Reports API takes drops between consecutive points as fuel burned. |
| Engine Hours | `engine_hours` | Float |  | Engine hours at the point. |
| Ignition On | `ignition` | Check |  | Ticked when the ignition was on. |
| Engine RPM | `engine_rpm` | Int |  | Engine revolutions per minute (CAN bus devices). |
| Coolant Temp (C) | `coolant_temp` | Float |  | Coolant temperature in degrees Celsius (CAN bus devices). |
| Trip | `trip` | Link |  | Trip the point belongs to. Links to [Trip](trip.md). |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes |  |  |  |  |  | Yes | Yes |
| Fleet Manager | Yes |  |  |  |  |  | Yes | Yes |

Track points are read-only for every role. They are written only by the importer or by direct database insertion.

## See also

- [Telematics Device](telematics-device.md) and [Telematics Event](telematics-event.md)
- [Ruptela telematics workflow](../workflows/ruptela-telematics.md)
- [SPA and API reports](../reports/spa-and-api-reports.md)
