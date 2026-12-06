---
title: Telematics Device
order: 400
---

A Telematics Device is one GPS tracker, identified by its IMEI, that is fitted to a vehicle and reports positions, events and sensor readings to Coale Fleet through the Ruptela integration.

![Telematics Device form: device identity, SIM card, sensors and Ruptela API configuration](../images/telematics-device-01-form-a.png)

![Telematics Device form: live data with map and telemetry data](../images/telematics-device-01-form-b.png)

- DocType: `Telematics Device` (module Telematics), standard.
- Naming: `field:device_imei`.
- Track changes: yes.
- Linked DocTypes: Vehicle, [Driver](driver.md).

The IMEI is the document name. After the first save the form shows it in the page title and no longer as an editable field.

## Where devices come from

- **Ruptela import.** The [vehicle sync](../workflows/ruptela-telematics.md) creates a device for every Ruptela object it has not seen before and links it to a vehicle. It creates the vehicle too when none matches. Later syncs update the same device in place.
- **By hand.** Create the document from the Desk (**Telematics Device > Add**) or from the SPA Devices tab (**New Device**), enter the IMEI and link the vehicle. A device you create by hand receives no positions until its **Ruptela Object ID** matches an object in Ruptela and the integration is enabled in [Fleet Settings](../getting-started/fleet-settings.md).

The controller of this DocType contains no validation and no events. Everything that changes a device after creation comes from the import jobs or from a user editing the form.

## What updates the device

| Field group | Updated by |
|---|---|
| Last Position Sync, Live Location, Speed, Heading, Ignition, Fuel Level, Odometer, Engine Hours, Tank Capacity (when the tracker reports one), Device Name | Position sync (every 15 minutes) and the manual refresh in the SPA |
| Last Event Sync | Event import for the device |
| Last Track Sync | Track point import for the device |
| Driver Behavior Score | Recalculated at the end of each event import that brought in new events, from the last 30 days of [Telematics Events](telematics-event.md) of the types Speeding, Harsh Braking, Harsh Acceleration, Harsh Cornering and Idling |
| Current Driver | Driver assignment sync (every 30 minutes): set on a `START` assignment, cleared on a `STOP` assignment. You can also set it by hand |

The odometer rule: when Ruptela sends a raw value above `100000` the importer treats it as metres and stores the value divided by 1000.

## Where the device is used

