---
title: Scheduled Check-ins and Geofences
order: 30
---

While a journey is live, a traveller (or a security team member) reports a position at the agreed interval. Each report is checked against the journey's geofence zones. This page covers setting up the zones, how a check-in is made, what is recorded, and how the control room sees it. What happens when check-ins stop is on [Overdue check-in escalation and SOS](./overdue-check-in-escalation-and-sos.md).

## Goal

A live journey that records its last known position and last check-in time, and that raises a breach record and an SMS whenever a check-in lands outside an Inclusion zone or inside an Exclusion zone.

## Prerequisites

- A submitted [Journey Plan](../reference/journey-plan.md) whose **Journey Status** is `In-Progress` (a check-in on any other value is refused) and, for the dashboards, whose **Status** is `In Progress`. See [Risk-scored Journey Plan](./risk-scored-journey-plan.md), step 3.
- The **Check-in Frequency** field on the journey: Hourly, Every 4 Hours, Daily or Custom.
- The user making the check-in must have Read permission on that Journey Plan (the API checks `frappe.has_permission(..., ptype="read", throw=True)`). Unlike the SOS API it does **not** apply the narrower "team member or client traveller" rule.
- For breach SMS: SMS Settings and a mobile number on the TRM Manager and Security Officer users; see [Settings](../getting-started/settings.md).

## Steps

### 1. Define the geofence zones

**Journey Management → Geofence Zone → Add Geofence Zone**, or `/app/geofence-zone/new`.

![Geofence Zone form](../images/geofence-zone-01-form.png)

| Field | Meaning |
|---|---|
| Zone Name (required) | Free text. The document name is `GZ-<zone name>-<number>`. |
| Journey Plan (required) | The journey the zone applies to. A zone is per journey, not global. |
| Zone Type (required) | **Inclusion**: the traveller must stay inside. **Exclusion**: the traveller must stay outside. |
| Center Latitude / Center Longitude (required) | Decimal degrees, 6 places. Latitude -90 to 90, longitude -180 to 180. |
| Radius (km) (required) | Greater than 0, default 5. Zones are circles; there are no polygons. |
| Is Active | Only active zones are tested. Default on. |
| Alert on Entry / Alert on Exit / Alert Recipients | Stored but **not read by the check-in code**; see "What is not configurable". |

Saving a zone with a radius of 0 or less, or coordinates out of range, fails with `Radius (km) must be greater than 0.`, `Center Latitude must be between -90 and 90.` or `Center Longitude must be between -180 and 180.`

![Geofence Zone list](../images/geofence-zone-03-list.png)

The sandbox has, for `JG-JP-2026-00017`, the Inclusion zone `DOCS Kisumu Operating Area` (15 km) and the Exclusion zone `DOCS Restricted Market District` (1.5 km around -0.1, 34.75); for `JG-JP-2026-00021`, the Inclusion zone `DOCS Kisumu Site Perimeter` (5 km around -0.0917, 34.768).

### 2. Start the journey

Set **Journey Status** to `In-Progress` and **Status** to `In Progress`. After submission these fields are not editable on the form, so they must be set before the document is submitted, or changed by a workflow or API call; see [Status Field Model](../developer/status-fields.md).

### 3. Make a check-in

There is no Check-in button on the Desk form and no check-in record DocType. Three ways exist:

**a) The traveller portal.** The check-in page is `/journeyguard/journeys/<Journey Plan name>/checkin` (for example `/journeyguard/journeys/JG-JP-2026-00021/checkin`). It shows a round **Check In** button. The browser asks for location permission, reads GPS (high accuracy, 10 second timeout) and calls the API. The page normally is reached from the journey's detail page, but that page and the journey list are broken today (see [Traveller portal](./traveller-portal.md)); typing the URL works.

![Portal check-in page](../images/portal-desktop-02-check-in.png)

**b) The REST API**, from any client that holds a logged-in session or an API key and secret:

```
POST /api/method/journey_management.api.tracking.checkin
journey_plan=JG-JP-2026-00021&latitude=-0.0917&longitude=34.768
```

**c) The Desk console or a script**, calling `journey_management.api.tracking.checkin`.

A successful call answers `{"status": "ok", "check_in_time": "<datetime>", "breaches": [...], "location": {"latitude": ..., "longitude": ...}}`. The optional `check_in_type` argument (`scheduled`, `manual`, `sos`) is accepted but not validated, stored or used.

### 4. See the result

Open the Journey Plan: **Last Check-in** shows the time and the hidden **Last Known Location** field holds a GeoJSON point. Open the **TRM Command Center** (`/app/trm-command-center`) to see the journey in the Active Journeys table with its last check-in time; see [TRM Command Center and Compliance Dashboard](./command-center-and-compliance-dashboard.md). The [Overdue Check-ins](../reports/overdue-check-ins.md) report lists journeys whose last check-in is older than the interval.

![Overdue Check-ins report](../images/overdue-check-ins-01-report.png)

