---
title: API Reference
order: 70
---

Journey Management exposes **ten** whitelisted methods (decorated with `@frappe.whitelist()`), in five modules under `journey_management/api/`: `tracking` 4, `dashboard` 1, `push` 2, `webhook` 1, `risk_intelligence` 2. All are called as `POST /api/method/journey_management.api.<module>.<function>` with the normal Frappe session cookie (and CSRF token for browser calls) or an API key/secret token. Exactly one is open to guests. Source was read for every entry; behaviour marked *reproduced* was run on the sandbox (Frappe 16.26.3).

| Method | Module | Guest | Purpose |
|---|---|---|---|
| [`checkin`](#checkin) | `tracking` | No | Record a position, detect geofence breaches |
| [`get_active_journeys`](#get_active_journeys) | `tracking` | No | Journeys for the Command Center |
| [`get_journey_tracking`](#get_journey_tracking) | `tracking` | No | Tracking detail for one journey |
| [`sos_alert`](#sos_alert) | `tracking` | No | Raise an SOS: SEV 1 Incident Report plus notifications |
| [`get_compliance_kpis`](#get_compliance_kpis) | `dashboard` | No | KPIs for the Compliance Dashboard |
| [`register_device_token`](#register_device_token) | `push` | No | Register a push token for the current user |
| [`unregister_device_token`](#unregister_device_token) | `push` | No | Deactivate one of the current user's tokens |
| [`receive_threat_alert`](#receive_threat_alert) | `webhook` | **Yes** | Webhook for threat alerts from a provider |
| [`fetch_country_risk`](#fetch_country_risk) and [`fetch_active_alerts`](#fetch_active_alerts) | `risk_intelligence` | No | Query the configured risk provider |


Errors use the standard Frappe envelope: HTTP 4xx/5xx with `exc_type` and a `_server_messages` JSON string. Permission failures raise `frappe.PermissionError` (HTTP 403); validation failures `frappe.ValidationError` (HTTP 417).

## Access rule used by the API

`tracking._user_has_journey_access(journey_plan_doc)` is the narrower per-journey check used by `get_journey_tracking` and `sos_alert`. It returns true when:

1. the user is `Administrator`, or `frappe.has_role("TRM Manager")` or `frappe.has_role("Security Officer")`; or
2. an Employee whose `user_id` is the user appears in the journey's `security_team` rows; or
3. a Contact whose `user` is the user appears in the `client_travelers` rows.

`frappe.has_role` does not exist in this Frappe version, so for every user except `Administrator` the first line raises `AttributeError: module 'frappe' has no attribute 'has_role'` (reproduced for `get_journey_tracking` and noted for `sos_alert`). See [Architecture](./architecture.md#roles-in-code-versus-roles-in-permissions) and [Known issues](./architecture.md). The role is also checked as `Security Officer`, while the DocType permissions and fixtures use `Journey Security Officer`.

`checkin`, `get_active_journeys`, `get_compliance_kpis`, `fetch_*` use plain DocType permission checks (`frappe.has_permission`) instead.

## checkin

`journey_management.api.tracking.checkin(journey_plan, latitude, longitude, check_in_type="scheduled")`

Records a traveller position on a journey, checks it against the journey's active [Geofence Zones](../reference/geofence-zone.md) and logs any breach. Narrative and geometry: [Check-ins and geofence tracking](./check-ins-and-geofences.md).

| Parameter | Type | Notes |
|---|---|---|
| `journey_plan` | string | Name of a Journey Plan, e.g. `JG-JP-2026-00017` |
| `latitude`, `longitude` | float or numeric string | Must be in -90..90 and -180..180 |
| `check_in_type` | string | Documented as `scheduled`, `manual` or `sos`. **Not used**: the value is accepted and ignored |

Checks, in order, and the exact error messages:

| Check | Error |
|---|---|
| Missing or unknown journey | `ValidationError: Journey Plan <name> does not exist.` |
| Not numeric | `ValidationError: Latitude and longitude must be valid numbers.` |
| Out of range | `Latitude must be between -90 and 90.` or `Longitude must be between -180 and 180.` (both `ValidationError`; reproduced for latitude 95) |
| `frappe.has_permission("Journey Plan", doc=..., ptype="read", throw=True)` | `PermissionError` |
| `journey_status` is not `In-Progress` | `Check-in is only allowed for journeys with status 'In-Progress'. Current status: <status>.` |

Effects: writes `last_known_location` (a GeoJSON FeatureCollection holding one Point, coordinates `[longitude, latitude]`) and `last_check_in` on the Journey Plan with `db_set` (`modified` is not updated); for each breach inserts an Info **Comment** on the journey, an **Error Log** row titled `Geofence Breach: <zone> (<entry|exit>)`, and tries a breach SMS (failure logged as `Geofence SMS Failed`, never raised); then commits.

Returns:

```json
{
  "status": "ok",
  "check_in_time": "2026-11-04 09:05:31.212559",
  "breaches": [
    {"zone_name": "...", "zone_type": "Exclusion", "breach_type": "entry", "distance_km": 0.42}
  ],
  "location": {"latitude": -1.28, "longitude": 36.82}
}
```

Only the `Hourly`, `Every 4 Hours` and `Daily` check-in intervals are used by the overdue job; the endpoint itself does not enforce an interval.

## get_active_journeys

`journey_management.api.tracking.get_active_journeys()`

No parameters. Requires read permission on the Journey Plan DocType (`frappe.has_permission("Journey Plan", throw=True)`), then returns **every** matching journey regardless of per-document restrictions: it uses `frappe.get_all`, which ignores user permissions and permission query conditions.

Filter: `docstatus = 1` and `status = "In Progress"` (the `status` field; see [Status fields](./status-fields.md)). Ordered by `departure_date` ascending. Returns a list of dicts:

```json
{
  "name": "JG-JP-2026-00021", "title": "...", "customer": "...",
  "departure_date": "...", "return_date": "...",
  "last_known_location": "{...GeoJSON...}", "last_check_in": "2026-11-04 09:05:31.212559",
  "overall_risk_rating": "Medium", "check_in_frequency": "Hourly",
  "geofences": [
    {"name": "...", "zone_name": "...", "zone_type": "Inclusion",
     "center_latitude": 0.0, "center_longitude": 0.0, "radius_km": 5.0}
  ]
}
```

`geofences` holds only active zones of that journey. On the sandbox the call returned the two `In Progress` journeys for a non-administrator test user.

## get_journey_tracking

`journey_management.api.tracking.get_journey_tracking(journey_plan)`

| Step | Error |
|---|---|
| Unknown journey | `Journey Plan <name> does not exist.` |
| `frappe.has_permission(..., ptype="read", throw=True)` | `PermissionError` |
| `_user_has_journey_access` false | `You do not have permission to view tracking data for this Journey Plan.` |

Returns the keys `journey_plan`, `title`, `journey_status`, `last_known_location`, `last_check_in` (string or null), `check_in_frequency`, `overall_risk_rating`, `geofences` (active zones, same fields as above), `recent_checkins` and `active_alerts`.

- `recent_checkins`: up to 20 Info **Comments** on the journey, newest first, each `{content, creation}`. Despite the name these are **all** Info comments, so they include geofence breach comments, threat alert comments and the "ending soon" reminder, not only check-ins.
- `active_alerts`: up to 10 **Error Log** rows whose `method` field matches `LIKE '%<escaped journey name>%'`. The filter is built with `frappe.db.escape`, which adds its own quotes, so the pattern contains literal quote characters, and geofence Error Log rows store the zone name in `method`, not the journey name. On the sandbox this returns no rows for a journey that has geofence breaches. The TRM Command Center depends on this list.

Known failure: for non-administrators the call raises `AttributeError: module 'frappe' has no attribute 'has_role'` (reproduced as `docs@coale.tech`); the TRM Command Center alert panel and the portal Journey Detail page depend on it.

## sos_alert

`journey_management.api.tracking.sos_alert(journey_plan, latitude, longitude, message="")`

| Step | Error |
|---|---|
| `float(latitude)` / `float(longitude)` | raw `ValueError` for non-numeric input (no range check, unlike `checkin`) |
| Journey missing | `Journey Plan <name> does not exist.` (with an empty name the text has two spaces; reproduced) |
| `_user_has_journey_access` false | `You do not have permission to submit an SOS for this Journey Plan.` (`PermissionError`) |

There is no `frappe.has_permission` check on the DocType and no check of the journey's status: any journey the user can access, in any state, can raise an SOS. On success it:

1. builds the same GeoJSON point as `checkin`;
2. inserts an **Incident Report** with `ignore_permissions=True`: `incident_date` now, `incident_type` `Security`, `severity` `SEV 1 (Critical)`, `status` `Open`, `description` (`SOS ALERT triggered from Journey Plan <name>.` plus `Message from traveler: <message>` with the message HTML-escaped, plus `Location: <lat>, <lon>`), and commits;
3. sends an email to every user holding `TRM Manager` or `Security Officer` (`frappe.sendmail(now=True)`; a failure is logged as `SOS notification failed for <user>`);
4. writes an Error Log titled `SOS ALERT: <journey>`;
5. sends role SMS via `notifications.send_sos_sms` and again via `utils.sms_utils` (template `sos_alert`); failures are logged (`SOS SMS Failed`, `SOS SMS (sms_utils) Failed`) and never raised.

Returns `{"status": "sos_triggered", "incident_report": "<JG-IR-...>", "location": {"latitude": ..., "longitude": ...}}`.

The email loop addresses users through `Has Role` rows with the role name `Security Officer`, not `Journey Security Officer`; users that only hold the latter do not get the email.

## get_compliance_kpis

`journey_management.api.dashboard.get_compliance_kpis()`: requires read on Journey Plan (`frappe.has_permission("Journey Plan", throw=True)`), no parameters. Counts everything, ignoring user permissions. Returns:

| Key | Calculation (all on submitted documents unless noted) |
|---|---|
| `active_journeys` | Journey Plans with `status = "In Progress"` |
| `high_risk_journeys` | `overall_risk_rating` in `High`, `Extreme` |
| `open_incidents` | Incident Reports whose `status` is not `Resolved` or `Closed` |
| `risk_assessment_rate` | submitted Risk Assessments / submitted Journey Plans x 100 (denominator is 1 when there are none), rounded to one decimal; can exceed 100 |
| `briefing_ack_rate` | Briefing Assignments with `acknowledged = 1` / all Briefing Assignments x 100 (denominator 1 when none), rounded to one decimal |
| `risk_distribution` | list of `{rating, count}` over submitted journeys grouped by `overall_risk_rating` |
| `monthly_incidents` | list of `{month: "YYYY-MM", count}` for submitted Incident Reports dated in the last 6 months |

Sandbox output (as `docs@coale.tech`): `active_journeys` 2, `high_risk_journeys` 1, `open_incidents` 0, `risk_assessment_rate` 178.9, `briefing_ack_rate` 55.1. The rate over 100 comes from there being more submitted Risk Assessments than submitted journeys.

## register_device_token

`journey_management.api.push.register_device_token(token, device_type="Web")`

Requires a logged-in user (`AuthenticationError: You must be logged in to register device tokens` otherwise). `token` must be a non-empty string (`ValidationError: Invalid token format`). If a [Device Token](../reference/device-token.md) with this `token` and the current `user` exists, its `last_used` is set and `{"status": "updated"}` is returned; otherwise a Device Token is inserted (`is_active = 1`, `device_type` as passed, `last_used` now) and `{"status": "registered"}` is returned. The insert goes through the DocType validator, which rejects an empty token and one shorter than 20 characters (`Token appears to be invalid (too short)`), and checks that the user exists; the portal itself never calls this method.

## unregister_device_token

`journey_management.api.push.unregister_device_token(token)`

Requires login. Sets `is_active = 0` on the current user's Device Token with this token (a token owned by someone else is silently ignored). Always returns `{"status": "ok"}`.

## receive_threat_alert

`journey_management.api.webhook.receive_threat_alert()`, `allow_guest=True`. URL: `POST /api/method/journey_management.api.webhook.receive_threat_alert`.

**Authentication** is a shared-secret HMAC, not a session:

- the site config key `webhook_secret` must be set; if it is empty every call is rejected and the error `Webhook Security Configuration Missing` is written to the Error Log;
- the caller sends header `X-Webhook-Signature` = hex SHA-256 HMAC of the raw request body using the secret; comparison is constant-time;
- a bad or missing signature raises `AuthenticationError: Invalid webhook signature`.

On the sandbox `webhook_secret` is not set, so the endpoint rejects every request.

Body (JSON; `silent` parse, an empty or invalid body gives `ValidationError: No JSON data received`):

| Field | Required | Notes |
|---|---|---|
| `provider` | Yes | Free text, logged only (`international_sos`, `crisis24`, `test` in the docstring) |
| `event_type` | Yes | `new_alert`, `update_alert` or `cancel_alert`; anything else: `Unknown event type: <x>` |
| `country_code` | Yes | Matched against the **Country** link value stored on Destination Risk Profile and Journey Destination rows (the DocType's `country` field is a Link to Country, whose names are the full country names, e.g. `Kenya`); a two-letter code only matches if a Country record has that name |
| `alert_type`, `severity`, `title` | Yes | Strings; a blank or missing one gives `Missing required field: <name>` |
| `city`, `description`, `reference_id`, `issued_date`, `expiry_date` | No | Only `description` and `reference_id` are used |

`new_alert` and `update_alert` (identical): an Info Comment on every Destination Risk Profile with that country, an Info Comment on every submitted Journey Plan that has a destination in that country **and** whose `status` is `Approved` or `In Progress` (note: `In Progress`, as in the Journey Plan `status` options), and an Error Log titled `Threat Alert: <title>`. `cancel_alert` only writes an Error Log titled `Threat Alert Cancelled: <title>`; it does not remove comments. Returns `{"status": "ok", "message": "Processed <event_type>"}`.

`title` and `description` are put into the comment HTML without escaping, so only a trusted provider should hold the secret. Alerts are not stored as records, which makes `update_alert` duplicate the comments.

## fetch_country_risk

`journey_management.api.risk_intelligence.fetch_country_risk(country_code)`: requires read permission on Destination Risk Profile; returns the dict from the configured provider's `get_country_risk` (the six 1-10 sub-scores `political_stability_score`, `security_threat_score`, `crime_level_score`, `health_risk_score`, `natural_disaster_risk_score`, `infrastructure_quality_score`). The provider comes from the Travel Policy field `risk_intelligence_provider` (`Mock` or `International SOS`; anything else falls back to Mock). Sandbox call with `KE` (Mock provider) returned `political_stability_score` 5, `security_threat_score` 6, `crime_level_score` 5, `health_risk_score` 4, `natural_disaster_risk_score` 1, `infrastructure_quality_score` 4 (the Mock provider adds random jitter, so values change between calls).

## fetch_active_alerts

`journey_management.api.risk_intelligence.fetch_active_alerts(country_code)`: same permission and provider; returns a list of `{alert_type, severity, title, description, issued_date}`. With the `International SOS` provider the adapter raises `International SOS integration not yet configured` for all three provider methods: it is a placeholder. See [Extending](./extending.md) for adding a provider.

## Non-whitelisted functions used by other code

| Function | Module | Called by |
|---|---|---|
| `check_overdue_checkins()` | `api.tracking` | scheduler, every 15 minutes (see [Hooks](./hooks.md#scheduler-events)) |
| `on_journey_plan_update(doc, method)` | `api.tracking` | `doc_events` `on_update`; enqueues `_create_post_journey_review_task` on the `short` queue when `journey_status` changes to `Completed` |
| `on_journey_complete(doc, method=None)` | `api.post_journey` | `doc_events` `on_update`; creates the post-journey ToDo, a completion Comment and Corrective Action Items |
| `send_sos_sms`, `send_geofence_breach_sms`, `send_missed_checkin_sms`, `send_sms_alert`, `send_sms_to_roles` | `api.notifications` | tracking module |
| `get_alert_message`, `send_sms_alert`, `get_role_phone_numbers` | `utils.sms_utils` | tracking module |
| `send_push_notification`, `send_alert_push` | `utils.push_utils` | alert paths |
| `haversine_distance`, `is_point_in_radius`, `check_geofence_breach` | `utils.geo_utils` | `checkin` |
| `calculate_*_risk_score`, `get_risk_rating` | `utils.risk_scoring` | Journey Plan, Risk Assessment |

Both `on_update` handlers react to the transition of `journey_status` to `Completed`; see [Hooks](./hooks.md#document-events) for the duplicate review ToDo that this can cause.
