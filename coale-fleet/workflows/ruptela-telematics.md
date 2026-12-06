---
title: Ruptela telematics
order: 400
---

Connect Coale Fleet to your Ruptela account so that devices, vehicles, drivers, positions, events, fuel events, trips and geozones flow in automatically, then check that each import is doing what you expect.

## Before you start

- You have a Ruptela account with API access and an API key.
- You hold the System Manager or Fleet Manager role (see [Roles and permissions](../getting-started/roles-and-permissions.md)). The sync methods stop anyone else with a permission error.
- The scheduler is running on the server. The imports are scheduled jobs; see [Scheduled jobs](../administration/scheduled-jobs.md).

> **Unverified:** the documentation site is connected to a live Ruptela account, so none of the **Test Connection** or **Sync** buttons were pressed. The behaviour below comes from the importer code, and the vehicle and geozone imports were also run against a local stand-in for the Ruptela API that returned four fictional objects and one geozone.

## 1. Enter the connection in Fleet Settings

Open [Fleet Settings](../getting-started/fleet-settings.md) and fill the section **Ruptela API Configuration**: the API URL (it falls back to `https://api.fm-track.com` when empty) and the API key. The key is stored as a password. Tick **Enable Telematics Integration**. Saving with the box ticked and no key gives `Ruptela API Key is required when integration is enabled`.

Choose what to import in **Sync Options**. Each box controls one import:

| Option | What it turns on |
|---|---|
| Sync Vehicles from Ruptela | Creating and updating devices, vehicles and drivers from Ruptela objects |
| Sync Events | Importing events at the end of each position sync |
| Sync Fuel Events | The hourly fuel fill and drain import |
| Sync Trips | The trip import |
| Sync Geozones | Geozones into Fleet Location |
| Sync Ecodriving Scores | Driver scores |
| Sync Driver Assignations | Which driver is driving which vehicle |
| Sync Track History | Reserved for track point import; see [Telematics Track Point](../reference/telematics-track-point.md) |

**Enable Automatic Position Sync** controls the position sync and the assignation sync. When it is off, the buttons in Fleet Settings still work.

Press **Test Connection** to check the key. A good key returns `Connection successful. Found N objects.`

## 2. Import vehicles and devices

Press **Sync Vehicles & Drivers** in Fleet Settings (or let the hourly job do it). The importer:

1. Fetches the Ruptela drivers first, so objects can be labelled with driver names.
2. Fetches every Ruptela object. For each one it finds the [Telematics Device](../reference/telematics-device.md) with the same Ruptela object id or, failing that, the same IMEI, and updates it, or creates a new active device.
3. For a device with no vehicle, looks for a Vehicle whose license plate equals the object's plate number (or the object name when no plate is sent) and links it, or creates the Vehicle. For a device that already has a vehicle, it updates the vehicle's fields from the object.
4. Creates or updates the [Driver](../reference/driver.md) the object reports and links it as the vehicle's driver.
5. Returns a summary such as `Synced 4 objects (4 created, 0 updated)` with the counts `created`, `updated`, `drivers_updated` and the list `errors`.

When the Vehicle Sync box is off, the result is `Vehicle sync is disabled`. When the integration switch is off it is `Telematics integration is disabled`.

![Telematics Device list showing four fictional devices with model, status and vehicle](../images/ruptela-telematics-01-device-list.png)

## 3. Positions, events and fuel events

Once devices exist, three jobs keep them current:

| Job | Schedule | What it does |
|---|---|---|
| Position sync | Every 15 minutes | Reads the last coordinate of every object and writes location, speed, heading, ignition, fuel level, odometer and engine hours onto the matching active device and its vehicle. A position for an object with no device creates the device and vehicle. At the end, with **Sync Events** on, it imports each active device's events |
| Driver assignation sync | Every 30 minutes | On a `START` assignment sets the driver's current vehicle and device, the vehicle's primary driver and the device's current driver. On `STOP` it clears the driver's current vehicle and device and the device's current driver |
| Fuel event sync | Hourly | Creates `Fuel Fill` and `Fuel Drain` events, with a Critical severity for drains |

