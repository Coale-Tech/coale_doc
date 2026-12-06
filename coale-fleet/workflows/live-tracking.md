---
title: Live tracking
order: 410
---

Watch where your vehicles are, review their devices and acknowledge telematics events from one screen in the Coale Fleet web app.

## Before you start

- Devices are imported and positions are arriving; see [Ruptela telematics](ruptela-telematics.md).
- You can sign in to the app at `/coale-fleet`; see [Frontend access](../getting-started/frontend-access.md).
- To see the map you need a Google Maps API key. It is kept in the site configuration as `google_maps_api_key`; a System Manager can enter it on the **Google Maps API** tab of the app's Settings page. Without a key the map area shows a Google error dialog and the rest of the page still works.

Open **Telematics > Live Tracking** in the sidebar. The page has three tabs: **Live Tracking**, **Devices** and **Events**.

## Live Tracking tab

The header carries a **Live** badge and the buttons **Refresh** and **Fit All**. Under it are four cards.

![Live Tracking stat cards: total vehicles, moving vehicles, alerts today and average speed](../images/live-tracking-01-stats.png)

| Card | What it shows |
|---|---|
| Total Vehicles | Number of vehicles with a position, with the line `N moving, M stationary, K without GPS fix` |
| Moving Vehicles | Vehicles whose speed is above 0, with the share of the fleet as a percentage |
| Alerts Today | Telematics Events dated today with severity Critical or Warning (`Critical and warning telematics events`) |
| Avg Speed | Average speed of the moving vehicles, in km/h |

Below the cards are the map and a vehicle list with a **Search vehicles...** box that matches the license plate and the make or model. The map has the toggles **Moving only** and **Auto-follow selected**. Selecting a vehicle in the list centres the map on it. The data is requested again every 30 seconds, and **Refresh** requests it at once.

![Vehicle list on the Live Tracking tab with plate, status and speed for each vehicle](../images/live-tracking-02-vehicle-list.png)

A vehicle's status in the list comes from the Vehicle status: `Available`, `On Trip` and `Reserved` show as Active, `In Maintenance` shows as Maintenance, and anything else shows as Inactive.

The positions come from the whitelisted method `get_all_vehicle_positions` (see the [API reference](../administration/api-reference.md)). It returns every Vehicle that has a telematics device linked, with the device's speed, heading, fuel level, ignition, odometer, engine hours, last sync and behavior score, and the vehicle's last known location and primary driver. It needs read permission on [Telematics Device](../reference/telematics-device.md). A vehicle whose last known location is empty is counted under `without GPS fix`.

> **Unverified:** the Google map was not rendered on the documentation site because no map key is configured there, so marker styling, clustering and **Fit All** were not observed.

## Devices tab

The tab lists every device with the columns Device, Vehicle, IMEI, Last Sync, Status and Actions.

![Devices tab with search, status filter and the device table](../images/live-tracking-03-devices.png)

- **Search** and the **All Status** filter narrow the list. **Refresh** reloads it.
- **New Device** opens a form to create a [Telematics Device](../reference/telematics-device.md).
- The edit icon in a row opens the same form for that device.
- The refresh icon in a row asks Ruptela for that device's current data. It contacts Ruptela, so it works only for users who hold the System Manager or Fleet Manager role and when the integration is enabled.
- Select rows to use the bulk actions **Activate**, **Deactivate** and **Change Status**, which update the status of every selected device.

Click a row to open the device page.

### Device page

The page at `/coale-fleet/devices/<IMEI>` has a header with the device name, `Telematics Device • <IMEI>`, a status badge, **Sync Now** and **Edit**. **Sync Now** contacts Ruptela in the same way as the refresh icon.

![Device page, Overview tab, with device information, connection status and latest position cards](../images/live-tracking-05-device-detail.png)

| Tab | Content |
|---|---|
| Overview | Device Information, Connection Status and Latest Position cards |
| Live Data | Sensor Data and Additional Sensors |
| Location | Device Location map and a Location Info card |
| Events | The 10 most recent events for the device, or `No events recorded` |
| Configuration | Ruptela ID, Last Event Sync, Last Track Sync and Total Engine Hours |

The Latest Position card, the Last Position time, odometer and fuel level on the Overview and Live Data tabs read the field names `latitude`, `longitude`, `last_position_time`, `ignition`, `odometer` and `fuel_level`, which do not exist on the device document. For that reason they show `-, -`, `Never` and `0` for a device with live data. The live values are stored in **Live Location**, **Speed**, **Fuel Level**, **Odometer** and **Ignition** on the device form itself; see [Telematics Device](../reference/telematics-device.md).

## Events tab

The tab lists telematics events with the columns Event, Vehicle, Driver, Time, Severity and Status (`Pending` or `Acknowledged`).

![Events tab with severity and type filters and the event table](../images/live-tracking-04-events.png)

- **Search**, **All Severities** and **All Types** narrow the list; the summary counts are worked out from the 200 most recent events.
- Select rows to use **Acknowledge** or **Dismiss**. Both ask for confirmation and update the selected events; **Dismiss** sets the acknowledged flag to off.
- Click a row to open the event page.

### Event page

The page at `/coale-fleet/events/<id>` shows the event type, id and time, a severity badge and, while the event is pending, an **Acknowledge** button. The cards are Event Details, Location, Event Values, Related and Acknowledgment.

![Event page for a Critical speeding event with details, location and acknowledgment cards](../images/live-tracking-06-event-detail.png)

The Location card shows the coordinates and a note, `Map view coming soon`, instead of a map. How **Acknowledge** stamps the record is described in [Telematics Event](../reference/telematics-event.md).

> **Unverified:** **Acknowledge**, **Dismiss**, **Sync Now** and the bulk device actions change live records or contact Ruptela, so they were not used on the documentation site.

## Who can use the page

The router does not restrict the screen by role. What a user sees depends on the server: the whitelisted methods accept only the roles listed in [Roles and permissions](../getting-started/roles-and-permissions.md), and the lists show only the records the user may read.

## See also

- [Ruptela telematics](ruptela-telematics.md)
- [Telematics Device](../reference/telematics-device.md) and [Telematics Event](../reference/telematics-event.md)
- [SPA guide](spa-guide.md) and [SPA on phones and tablets](mobile-spa.md)
- [Fleet Alert](../reference/fleet-alert.md)
