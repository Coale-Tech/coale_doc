---
title: Telematics Event
order: 410
---

A Telematics Event is a single occurrence reported by a tracker, such as speeding, harsh braking, idling, a geofence crossing or a fuel drain, stored with its position, severity and an acknowledgement trail.

![Telematics Event form: device, vehicle, event type, time, location and event details](../images/telematics-event-01-form-a.png)

![Telematics Event form: acknowledgement section with the Acknowledged box unticked](../images/telematics-event-01-form-b.png)

- DocType: `Telematics Event` (module Telematics), standard.
- Naming: `hash`.
- Track changes: yes.
- Linked DocTypes: [Telematics Device](telematics-device.md), Vehicle, [Driver](driver.md), [Trip](trip.md), User.

Event names are random 10-character ids (for example `hna1csl626`). The list view sorts by **Event Time**, newest first.

## Where events come from

- **Ruptela event import.** At the end of each 15-minute position sync, when **Sync Events** is on in [Fleet Settings](../getting-started/fleet-settings.md), the importer reads each active device's events from Ruptela and creates one document per event. **Ruptela Event ID** is unique per device, so an event that was already stored is skipped. When an import brings in new events, the device's **Driver Behavior Score** is recalculated. See the [Ruptela telematics workflow](../workflows/ruptela-telematics.md).
- **Fuel events.** The hourly fuel sync creates `Fuel Drain` events with severity `Critical` and `Fuel Fill` events with severity `Info`, with the litres in **Event Value**. See [Fuel Entry](fuel-entry.md) and [Daily Fuel Reconciliation](daily-fuel-reconciliation.md) for how fuel is checked against pumps and tanks.
- **By hand.** Only System Manager can create events from the Desk (Fleet Manager has read and write only). A hand-made event is not linked to a trip automatically and sends no notification.

### Severity

The importer picks the severity from the event type:

| Severity | Event types |
|---|---|
| Critical | Speeding, Jamming, Towing, Fuel Drain |
| Info | Ignition On, Ignition Off, Fuel Fill, Geofence Entry, Geofence Exit |
| Warning | Every other type |

For every Critical event it imports, the importer writes a Notification Log of type Alert, with the subject `<event type> Alert - <vehicle or device>` and the text `A <event type> event was detected for <vehicle or device> at <time>`, for every user who has the [Fleet Manager](../getting-started/roles-and-permissions.md) role.

## What happens when you save

- **Location map.** When both **Latitude** and **Longitude** are filled, the **Location** field is rebuilt as a GeoJSON point that carries the event type and speed. The form shows it as a map.
- **Acknowledgement stamp.** When **Acknowledged** is ticked and **Acknowledged On** is empty, the save sets **Acknowledged On** to the current time and **Acknowledged By** to the current user. Unticking the box later does not clear the two stamps.

## Acknowledging events

| Where | What it does |
|---|---|
| Desk form | Tick **Acknowledged**, optionally write **Notes**, and save. The save stamps **Acknowledged By** and **Acknowledged On** |
| SPA event page (`/coale-fleet/events/<id>`) | The **Acknowledge** button sets **Acknowledged** and the time with `frappe.client.set_value` and shows the toast `Event acknowledged`. Because the time is supplied by the page, the save does not stamp **Acknowledged By**, and the page shows `-` for it |
| SPA Events tab | Select rows and choose **Acknowledge**, then confirm `Are you sure you want to acknowledge <n> event(s)?`. The tab calls `frappe.client.bulk_update` with `acknowledged` set, shows `Events updated successfully`, and the save stamps both fields |
| `acknowledge_event` | Whitelisted method: ticks the box, sets the user and time, stores the notes and saves. Returns `{"success": true, "message": "Event acknowledged"}`. The SPA does not call it |
| `bulk_acknowledge_events` | Whitelisted method: needs write permission on Telematics Event, skips events that are already acknowledged and returns `<n> events acknowledged` with the number it changed. The SPA does not call it |
| `get_unacknowledged_events` | Returns events with **Acknowledged** unticked, newest first, optionally filtered by vehicle, device and severity (default limit 50) |

The bulk method moves on silently when a single event cannot be saved, so the count in the message is the number that did change. The method paths and parameters are in the [API reference](../administration/api-reference.md).

> **Unverified:** the **Acknowledge** buttons in the SPA were not clicked on the documentation site, because acknowledgement changes live records. The behaviour above comes from the page and controller code.

