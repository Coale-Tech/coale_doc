---
title: Check-ins and Geofence Tracking
order: 50
---

Tracking has three parts: the `checkin` endpoint that records a position, the geometry that decides whether the position breaches a [Geofence Zone](../reference/geofence-zone.md), and the scheduled job that looks for travellers who stopped checking in. Source: `api/tracking.py` and `utils/geo_utils.py`. The user-facing process is in [Scheduled check-ins and geofences](../workflows/scheduled-check-ins-and-geofences.md) and [Overdue check-in escalation and SOS](../workflows/overdue-check-in-escalation-and-sos.md).

## The check-in call

`journey_management.api.tracking.checkin(journey_plan, latitude, longitude, check_in_type="scheduled")` (full signature and errors in the [API reference](./api-reference.md#checkin)). In order:

1. **Journey exists.** Else `Journey Plan <name> does not exist.`
2. **Coordinates.** Both are converted with `float()`; failure gives `Latitude and longitude must be valid numbers.` Latitude must be within -90 to 90 and longitude within -180 to 180, otherwise `Latitude must be between -90 and 90.` / `Longitude must be between -180 and 180.`
3. **Permission.** `frappe.has_permission("Journey Plan", doc=journey_plan, ptype="read", throw=True)`.
4. **State.** `journey_status` must be `In-Progress`, else `Check-in is only allowed for journeys with status 'In-Progress'. Current status: <status>.` (see [Status field model](./status-fields.md)).
5. **Write the position.** Two `db_set` calls with `update_modified=False`: `last_known_location` (GeoJSON `FeatureCollection` with one `Point`, coordinates in `[longitude, latitude]` order) and `last_check_in` (server time, `now_datetime()`). The check-in is not stored as its own record; the only trace is those two fields (overwritten each time) and any breach comments.
6. **Geofence evaluation.** All active zones of the journey are read (`is_active = 1`) and passed to `check_geofence_breach`.
7. **Record breaches.** For each breach: an Info **Comment** on the Journey Plan (`Geofence breach detected: <entry|exit> zone <b><zone></b> (<Inclusion|Exclusion>). Distance: <km> km.`), an **Error Log** entry titled `Geofence Breach: <zone> (<breach type>)` with the journey, zone, distance and location, and an SMS to TRM Manager and Security Officer through `notifications.send_geofence_breach_sms`. SMS failures are logged as `Geofence SMS Failed` and swallowed.
8. **Commit and return** `{"status": "ok", "check_in_time": "<datetime>", "breaches": [...], "location": {"latitude": ..., "longitude": ...}}`.

`check_in_type` is accepted (`scheduled`, `manual`, `sos` in the docstring) but is not validated, stored or used. The portal never sends it.

Because the position is overwritten, route history is not available from the app. If you need a breadcrumb trail, add a child table or a log DocType and write to it in step 5 (see [Extending the app](./extending.md)).

## Geometry

`utils/geo_utils.py` is pure Python with no Frappe dependency.

### Haversine distance

```python
EARTH_RADIUS_KM = 6371.0

def haversine_distance(lat1, lon1, lat2, lon2):
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    a = sin(dlat/2)**2 + cos(lat1)*cos(lat2)*sin(dlon/2)**2
    return EARTH_RADIUS_KM * 2 * asin(sqrt(a))
```

Great-circle distance in kilometres on a sphere of radius 6371 km. The error against the true ellipsoid is below about 0.5 percent, which is small against zone radii measured in kilometres.

### Zones are circles

A [Geofence Zone](../reference/geofence-zone.md) has a centre (`center_latitude`, `center_longitude`) and `radius_km` (default 5). There are no polygons. The controller rejects a radius `<= 0`, latitude outside -90..90 and longitude outside -180..180. A point is inside when `distance <= radius_km` (boundary inclusive).

### Breach rules

`check_geofence_breach(point_lat, point_lon, geofence_zones)` loops over the zones and skips any whose `is_active` is falsy:

| `zone_type` | Point inside | Point outside |
|---|---|---|
| Inclusion (traveller must stay in) | no breach | breach, `breach_type = "exit"` |
| Exclusion (traveller must stay out) | breach, `breach_type = "entry"` | no breach |

Each breach is `{"zone_name", "zone_type", "breach_type", "distance_km"}`, where `distance_km` is the distance from the point to the zone centre (not to the edge). There is no memory of previous positions: **every** check-in outside an Inclusion zone (or inside an Exclusion zone) raises a new breach, comment, Error Log entry and SMS. A traveller who stays outside the zone and checks in hourly generates an SMS to the control room each hour.

**The `alert_on_entry`, `alert_on_exit` and `alert_recipients` fields are not consulted.** They are fetched by `checkin` and `get_journey_tracking` and returned to callers, but `check_geofence_breach` ignores them: an Inclusion zone with `alert_on_exit` unticked still alerts, and the recipients are always the roles TRM Manager and Security Officer, never the emails in `alert_recipients`.

### Worked example from the sandbox

Journey `JG-JP-2026-00021` has one active zone, `DOCS Kisumu Site Perimeter`: Inclusion, centre (-0.0917, 34.768), radius 5.0 km.

| Position | Result |
|---|---|
| (-0.0917, 34.7680), the centre | `[]`, no breach |
| (-1.2921, 36.8219), Nairobi | `[{'zone_name': 'DOCS Kisumu Site Perimeter', 'zone_type': 'Inclusion', 'breach_type': 'exit', 'distance_km': 264.51064017861864}]` |

Both results are real output from `check_geofence_breach` with the zone read from the database. The sandbox also holds the matching Error Log rows `Geofence Breach: DOCS Kisumu Site Perimeter (exit)` and `Geofence Breach: DOCS Restricted Market District (entry)`, written when the endpoint was exercised during documentation. Journey `JG-JP-2026-00017` shows both zone types: `DOCS Kisumu Operating Area` (Inclusion, 15 km) and `DOCS Restricted Market District` (Exclusion, 1.5 km, centre (-0.1, 34.75)).

## Reading the tracking state

`get_journey_tracking(journey_plan)` returns the position, active zones, the last 20 Info comments and an `active_alerts` list (full shape in the [API reference](./api-reference.md#get_journey_tracking)). Two defects limit its use:

- It calls `_user_has_journey_access`, which calls the non-existent `frappe.has_role`; for every user except `Administrator` it raises `AttributeError: module 'frappe' has no attribute 'has_role'` (reproduced for a TRM Manager user on the sandbox). The Command Center and the portal Journey Detail page both depend on it.
- `active_alerts` filters Error Log by `method LIKE '%<journey>%'` after passing the journey name through `frappe.db.escape`, which adds quote characters. Geofence Error Log titles also carry the zone name rather than the journey name. On the sandbox it matches nothing.

`get_active_journeys()` has no such dependency and works: it returned `JG-JP-2026-00017` (Every 4 Hours, last check-in 2026-11-03 18:00) and `JG-JP-2026-00021` (Hourly) for a TRM Manager user.

## Overdue check-ins

### Expected frequency

| `check_in_frequency` | Minutes in `check_overdue_checkins` | Command Center (JS) | Overdue Check-ins report |
|---|---|---|---|
| Hourly | 60 | 60 | 60 |
| Every 4 Hours | 240 | 240 | 240 |
| Daily | 1440 | 1440 | 1440 |
| Custom | 60 (fallback) | 60 | 480 |
| empty or unknown | 60 | 60 | 240 |

The three consumers use their own tables. The field has no "minutes" companion, so `Custom` has no real interval anywhere. See [Overdue Check-ins](../reports/overdue-check-ins.md) for the report's constants.

### The job

`check_overdue_checkins` is scheduled every 15 minutes (`*/15 * * * *`). Intended logic:

```text
grace, escalation = grace_period_minutes, escalation_delay_minutes   # defaults 30, 60
for each Journey Plan where journey_status = "In-Progress":
    skip if last_check_in is empty            # newly started
    expected = last_check_in + frequency_minutes
    overdue_by = (now - expected) in minutes
    if overdue_by <= 0:                                     skip
    if overdue_by > frequency + grace + escalation:         notify(escalate=True)
    elif overdue_by > grace:                                notify(escalate=False)
    # 0 < overdue_by <= grace: nothing yet
```

`_notify_missed_checkin` emails every user holding `TRM Manager` or `Security Officer` (`frappe.sendmail(..., now=True)`, subject `Missed Check-in Reminder: <journey> (<n> min overdue)` or `ESCALATION — Missed Check-in: ...`), then calls `notifications.send_missed_checkin_sms`. Each recipient failure is logged separately. The job has no memory either: while a journey stays in a notification window every 15-minute run sends again.

**Known issue.** The job never reaches that loop. `_get_grace_period_minutes()` runs `frappe.db.get_value("Alert Configuration", {...}, ["grace_period_minutes", "escalation_delay_minutes"])`, but the [Alert Configuration](../reference/alert-configuration.md) table has the columns `escalation_minutes` and no `grace_period_minutes` or `escalation_delay_minutes`. Calling the function on the sandbox raises `OperationalError (1054, "Unknown column 'grace_period_minutes' in 'SELECT'")`, so every 15-minute run fails and no overdue notification is ever sent. Fix by either adding the two fields to Alert Configuration or by reading `escalation_minutes` and a fixed grace value, then re-test with a journey whose `last_check_in` is old.

The Missed Check-in Alert Configuration that does exist on the sandbox (`DOCS Missed Check-in Escalation`, `escalation_minutes` 45) is disabled (`is_enabled` 0) and would not be selected by the query's `is_enabled = 1` filter even after the column is fixed.

### Command Center overdue count

The TRM Command Center does not use the job. `render_stats()` in `trm_command_center.js` counts a journey as overdue when `now > last_check_in + frequency` (no grace), only for journeys that have a `last_check_in`, using the browser clock. Because it is a different formula from the job and the report, the three numbers can differ for the same journey.

## SOS

`sos_alert` is the other tracking entry point; its behaviour and the `has_role` problem are in the [API reference](./api-reference.md#sos_alert). It does not use geofences or `last_check_in`.

## Extending tracking

- Add a route history: create a child table on Journey Plan (or a log DocType) and write it in step 5 of `checkin`.
- Honour `alert_on_entry`/`alert_on_exit`: filter `breaches` in `checkin` by `breach_type` against the zone flags (the zone dicts already contain them).
- De-duplicate alerts: keep `last_breach_state` per zone and notify only on state change.
- Polygon zones: replace `is_point_in_radius` with a point-in-polygon test and store vertices in a child table.

Add a test in `utils/test_geo_utils.py` for any change to the geometry (see [Testing](./testing.md)).