## What happens in the background

`journey_management.api.tracking.checkin`, in this order:

1. Journey must exist: `Journey Plan <name> does not exist.`
2. Latitude and longitude must be numbers in range: `Latitude and longitude must be valid numbers.`, `Latitude must be between -90 and 90.`, `Longitude must be between -180 and 180.`
3. Read permission on the journey.
4. `journey_status` must be `In-Progress`: `Check-in is only allowed for journeys with status 'In-Progress'. Current status: <status>.`
5. Writes `last_known_location` (GeoJSON `FeatureCollection` with one `Point`, in `[longitude, latitude]` order) and `last_check_in` (server time) with `db_set` and without changing the modified time. The position is overwritten each time: **no history of positions is kept**.
6. Reads every active zone of the journey and tests the position with the haversine great-circle distance. Inclusion: breach type `exit` when the distance to the centre is greater than the radius. Exclusion: breach type `entry` when the distance is within the radius.
7. For every breach: an Info **Comment** on the Journey Plan (`Geofence breach detected: exit zone <b>DOCS Kisumu Site Perimeter</b> (Inclusion). Distance: 264.51 km.`), an **Error Log** entry titled `Geofence Breach: <zone> (<exit|entry>)`, and an SMS to every TRM Manager and Security Officer user with a mobile number (`Geofence ENTRY|EXIT: Journey <name> entered|exited zone <zone>. Location: <lat>,<lon>.`). An SMS failure is logged as `Geofence SMS Failed` and does not fail the check-in.
8. Commits and returns the breaches in the response.

Real output (read-only call of the geometry helper on the sandbox zone `DOCS Kisumu Site Perimeter`, centre -0.0917, 34.768, radius 5 km): the centre point returns no breach; Nairobi (-1.2921, 36.8219) returns `exit` at 264.51 km.

The code has no memory of earlier positions, so a traveller who stays outside a zone produces a new comment, Error Log row and SMS on **every** check-in.

## What is not configurable

- **Alert on Entry, Alert on Exit, Alert Recipients** on the zone are returned by the API but ignored. Every breach of an active zone is recorded and sent to the two fixed roles, whatever the ticks say.
- **Alert Configuration** is not consulted for geofence alerts.
- E-mail is not sent for breaches; only the comment, the Error Log entry and the SMS.
- Check-in frequency is not enforced when you check in; it matters only to the overdue job and the reports. The three consumers treat `Custom` differently (60, 60 and 480 minutes); see [Overdue check-in escalation and SOS](./overdue-check-in-escalation-and-sos.md).

## Verify

1. Make a check-in with the zone centre as the position: the response has `"breaches": []`.
2. Make one far from an Inclusion zone: the response lists one breach with `breach_type` `exit`, and the Journey Plan gets a new comment.
3. Desk → **Error Log**: a row `Geofence Breach: <zone> (exit)`.
4. Journey Plan: **Last Check-in** is the time of the call.

## Common errors and fixes

| Symptom | Cause | Fix |
|---|---|---|
| `Check-in is only allowed for journeys with status 'In-Progress'. Current status: Pre-Journey.` | The journey's `journey_status` is not `In-Progress` | Set the status before submission, or change it through a workflow or API; the field is locked on a submitted form |
| Journey appears in the Command Center but check-in is refused | `status` is `In Progress` but `journey_status` is not | Align both fields |
| Check-in succeeds but the journey is not in the Command Center | `journey_status` is `In-Progress` but `status` is not `In Progress` | Same |
| `Journey Plan <name> does not exist.` | Wrong name, or the portal sent an empty id | Use the document name, for example `JG-JP-2026-00021` |
| `Insufficient Permission for Journey Plan` | The user cannot read the journey | Grant a role with Read on Journey Plan; see [Roles and permissions](../getting-started/roles-and-permissions.md) |
| A breach is recorded but nobody receives an SMS | SMS Settings empty, or the users have no mobile number, or the user does not hold the role `TRM Manager` or `Security Officer` (the role `Journey Security Officer` is **not** addressed) | Configure SMS Settings, fill mobile numbers, grant the right roles; the Error Log shows `Geofence SMS Failed` |
| SMS flood while a traveller stays outside the zone | No de-duplication | Move the traveller, or deactivate the zone (untick **Is Active**) |
| `AttributeError: module 'frappe' has no attribute 'has_role'` | Not raised by check-in; raised by `get_journey_tracking` and `sos_alert` for non-administrators | See [Command Center](./command-center-and-compliance-dashboard.md) |

## Related pages

- [Reference index](../reference/README.md)
- [Geofence Zone](../reference/geofence-zone.md)
- [Check-ins and geofence tracking (developer)](../developer/check-ins-and-geofences.md)
- [Overdue check-in escalation and SOS](./overdue-check-in-escalation-and-sos.md)
- [Overdue Check-ins](../reports/overdue-check-ins.md)