## How the SPA shows an event

The Events tab (see [Live tracking](../workflows/live-tracking.md)) lists Event, Vehicle, Driver, Time, Severity and Status (`Pending` or `Acknowledged`), with filters for severity and type. The event page groups the values into Event Details, Location, Event Values, Related and Acknowledgment. The Location card shows the coordinates, speed, heading and mileage; the map on that page is a placeholder reading `Map view coming soon`.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Telematics Device | `device` | Link |  | Telematics Device that reported the event. Links to [Telematics Device](telematics-device.md). Shown in list view. |
| Vehicle | `vehicle` | Link |  | Vehicle carrying the device when the event happened. Links to Vehicle. Shown in list view. |
| Driver | `driver` | Link |  | Driver identified for the event, when the tracker reports one. Links to [Driver](driver.md). |
| Trip | `trip` | Link |  | Trip the event was linked to by the import or by the backfill. Links to [Trip](trip.md). Read-only. |
| Event Type | `event_type` | Select | Yes | Category of the event. Critical categories (Speeding, Jamming, Towing, Fuel Drain) notify every user with the Fleet Manager role when the importer creates them. Options: `Speeding`, `Harsh Braking`, `Harsh Acceleration`, `Harsh Cornering`, `Idling`, `Geofence Entry`, `Geofence Exit`, `Ignition On`, `Ignition Off`, `Towing`, `Jamming`, `Low Battery`, `Fuel Drain`, `Fuel Fill`, `Maintenance Alert`, `Other`. Shown in list view. |
| Event Time | `event_time` | Datetime | Yes | When the event happened, as reported by the tracker. The list view sorts on this field. Shown in list view. |
| Ruptela Event ID | `ruptela_event_id` | Data |  | Unique identifier from Ruptela. Unique per device; the importer skips an event it has already stored. Read-only. Unique. |
| **Location** | | Section | | |
| Latitude | `latitude` | Float |  | Latitude of the event. Together with Longitude it builds the Location map. |
| Longitude | `longitude` | Float |  | Longitude of the event. |
| Location Map | `location` | Geolocation |  | Map field. Rebuilt on every save as a GeoJSON point carrying the event type and speed. Read-only. |
| Speed (Km/h) | `speed` | Float |  | Speed in km/h when the event happened. |
| Heading (deg) | `heading` | Float |  | Compass heading in degrees. |
| Mileage (Km) | `mileage` | Float |  | Odometer reading in km at the event. |
| **Event Details** | | Section | | |
| Event Value | `event_value` | Float |  | Measured value that triggered the event (for example the speed or the litres drained). |
| Threshold Value | `threshold_value` | Float |  | Limit that was exceeded, when the event is threshold based. |
| Severity | `severity` | Select |  | Info, Warning or Critical. The importer sets Info for Ignition On/Off, Fuel Fill and Geofence Entry/Exit, Critical for Speeding, Jamming, Towing and Fuel Drain, and Warning for every other type. Options: `Info`, `Warning`, `Critical`. Default `Warning`. Shown in list view. |
| Duration (seconds) | `duration_seconds` | Int |  | How long the condition lasted, in seconds. |
| Trip Type | `trip_type` | Select |  | Trip classification reported by the tracker. Options: (blank), `Unknown`, `None`, `Private`, `Business`, `Work`. |
| Description | `description` | Small Text |  | Free text describing the event. |
| **Acknowledgement** | | Section | | |
| Acknowledged | `acknowledged` | Check |  | Tick to mark the event as reviewed. Saving with this ticked stamps Acknowledged By and Acknowledged On. |
| Acknowledged By | `acknowledged_by` | Link |  | User who acknowledged the event. Set automatically. Links to User. Read-only. Shown when `acknowledged`. |
| Acknowledged On | `acknowledged_on` | Datetime |  | Time of acknowledgement. Set automatically. Read-only. Shown when `acknowledged`. |
| Notes | `notes` | Small Text |  | Notes entered by the person acknowledging the event. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes |  |  |  |  | Yes | Yes |

## See also

- [Telematics Device](telematics-device.md) and [Telematics Track Point](telematics-track-point.md)
- [Fleet Alert](fleet-alert.md) for alerts raised by the hourly checks
- [Driver Behavior Log](driver-behavior-log.md), which scores drivers from events
- [Live tracking in the SPA](../workflows/live-tracking.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
