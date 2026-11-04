---
title: Portal and API Reference
order: 30
---

This page lists every HTTP method the app exposes and every call the traveller portal (`/journeyguard`) makes. All methods are called as `POST /api/method/<dotted path>` with a session cookie and the `X-Frappe-CSRF-Token` header (the portal page injects `window.csrf_token` from `www/journeyguard.py`), except the webhook, which is `allow_guest` and signature-protected. Errors come back in Frappe's standard envelope (`exc_type`, `_server_messages` or `exception`); the exception class decides the HTTP status (`ValidationError` 417, `PermissionError` 403, `AuthenticationError` 401, anything else 500).

Verification in this page: every "live" statement was reproduced on the sandbox by calling the function as `docs-bot1@coale.tech` (roles: Journey HR Manager, Security Officer, TRM Manager, Journey Manager, Journey Executive, Journey Security Officer) or as Administrator. Nothing that sends mail, SMS or push was triggered.

![Portal: My Journeys](../images/portal-desktop-01-journeys.png)

## The portal

| Item | Value |
|---|---|
| URL | `/journeyguard` (and `/journeyguard/<path>`; the route rule maps every sub-path to the same page so client-side routing works) |
| Page | `www/journeyguard.py` + `journeyguard.html`, `no_cache = 1`. It injects the CSRF token and the session user into the page, then loads the built single-page app from `/assets/journey_management/frontend/` |
| Login | The router guard in `frontend/src/router/index.js` sends users with `frappe_user == "Guest"` to `/login`. |
| Build | The SPA is built from `apps/journey_management/frontend` with `yarn build` (or `bench build --app journey_management`); the committed output is in `journey_management/public/frontend`. A 404 on `/journeyguard` means the build output or `bench build` is missing. |
| Offline | A service worker (`sw.js`) caches the shell. The SOS offline queue exists in the worker but is never fed (see [Known issues](./troubleshooting.md#known-issues-verified-on-the-sandbox)). Emergency contacts are cached in the browser after a successful load. |

Portal pages and what they call:

| Route / page | Calls |
|---|---|
| My Journeys | `frappe.client.get_list` on **Journey Plan** |
| Journey Detail | `journey_management.api.tracking.get_journey_tracking` |
| Check In | `journey_management.api.tracking.checkin` |
| SOS | `journey_management.api.tracking.sos_alert` |
| Briefings | `frappe.client.get_list` on **Briefing Assignment**, `frappe.client.get` on `Briefing`, `frappe.client.set_value` on **Briefing Assignment** |
| Emergency Contacts | `frappe.client.get_list` on **Emergency Number** |
| Profile | `frappe.client.get_list` and `frappe.client.set_value` on **Traveler Profile** |

The portal never calls `register_device_token`. Several of these calls ask for fields that do not exist; see "Portal data calls" below.

## Whitelisted methods

### checkin

Method: `journey_management.api.tracking.checkin`.

```
checkin(journey_plan, latitude, longitude, check_in_type="scheduled")
```

Records a check-in. `check_in_type` is accepted but **not used**; every check-in is stored the same way.

| Check | Error |
|---|---|
| Journey Plan missing or does not exist | `ValidationError: Journey Plan <name> does not exist.` |
| `latitude`/`longitude` not numbers | `ValidationError: Latitude and longitude must be valid numbers.` |
| Latitude outside -90..90 | `ValidationError: Latitude must be between -90 and 90.` |
| Longitude outside -180..180 | `ValidationError: Longitude must be between -180 and 180.` |
| No read permission on the plan (`frappe.has_permission(..., ptype="read", throw=True)`) | `PermissionError` |
| `journey_status` is not `In-Progress` | `ValidationError: Check-in is only allowed for journeys with status 'In-Progress'. Current status: <status>.` (live: a completed journey returns this) |

The check does **not** call `_user_has_journey_access`: any user with read permission on the Journey Plan may check in for it. Journey Plan read permission is held by System Manager, TRM Manager, Journey Security Officer, Journey Manager, Journey HR Manager and Journey Executive, so a **Traveler** (client contact) cannot check in from the portal at all; see [Roles and permissions](../getting-started/roles-and-permissions.md).

Effects: sets `last_known_location` (GeoJSON FeatureCollection with one Point, coordinates `[longitude, latitude]`) and `last_check_in` on the plan with `db_set` (no `modified` change, no version), tests every active [Geofence Zone](../reference/geofence-zone.md) of the plan, and for each breach adds an Info Comment to the plan, an Error Log entry and an SMS (see [Notifications](./notifications.md)). Commits.

Returns (illustrative values):

```json
{
  "status": "ok",
  "check_in_time": "2026-11-04 09:31:12.159152",
  "breaches": [
    {"zone_name": "...", "zone_type": "Inclusion", "breach_type": "exit", "distance_km": 33.1}
  ],
  "location": {"latitude": -0.09, "longitude": 34.76}
}
```

Breach rule (`utils/geo_utils.py`): distance is the great-circle (haversine) distance in km to the zone centre; an **Inclusion** zone is breached with `exit` when the distance is greater than `radius_km`, an **Exclusion** zone with `entry` when it is less than or equal. Inactive zones are skipped.

The portal shows geolocation errors itself: `Location permission denied. Please enable GPS access.`, `Location unavailable. Please check your GPS settings.`, `Location request timed out. Please try again.` (10 second timeout), `GPS is not available on this device.`, and for server errors the message from the response or `Check-in failed. Please try again.`

![Portal: check-in page](../images/portal-desktop-02-check-in.png)

### sos_alert

Method: `journey_management.api.tracking.sos_alert`.

```
sos_alert(journey_plan, latitude, longitude, message="")
```

Raises an emergency: creates an [Incident Report](../reference/incident-report.md) (type Security, severity `SEV 1 (Critical)`, status Open, location as GeoJSON, description "SOS ALERT triggered from Journey Plan <name>." plus the HTML-escaped traveller message and the coordinates), commits, then sends e-mail and SMS (see [Notifications](./notifications.md)) and writes an Error Log `SOS ALERT: <journey>`.

Order of checks: `float()` conversion of both coordinates (a non-numeric value raises a plain `ValueError: could not convert string to float: 'x'`, not a Frappe validation error; live), then the journey must exist (`ValidationError: Journey Plan <name> does not exist.`), then `_user_has_journey_access`. Coordinate ranges are **not** validated for SOS.

`_user_has_journey_access` returns True for Administrator, otherwise it calls `frappe.has_role`, which does not exist in this Frappe version (16.26.3 on the sandbox). **For every user other than Administrator the call raises** `AttributeError: module 'frappe' has no attribute 'has_role'` **before the Incident Report is created** (live: called as the TRM Manager user, no incident created). The portal then shows the SOS error state `Failed to send SOS. Please try again.` (or the server message). In practice the SOS button and the Command Center work only for Administrator until this is fixed in the app (replace with `frappe.get_roles()` membership). When the check passes it allows: Administrator, anyone with the role TRM Manager or Security Officer, an Employee linked to the user whose name appears in the plan's security team, and a Contact linked to the user who appears in the plan's client travellers. Otherwise: `PermissionError: You do not have permission to submit an SOS for this Journey Plan.`

Returns: `{"status": "sos_triggered", "incident_report": "JG-IR-2026-00008", "location": {"latitude": ..., "longitude": ...}}` (shape from code; the live run as Administrator on a DOCS journey is the source of the sandbox incident).

Portal behaviour (`SOS.vue`): first tap arms the button ("confirming", reset after 5 seconds), second tap requests GPS (high accuracy, 5 second timeout); if GPS is unavailable or fails the SOS is sent with latitude 0, longitude 0 and the message `SOS activated (no GPS)`; the typed message is trimmed and cut to 500 characters. The page title text is "Press and hold or double-tap to activate".

![Portal: SOS](../images/portal-desktop-05-sos.png)

### get_active_journeys

Method: `journey_management.api.tracking.get_active_journeys`.

```
get_active_journeys()
```

Permission: `frappe.has_permission("Journey Plan", throw=True)`. Returns a list of the submitted (`docstatus = 1`) plans whose `status` is `In Progress`, ordered by `departure_date`, each with `name`, `title`, `customer`, `departure_date`, `return_date`, `last_known_location`, `last_check_in`, `overall_risk_rating`, `check_in_frequency` and `geofences` (active zones: `name`, `zone_name`, `zone_type`, `center_latitude`, `center_longitude`, `radius_km`). Live: works for the TRM Manager user. Used by the [TRM Command Center](../workflows/command-center-and-compliance-dashboard.md).

### get_journey_tracking

Method: `journey_management.api.tracking.get_journey_tracking`.

```
get_journey_tracking(journey_plan)
```

Intended to return `journey_plan`, `title`, `journey_status`, `last_known_location`, `last_check_in` (string or null), `check_in_frequency`, `overall_risk_rating`, `geofences` (active zones including `alert_on_entry`, `alert_on_exit`), `recent_checkins` (the last 20 Info Comments of the plan, `content` and `creation`; these are comments of every kind, not only check-ins) and `active_alerts` (up to 10 Error Log rows `name`, `method`, `error`, `creation`).

Errors: `ValidationError: Journey Plan <name> does not exist.`; `PermissionError` if the user cannot read the plan; and for every user except Administrator **`AttributeError: module 'frappe' has no attribute 'has_role'`** from `_user_has_journey_access` (live). The TRM Command Center calls this method once for every active journey each time it loads or refreshes (`fetch_alerts`, to fill the *Active Alerts* panel), which produces the Server Error dialog below for every non-Administrator user; the panel then stays at "No active alerts." The portal's Journey Detail page calls it too and shows `Failed to load journey details.`

![Command Center: server error](../images/troubleshooting-01-command-center-has-role-error.png)

The `active_alerts` filter matches Error Log `method` (the title of the log entry) against the quoted, SQL-escaped journey name. [Unverified: because the escaped value includes quote characters, the filter may never match a title; the method could not be exercised past the permission error.]

### get_compliance_kpis

Method: `journey_management.api.dashboard.get_compliance_kpis`.

```
get_compliance_kpis()
```

Permission: `frappe.has_permission("Journey Plan", throw=True)`. Returns (live, as the TRM Manager user):

| Key | Calculation |
|---|---|
| `active_journeys` | submitted Journey Plans with `status = "In Progress"` |
| `high_risk_journeys` | submitted plans with `overall_risk_rating` High or Extreme |
| `open_incidents` | **submitted** Incident Reports (`docstatus = 1`) whose status is not Resolved or Closed. Because an Incident Report can only be submitted when Resolved or Closed, this is always 0; a SOS incident (Open, draft) is not counted. |
| `risk_assessment_rate` | submitted Risk Assessments / submitted Journey Plans × 100, one decimal. It exceeds 100 when plans have more than one assessment (live: 178.9) |
| `briefing_ack_rate` | Briefing Assignments with `acknowledged = 1` / all Briefing Assignments × 100 (the portal sets `status`, which does not exist, not `acknowledged`, so portal acknowledgements never count) |
| `risk_distribution` | list of `{rating, count}` for submitted plans grouped by `overall_risk_rating` |
| `monthly_incidents` | list of `{month: "YYYY-MM", count}` for submitted Incident Reports of the last 6 months |

Used by the [Compliance Dashboard](../workflows/command-center-and-compliance-dashboard.md).

### fetch_country_risk and fetch_active_alerts

Method: `journey_management.api.risk_intelligence.fetch_country_risk` and `fetch_active_alerts`.

```
fetch_country_risk(country_code)
fetch_active_alerts(country_code)
```

Permission: `frappe.has_permission("Destination Risk Profile", throw=True)` (read). They call the provider chosen in [Travel Policy](../reference/travel-policy.md) (`Mock` by default). `fetch_country_risk` returns the six sub-scores (`political_stability_score`, `security_threat_score`, `crime_level_score`, `health_risk_score`, `natural_disaster_risk_score`, `infrastructure_quality_score`, each 1 to 10). `fetch_active_alerts` returns a list of `{alert_type, severity, title, description, issued_date}`. Live: `fetch_country_risk` as the TRM Manager user returned the six scores. The Mock provider returns random values and a country-code table (`IQ`, `US`, ...); the built-in table is keyed by two-letter codes while Destination Risk Profile stores Country names, so passing a name such as `Kenya` uses the default base values. With **International SOS** both methods raise `International SOS integration not yet configured`. Nothing in the Desk or portal calls these two methods; they are there for custom clients.

### register_device_token and unregister_device_token

Method: `journey_management.api.push.register_device_token` and `unregister_device_token`.

```
register_device_token(token, device_type="Web")
unregister_device_token(token)
```

| Method | Behaviour | Errors |
|---|---|---|
| `register_device_token` | If a [Device Token](../reference/device-token.md) with the same token and the current user exists, sets `last_used` and returns `{"status": "updated"}`. Otherwise inserts one (is_active 1) and returns `{"status": "registered"}`. The insert is **not** done with `ignore_permissions`, so the caller needs create permission on Device Token (only System Manager has it); a normal user gets a `PermissionError`. | `AuthenticationError: You must be logged in to register device tokens` for Guest (live); `ValidationError: Invalid token format` for an empty or non-string token; the DocType validation `Token appears to be invalid (too short)` for tokens shorter than 20 characters |
| `unregister_device_token` | Sets `is_active = 0` on the caller's own record with that token and returns `{"status": "ok"}` (also when nothing matched). | `AuthenticationError: You must be logged in to unregister device tokens` |

### receive_threat_alert

Method: `journey_management.api.webhook.receive_threat_alert`.

Inbound provider webhook, `allow_guest=True`. Full description, header and body contract in [Notifications](./notifications.md#inbound-provider-webhook).

## Portal data calls (Frappe's generic API)

These are the calls the Vue pages make to `frappe.client.*`; they respect normal DocType permissions. Verified on the sandbox with `docs-bot1@coale.tech`, which holds the desk roles but not the **Traveler** role:

| Page | Request | Result on the sandbox |
|---|---|---|
| My Journeys | `get_list` Journey Plan, fields `name, title, status, overall_risk_rating, start_date, end_date, docstatus`, ordered by `start_date desc` | `DataError: Field not permitted in query: start_date`. The Journey Plan fields are `departure_date` and `return_date`. The page shows "No journeys found" (screenshot above). |
| Profile | `get_list` Traveler Profile, filter `email = <session user>`, fields `*` | `DataError: Field not permitted in query: email`. Traveler Profile has `contact`, not `email`. Page shows `Failed to load profile. Please try again.` |
| Briefings | `get_list` Briefing Assignment, fields `name, briefing, journey_plan, status, acknowledged_on`, filter `contact = <user>`; detail from DocType `Briefing`; acknowledge by setting `status = "Acknowledged"` | `DataError: Field not permitted in query: briefing` when called directly. (The page's screenshot, `portal-desktop-03-briefings.png`, shows only the empty state "No briefings assigned", not the error box; the reason was not established.) Briefing Assignment has `traveler_briefing`, `assigned_to`, `acknowledged`, `acknowledged_on`; the DocType is **Traveler Briefing**, not `Briefing`. |
| Emergency Contacts | `get_list` Emergency Number, fields `name, contact_name, phone_number, type, parent, parenttype` | `DataError: Field not permitted in query: contact_name`. Emergency Number has `service`, `number`, `notes`. The page shows the always-visible hotline card and `Failed to load contacts. Showing cached data if available.` |

![Portal: Emergency Contacts](../images/portal-desktop-04-emergency.png)

Beyond the field names, the **Traveler** role created for client contacts has no permission on any of the 28 DocTypes (checked in the DocType JSON files), so even with correct field names the generic calls would return `PermissionError` for a pure Traveler user. The portal pages that use them are therefore not functional as shipped; the portal's check-in, SOS and journey detail calls require the desk roles named above. See [Troubleshooting](./troubleshooting.md).

![Portal: Profile](../images/portal-desktop-06-profile.png)

## Whitelisted methods at a glance

| Method | Guest | Permission test | Writes |
|---|---|---|---|
| `api.tracking.checkin` | No | read on the Journey Plan | plan location, comments, Error Log |
| `api.tracking.sos_alert` | No | `_user_has_journey_access` (fails for non-Administrator) | Incident Report, Error Log, Communication, e-mail, SMS |
| `api.tracking.get_active_journeys` | No | `has_permission("Journey Plan")` | none |
| `api.tracking.get_journey_tracking` | No | read + `_user_has_journey_access` (fails for non-Administrator) | none |
| `api.dashboard.get_compliance_kpis` | No | `has_permission("Journey Plan")` | none |
| `api.risk_intelligence.fetch_country_risk` / `fetch_active_alerts` | No | `has_permission("Destination Risk Profile")` | none |
| `api.push.register_device_token` / `unregister_device_token` | No (explicit check) | login; DocType create permission for register | Device Token |
| `api.webhook.receive_threat_alert` | **Yes** | HMAC signature | Comments, Error Log |

Every method except the webhook has `@frappe.whitelist()` with the default `allow_guest=False`, so unauthenticated calls are rejected by Frappe before the function runs.