Each imported event becomes a [Telematics Event](../reference/telematics-event.md), with severity chosen from its type. When an event import brings in events, the device's driver behavior score is recalculated, and every Critical event notifies the Fleet Manager users.

![Telematics Event list showing eleven fictional events with type, severity and device](../images/ruptela-telematics-02-event-list.png)

Raw odometer values from Ruptela above `100000` are divided by 1000 (metres to kilometres) before they are stored.

## 4. Daily imports

| Job | What it does |
|---|---|
| `sync_ecodriving_data` | Reads the last 30 days of ecodriving scores per driver and writes acceleration, braking, cornering, speeding, idling, fuel efficiency and total scores onto the Driver |
| `sync_geozones_from_ruptela` | Creates or updates a [Fleet Location](../reference/fleet-location.md) for each geozone, matched on the Ruptela geozone id. The run on the stand-in returned `Synced geozones: 1 created, 0 updated` |
| `cleanup_old_track_points` | Deletes track points older than **Track History Retention (Days)** |
| `update_driver_behavior_stats` | For each active driver with a primary vehicle, counts the vehicle's Speeding, Harsh Braking, Harsh Acceleration and Idling events over 30 days and writes the counts and a behavior score (100 minus 5 per speeding, 3 per harsh braking, 3 per harsh acceleration and 1 per idling event, between 0 and 100) on the Driver |

The trip import (**Sync Trips** button, or the job) looks back seven days, matches each Ruptela trip to a [Trip](../reference/trip.md) by vehicle and time, and creates or updates the trip with the telematics distance, fuel and driver events. A mileage above 10000 is treated as metres. The summary reads `Synced trips: <n> created, <n> updated`; trips that could not be created are listed in the Error Log under `Trip Create Error - <IMEI>`.

## 5. Check that imports are working

- Open the Telematics Device list and look at **Last Position Sync**: it should be within the last 15 minutes for active devices.
- Open the Telematics Event list sorted by **Event Time** to confirm new events are arriving.
- Open the [Error Log](../administration/logs.md) and look for titles beginning `Ruptela`, `Event Create Error`, `Trip Create Error` or `Event Notification Error`.
- Use [Live tracking](live-tracking.md) in the SPA to see the same data on a map.
- Run a single job by hand with the instructions in [Scheduled jobs](../administration/scheduled-jobs.md).

## Link events and track points to trips

**Link Events to Trips** in Fleet Settings backfills the trip on events and track points that were stored without one. Use it once after the first import of history; it touches every unlinked record.

## Messages you may see

| Message | Meaning |
|---|---|
| `Telematics integration is disabled` | **Enable Telematics Integration** is off |
| `Vehicle sync is disabled` | **Sync Vehicles from Ruptela** is off |
| `Trip sync is disabled in Fleet Settings` | **Sync Trips** is off |
| `Fuel events sync is disabled in Fleet Settings` | **Sync Fuel Events** is off |
| `Ecodriving sync is disabled in Fleet Settings` | **Sync Ecodriving Scores** is off |
| `Synced <n> drivers (<n> new, <n> updated, <n> skipped)` | Result of the driver import |
| `Created <n> fuel event records` | Result of the fuel event import |
| `Updated ecodriving scores for <n> drivers` | Result of the ecodriving import |

More messages and fixes are in [Error messages](../administration/error-messages.md) and [Troubleshooting](../administration/troubleshooting.md).

## See also

- [Fleet Settings](../getting-started/fleet-settings.md)
- [Telematics Device](../reference/telematics-device.md), [Telematics Event](../reference/telematics-event.md), [Telematics Track Point](../reference/telematics-track-point.md)
- [Live tracking](live-tracking.md)
- [API reference](../administration/api-reference.md): the whitelisted Ruptela methods