- **SPA Live Tracking.** The [Live Tracking](../workflows/live-tracking.md) screen reads every device with a position, and the **Devices** tab lists devices with search, a status filter and bulk status changes. A device detail page (`/coale-fleet/devices/<IMEI>`) has the tabs Overview, Live Data, Location, Events and Configuration.
- **Dashboards.** The **Devices Online** number card counts devices with the status `Active`. See [Dashboards and number cards](../reports/dashboards-and-number-cards.md).
- **Trip reports.** The telematics blocks of the [SPA and API reports](../reports/spa-and-api-reports.md) read the odometer and engine hours.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| IMEI | `device_imei` | Data | Yes | The tracker's IMEI. It is also the document name, so it cannot be edited after the first save and appears in the page title rather than as a field on the saved form. Ruptela objects are matched to devices by this value. Unique. Shown in list view. |
| Device Name | `device_name` | Data |  | Free-text label. The Ruptela import sets it to the Ruptela object name or the vehicle plate. Shown in list view. |
| Model | `device_model` | Select |  | Tracker hardware model. Options: (blank), `Ruptela FM-Pro4`, `Ruptela FM-Eco4`, `Ruptela FM-Tco4`, `Ruptela FM-Eco4 Light`, `Teltonika FMB920`, `Teltonika FMB140`, `CalAmp LMU-3030`, `Other`. |
| Status | `status` | Select |  | Operational state of the unit. The SPA Devices tab counts only `Active` devices as online, and the Devices Online number card uses the same filter. Options: `Active`, `Inactive`, `Faulty`, `Not Installed`. Default `Active`. Shown in list view. |
| Vehicle | `vehicle` | Link |  | Vehicle that carries the tracker. Events, track points and the Live Tracking tab use this link to show the plate. Links to Vehicle. Shown in list view. |
| **SIM Card** | | Section | | |
| SIM Number | `sim_number` | Data |  | SIM card number inside the tracker. |
| SIM Provider | `sim_provider` | Data |  | Mobile network operator that supplies the SIM. |
| SIM Expiry | `sim_expiry` | Date |  | Date the SIM contract or data plan ends. |
| **Sensors** | | Section | | |
| Has Fuel Sensor | `has_fuel_sensor` | Check |  | Tick when a fuel level probe is wired to the tracker. Reveals Tank Capacity and Fuel Sensor Type. |
| Tank Capacity (L) | `tank_capacity` | Float |  | Tank size in litres, used to interpret the probe reading. Shown when `has_fuel_sensor`. |
| Fuel Sensor Type | `fuel_sensor_type` | Select |  | Probe technology. Options: (blank), `Capacitive`, `Ultrasonic`, `Float`, `CAN Bus`. Shown when `has_fuel_sensor`. |
| Has Temperature Sensor | `has_temp_sensor` | Check |  | Tick when a temperature probe is connected. |
| Has CAN Bus | `has_can_bus` | Check |  | Tick when the tracker reads the vehicle CAN bus (engine hours, RPM, coolant temperature). |
| Has Driver ID Reader | `has_driver_id` | Check |  | Tick when the tracker has a driver identification reader (RFID or iButton). |
| **API Configuration** | | Section | | |
| Ruptela Object ID | `ruptela_object_id` | Data |  | Identifier of the matching object in Ruptela. The importer looks the device up by this value when it syncs positions, events and track points. |
| API Key | `api_key` | Password |  | Device-specific Ruptela API key. Overrides the key in Fleet Settings for this device only. Stored encrypted and never shown in clear text. |
| Last Position Sync | `last_sync` | Datetime |  | Time of the last position sync for this device (the SPA shows it as Last Sync). Read-only. Read-only. |
| Last Event Sync | `last_event_sync` | Datetime |  | Time events were last imported for this device. Read-only. |
| Last Track Sync | `last_track_sync` | Datetime |  | Time track points were last imported for this device. Read-only. |
| **Live Data** | | Section | | |
| Last Location | `last_location` | Geolocation |  | Latest position as a GeoJSON point, set by the position sync and drawn on the form map. Read-only. |
| Last Speed (Km/h) | `last_speed` | Float |  | Speed in km/h at the latest position. Read-only. |
| Last Fuel Level (L) | `last_fuel_level` | Float |  | Latest fuel level reported by the tracker, in litres. The hourly alert check raises a Low Fuel alert from the vehicle's own last fuel level, not from this field. Read-only. |
| Ignition | `ignition_status` | Select |  | Ignition state at the latest position. Options: (blank), `On`, `Off`, `Unknown`. Read-only. |
| Heading (deg) | `last_heading` | Float |  | Compass heading in degrees at the latest position. Read-only. |
| **Telemetry Data** | | Section | | |
| Total Odometer (Km) | `total_odometer` | Float |  | Odometer in km. A raw value above 100000 from Ruptela is treated as metres and divided by 1000 before it is stored. Read-only. |
| Total Engine Hours | `total_engine_hours` | Float |  | Accumulated engine hours reported by the tracker. Read-only. |
| Current Driver | `current_driver` | Link |  | Driver currently assigned to the device. The 30-minute assignment sync sets it when a driver starts driving the vehicle and clears it when the driver stops; the position sync copies it to the vehicle. Links to [Driver](driver.md). Read-only. |
| Driver Behavior Score | `driver_behavior_score` | Float |  | Score from 0 to 100 (higher is better). After each event import that brings in new events, the importer starts at 100 and subtracts 5 for each Critical, 2 for each Warning and 1 for every other Speeding, Harsh Braking, Harsh Acceleration, Harsh Cornering or Idling event of the last 30 days. Read-only. |

The **Device-specific API key** is stored as a Password field: the form masks it and the API never returns it in clear text. Do not paste it into screenshots or tickets.

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes |  |  |  |  | Yes | Yes |

Users without System Manager or Fleet Manager cannot open the form. The SPA pages that list devices call the standard list API, so they show the rows the signed-in user is allowed to read.

## See also

- [Telematics Event](telematics-event.md) and [Telematics Track Point](telematics-track-point.md)
- [Ruptela telematics workflow](../workflows/ruptela-telematics.md)
- [Live tracking in the SPA](../workflows/live-tracking.md)
- [Fleet Settings](../getting-started/fleet-settings.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
