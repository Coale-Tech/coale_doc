---
title: API reference
order: 30
---

Every server method that the Coale GuardaOps web app, the Android app or Desk calls, with its signature, who may call it, what it changes and what it returns. For calling conventions, authentication and the caller matrix see [Developer: API reference](../developer/api-reference.md).

## Conventions that apply to every method

- **URL and verb.** Whitelisted functions are served at `/api/method/<dotted.path>` and accept `GET` or `POST`, with JSON or form parameters, except `mobile_login`, which is `POST` only. Responses are wrapped by Frappe as `{"message": <return value>}`. Errors are returned with an HTTP status of 4xx or 5xx and an exception message (`frappe.throw` becomes `417` for validation errors, `403` for permission errors, `500` for unexpected failures).
- **Authentication.** All methods need a logged-in user (session cookie or API key `Authorization: token <key>:<secret>`) except the two marked **Guest**.
- **Permissions: there are no role checks in these methods.** Any authenticated user can call any method on this page. Where a method reads data it uses `frappe.get_all` or `frappe.db.count`, which do not apply user permissions; where it writes it uses `ignore_permissions=True`. The only restrictions are the checks written in each method (for example "This deployment is not assigned to you"). Role-based access is therefore a matter of which screens the apps show, not of server enforcement; treat the API as open to every user that can log in. This matters for who you give API keys and Employee-linked users.
- **Current employee.** Methods marked *Employee* resolve the caller as `Employee` where `user_id` equals the session user and throw **No Employee record linked to your user account** when there is none.
- **Dates** are `YYYY-MM-DD` strings; datetimes are returned as Frappe serialises them.

## Authentication

### `coale_guardaops.api.auth.mobile_login(usr, pwd)`

*Guest, POST only.* Logs the user in with the standard login manager (so failed attempts count towards Frappe's login rate limits and lock-out) and returns API credentials for the Android app.

- Reuses the user's existing API key and secret when both exist; otherwise generates new keys with `frappe.core.doctype.user.user.generate_keys`.
- Returns `{"api_key", "api_secret", "user", "full_name"}`. The secret is returned in clear on every call. Anyone with the user's password can therefore obtain the permanent token pair; rotate keys from the User form if a phone is lost.
- Errors: `Invalid login credentials` (wrong user or password), `Your account has been locked and will resume after <n> seconds` (too many attempts), or the standard Frappe message for a disabled user.

## Roster, check-in and check-out

### `coale_guardaops.api.mobile.get_my_roster(from_date=None, to_date=None)`

*Employee.* Returns the caller's Guard Deployments between the dates (default: today to today + 7 days) ordered by date then shift type. Each item contains: `name, date, shift_type, client_site, guard_post, employee_name, company, status, roster_schedule, guard_team, check_in_time, check_out_time, is_replacement, planned_employee_name, replacement_reason, supervisor_approved, approved_by, face_verified, face_confidence, override_method, gps_verified, contracted_hours, delivered_hours, is_overtime, overtime_hours`, plus, added per item: `site_latitude`, `site_longitude`, `geofence_radius` (the site's radius or 200) and `template_hash` (hash of the caller's Active face enrollment, or `null`).

### `coale_guardaops.api.mobile.check_in(deployment_name, latitude=None, longitude=None, face_verified=False, face_confidence=None, override_method=None)`

*Employee.* Checks the caller in.

- Throws **This deployment is not assigned to you** if `deployment.employee` is not the caller, and **Can only check in for today's deployment** if the date is not today.
- Delegates to the deployment's `check_in` ([Guard Deployment](../reference/guard-deployment.md)): the status must be `Scheduled` or `No-Show`, otherwise **Cannot check in from status '<status>'. Deployment must be Scheduled or No-Show.** When coordinates are given they are checked against the site geofence; outside the radius it throws **You are <n>m from the site. Must be within <r>m to check in.** unless an `override_method` is supplied (then `gps_verified` is `0` and the check-in proceeds). Without coordinates, `gps_verified` is `0` and no geofence check runs. A site without latitude and longitude skips the check.
- Then writes a [Face Verification Log](../reference/face-verification-log.md) (employee, deployment, `verified`, `confidence_score`, time) whenever `face_verified` is not `None`. A failure to create it is logged as `Face Verification Log creation failed` and ignored.
- Returns `{"status": "ok", "check_in_time": "<datetime>", "face_verified": 0|1}`.

### `coale_guardaops.api.mobile.check_out(deployment_name, latitude=None, longitude=None, face_verified=False, face_confidence=None)`

*Employee.* Same ownership and date checks (**Can only check out for today's deployment**). Status must be `Checked-In`, otherwise **Cannot check out from status '<status>'. Guard must be Checked-In first.** Sets check-out time, status `Checked-Out`, delivered and overtime hours, and creates a submitted HRMS **Attendance** (`Present`) unless one exists for the employee, date and company. Returns `{"status": "ok", "check_out_time", "delivered_hours", "face_verified"}`. There is no geofence check at check-out.

### `coale_guardaops.api.mobile.create_deployment(client_site, guard_post, date=None, shift_type=None, employee=None, guard_team=None)`

*Employee.* Creates a Guard Deployment with status `Scheduled`; `date` defaults to today and `employee` to the caller. Throws **Client Site '<name>' not found**. Company is taken from the target employee. Returns `{"status": "ok", "deployment": "<name>"}`. The deployment has no roster schedule (it counts as ad-hoc in [Monthly Compliance](../reports/monthly-compliance.md)).

### `coale_guardaops.api.mobile.get_open_deployments(date=None)`

Returns deployments of the date (default today) with status `Scheduled` or `No-Show` (fields `name, client_site, guard_post, shift_type, employee_name, status`), ordered by site and post. Despite the docstring it does not filter "without a guard".

## Occurrences and SOS

### `coale_guardaops.api.mobile.report_occurrence(client_site, category, severity, description, guard_post=None, latitude=None, longitude=None, shift_type=None, zone_details=None, arrest_made=None, arrest_details=None, injuries_reported=None, injury_details=None, fatalities_reported=None, fatality_details=None, property_damage=None, damage_details=None, reporter_name=None, reporter_rank=None, reporter_badge_number=None)`

*Employee.* Creates an [Occurrence](../reference/occurrence.md) reported by the caller now. The four Yes/No impact fields default to `No`; reporter name, rank and badge default from the Employee (`employee_name`, `guard_rank`, `gw_number`). Latitude and longitude are stored when they parse as numbers and silently ignored otherwise. The controller then applies its rules: fatalities force `Critical`, injuries raise severity to at least `High`, the client is e-mailed according to the site's notification level, and High or Critical occurrences are auto-assigned to an ops manager. Returns `{"status": "ok", "occurrence": "<name>"}`.

### `coale_guardaops.api.mobile.send_sos(latitude=None, longitude=None, message=None)`

*Employee.* Creates a `Critical` Occurrence of category `Security` with the description `SOS ALERT from <employee name>. <message or "Emergency assistance requested.">`. The site is that of the guard's deployment today (status `Scheduled` or `Checked-In`); otherwise the first Active Client Site of the guard's company, then any Active site, else it throws **No active Client Site found. Please contact your administrator.** Publishes `sos_alert` and tries the server-side SMS (see [Notifications](notifications.md)). Returns `{"status": "ok", "occurrence": "<name>"}`.

## Dashboards and reports used by the apps

### `coale_guardaops.api.mobile.get_coverage_dashboard(company=None)`

Today's deployment counts: returns `{"total_deployments", "checked_in", "checked_out", "no_show", "scheduled", "coverage_pct", "active_occurrences"}`. `coverage_pct = round((checked_in + checked_out) / total * 100, 1)`, `0` with no deployments. `active_occurrences` counts Occurrences whose status is not `Resolved` or `Closed` (not limited to today). With `company`, both counts are limited to that company.

### `coale_guardaops.api.dashboard.get_guards_on_duty()` and `get_no_shows_today()`

Each returns an integer: the number of today's deployments in status `Checked-In` respectively `No-Show`. These feed the Desk number cards.

### `coale_guardaops.api.dashboard.get_national_overview()`

Returns `{"total_sites", "total_guards", "coverage_pct", "active_incidents", "no_shows", "sites"}` for all companies: Active sites, today's deployments, `checked_in / total * 100` (only `Checked-In`, unlike the method above), open Occurrences, today's no-shows and a per-site list (`name, site_name, total_deployments, covered, coverage`) sorted by lowest coverage first. `covered` counts `Checked-In` and `Checked-Out`.

### `coale_guardaops.api.reports.get_deployment_report(site, date=None)`

Forward plan for a site (default date: tomorrow). Rows: `post_location, shift, guard_name, gw_number, dob, team, start_time, end_time, status, deployment_name`. Same query as the [Forward Deployment Plan](../reports/forward-deployment-plan.md) plus `deployment_name`. `site` is required here.

### `coale_guardaops.api.reports.get_hours_summary(site, date=None)`

Returns one object: `contracted_hours, delivered_hours, replacement_hours, overtime_hours` (sums over deployments in status `Checked-In` or `Checked-Out` for the date, default today) and `site_contracted_daily_hours` (from the Client Site). Differs from the Desk [Delivered Hours Summary](../reports/delivered-hours-summary.md), which counts all statuses.

### `coale_guardaops.api.reports.get_reconciliation_report(site, date=None)`

Rows `post, shift, planned_guard, actual_guard, reason_for_change, supervisor_approval, deployment_name` (date default today). Same logic as [Daily Reconciliation](../reports/daily-reconciliation.md); here `site` is required.

### `coale_guardaops.api.reports.get_monthly_compliance(company=None)`

Current-month KPI object: `month` (for example `November 2026`), `attendance_rate`, `no_show_rate`, `sla_adherence`, `resolution_rate`, `face_compliance`, `total_deployments`, `total_attended`, `total_no_shows`, `total_occurrences`, `total_resolved`. Definitions from the code:

- attendance rate = (`Checked-In` + `Checked-Out`) / all deployments of the month; no-show rate likewise for `No-Show`;
- `sla_adherence` = attended deployments with `gps_verified` / attended (the code comment calls this an approximation of "checked in within the grace period");
- `resolution_rate` = Occurrences reported this month in status `Resolved` or `Closed` / all, `100` when there are none;
- `face_compliance` = deployments with `face_verified` / attended.

All rates are rounded to one decimal. This is **not** the Desk [Monthly Compliance](../reports/monthly-compliance.md) report.

### `coale_guardaops.api.reports.approve_replacement(deployment_name)`

Marks a replacement as approved: throws **This deployment is not a replacement** when `is_replacement` is not set; otherwise sets `supervisor_approved = 1`, `approved_by` (the caller's Employee, empty when the user has none) and `approved_at` and saves with permissions ignored. Returns `{"status": "ok", "deployment": "<name>"}`. No role check: any user can approve.

## Profile, teams and master data

### `coale_guardaops.api.mobile.get_my_profile()`

*Employee.* Returns `employee, employee_name, image, gw_number, guard_rank, cell_phone, company_email, company, face_enrolled (bool), enrolled_at, team (team name of the first Guard Team Member row found for the caller), today_deployment ({client_site, shift_type, status} or null)`.

### `coale_guardaops.api.mobile.get_team_dashboard()`

*Employee.* Teams supervised by the caller (else the teams the caller belongs to) as `{"teams": [...], "members": [...]}`. Each team: `name, team_name, role, shift_type, client_site, is_active, rotation_description, member_count`. Each member row is today's deployment of a guard on those teams: `employee, employee_name, gw_number, cell_phone, status, shift_type, check_in_time, face_verified, guard_team, team_name, is_team_lead`. Returns empty lists when the caller has no team. Not called by the apps in this repository.

### `coale_guardaops.api.mobile.create_guard_team(team_name, role, client_site, shift_type=None, supervisor=None, is_active=1, rotation_description=None, members=None)`

*Employee.* Creates a [Guard Team](../reference/guard-team.md); `supervisor` defaults to the caller. `members` is a JSON array (or string) of `{employee, is_team_lead, effective_from, effective_to}`. The controller rejects members already in another active team for the same site and shift (**<name> is already in team '<team>' for the same site and shift.**). Returns `{"status": "ok", "name": "<team>"}`.

### `coale_guardaops.api.mobile.get_link_options(doctype, search_term=None, limit=20)`

Generic dropdown search for any DocType. Special cases: `Client Site` (Active sites by `site_name`), `Employee` (Active employees matching ID or name), `Shift Type`; everything else filters the title field with `LIKE %term%`. Returns a list of `{"name", "label"}`. Because it works for any DocType name and ignores permissions, it can list the names of records in any table to any logged-in user.

### `coale_guardaops.api.mobile.get_client_sites()`

Active sites as `[{"name", "site_name"}]`, up to 100, ordered by name. Not called by the apps in this repository.

### `coale_guardaops.api.mobile.create_client_site(site_name, company, customer, latitude=None, longitude=None, geofence_radius_meters=None)`

Quick-creates an Active [Client Site](../reference/client-site.md). Throws **Client Site '<name>' already exists**. Returns `{"status": "ok", "name", "site_name"}`.

### `coale_guardaops.api.mobile.get_site_posts(client_site)`

Returns `[{"post_name", "shift_type"}]` for the site's Posts table; an empty list if the site does not exist.

## Standby pool

### `coale_guardaops.api.mobile.get_standby_guards(date=None, company=None)`

Flat list of guards from [Standby Pools](../reference/standby-pool.md) of the date (default today): `pool, client_site, shift_type, row_name, employee, employee_name, gw_number, guard_rank, status, skills, deployed_to, phone`.

### `coale_guardaops.api.mobile.create_standby_pool(company, date, guards, client_site=None, shift_type=None)`

Creates a pool; `guards` is a JSON array of `{employee, skills?}`; each row starts `Available`. Returns `{"status": "ok", "name": "<pool>"}`.

### `coale_guardaops.api.mobile.assign_standby_guard(pool_name, guard_row_name, deployment_name)`

Calls the pool's `assign_guard`: the guard row must be `Available` (**<name> is not available**) and the deployment `Scheduled` or `No-Show` (**Cannot assign to deployment in '<status>' status. Only Scheduled or No-Show deployments can receive replacements.**). The deployment keeps the original guard as `planned_employee`, takes the standby guard as `employee`, status goes to `Scheduled`, the guard row becomes `Deployed`. Returns `{"status": "ok", "deployment": "<name>"}`. See the known issue on the replacement reason in [Troubleshooting](troubleshooting.md#known-issues).

## Biometrics and face verification

### `coale_guardaops.api.mobile.check_biometric_consent()`

*Employee.* Returns `{"has_consent": bool, "consent_record": "<BC name>" | null}` for a Face Recognition consent that is not withdrawn.

### `coale_guardaops.api.mobile.grant_biometric_consent()`

*Employee.* Creates a [Biometric Consent](../reference/biometric-consent.md) (type Face Recognition, `consented_via` `In-App`, now) unless an active one exists. Returns `{"status": "ok", "consent_record", "already_existed": bool}`.

### `coale_guardaops.api.mobile.withdraw_biometric_consent()`

*Employee.* Throws **No active biometric consent found** when none. Otherwise marks the consent withdrawn (with time) and sets the caller's Active [Guard Face Enrollment](../reference/guard-face-enrollment.md) to `Revoked`, then commits. The face template itself stays on the enrollment record (see [Data retention](data-retention.md)). Returns `{"status": "ok", "consent_withdrawn": "<name>", "enrollment_revoked": "<name>" | null}`.

### `coale_guardaops.api.retention.handle_consent_withdrawal(employee)`

Administrative variant for any employee: revokes all Active enrollments **and clears `face_template` and `template_hash`**, marks every non-withdrawn consent withdrawn, commits. Returns `{"status": "ok", "enrollments_revoked": <n>}`. No caller in the apps.

### `coale_guardaops.api.face.enroll_face(employee, face_template, template_hash, device_id=None)`

Requires an active consent for `employee` (**No active biometric consent found for <employee>**). Revokes the employee's current Active enrollment, then inserts a new Guard Face Enrollment with the template, hash, the caller as enroller, now, the consent and (optionally) the device. Returns `{"status": "ok", "enrollment", "template_hash"}`. No role check: any user can enroll any employee who has consent. I found no caller in the Android or Vue source.

### `coale_guardaops.api.face.get_face_templates(site, from_date=None, to_date=None)`

Returns `[{"employee", "template_hash", "face_template"}]` for Active enrollments of employees with deployments at the site between the dates (default today to today + 2 days), excluding `No-Show` deployments. The Android template sync calls it.

### `coale_guardaops.api.face.verify_supervisor_pin(client_site, pin)`

Compares `pin` with the site's decrypted **Supervisor PIN** (Password field). Returns `{"valid": true}`, or `{"valid": false, "error": "No supervisor PIN configured for this site"}`, or `{"valid": false, "error": "Invalid PIN"}`. There is no attempt limit, so a PIN can be guessed by repeated calls.

### `coale_guardaops.api.face.log_verification_attempt(employee, deployment=None, verified=False, confidence=0, attempt_number=1, device_id=None, override_method=None, failure_reason=None)`

Creates one Face Verification Log per attempt. Optional fields are only set when the DocType has them (`attempt_number`, `override_method`, `failure_reason`, `device_id`); the sandbox database lacks four of these fields. Returns `{"status": "ok", "log": "<FVL name>"}`.

## Devices, sync and updates

### `coale_guardaops.api.device.register_device(device_id, fcm_token=None, site=None, platform=None, os_version=None, app_version=None, employee=None)`

*Employee.* Creates or updates the [Mobile Device](../reference/mobile-device.md) named `device_id`; the `employee` argument is ignored and replaced by the caller; `last_seen` is set to now. Returns `{"status": "ok", "device": "<name>"}`.

### `coale_guardaops.api.device.send_push_notification(recipients, title, body, data=None)`

Placeholder. Writes a log line and returns `{"status": "ok", "sent_to": <devices with token>}`; sends nothing (see [Notifications](notifications.md)).

### `coale_guardaops.api.sync.sync_offline_actions(actions)`

Batch replay of queued phone actions. `actions` is a JSON array of objects `{action, payload, timestamp, gps?, device_id?}`. `action` is one of `check_in`, `check_out`, `occurrence`, `sos`, `approve_replacement`; `payload` holds the arguments of the matching method (`check_in`/`check_out`: `deployment_name`, `latitude`, `longitude`, `face_verified`, `face_confidence`, `override_method`; `occurrence`: the `report_occurrence` arguments; `sos`: the `send_sos` arguments; `approve_replacement`: `deployment_name`).

- Each action is processed independently. Result list, same order: `{"action": "<type>", "status": "synced", ...}`, `"conflict"` with `error: "Duplicate entry"` on a duplicate entry error, or `"failed"` with `error: "<message>"`. Unknown types fail with **Unknown action type: <type>**.
- A `check_in` for a deployment already `Checked-In`/`Checked-Out` returns `synced` with `note: "already_checked_in"` and changes nothing.
- Ownership and today-only checks of the live `check_in`/`check_out` methods do **not** apply here: a sync payload can check in any deployment by name.
- When the action carries a `device_id` that exists as a Mobile Device, an [Offline Sync Log](../reference/offline-sync-log.md) row is written (`status` Synced, Failed or Conflict, `queued_at` from the action timestamp).
- Commits at the end.

### `coale_guardaops.api.mobile.check_app_update(current_version=None)`

*Guest.* Returns `{"update_available": false}` unless a DocType named **GuardForce Settings** exists with `latest_app_version` set. Then returns `{"update_available": current_version != latest (false when no version is passed), "latest_version", "download_url"}`; the URL comes from `app_download_url`, falling back to a `/files/...GuardaOps-v1.0.0.apk` default. The DocType is not part of the app's source tree in this repository (no `guardforce_settings` folder under the module), so on a standard install the method always answers `update_available: false`.

## Billing

### `coale_guardaops.api.billing.generate_invoices(company, period_start, period_end, billing_mode="per_site")`

Intended to create Sales Invoices from `Checked-Out` deployments (grouped per site or, with `per_client`, per customer) using the post's negotiated or standard rate (hours for Hourly posts, quantity 1 otherwise) and a service item `GUARD-SERVICE` that it creates if missing. **It currently fails** with `Unknown column 'reference_name'`; see [Troubleshooting](troubleshooting.md#known-issues). Nothing in Desk or the apps calls it.

## Methods on documents (called through the document API)

These controller methods are whitelisted and run through `frappe.client`/`run_doc_method` or the form buttons:

| Method | DocType | Behaviour |
|---|---|---|
| `check_in(...)`, `check_out(...)` | [Guard Deployment](../reference/guard-deployment.md) | As above, without the ownership and date checks. The Desk **Check In** and **Check Out** buttons call the mobile API instead. |
| `publish()` | [Roster Schedule](../reference/roster-schedule.md) | Sets `Published`, saves, creates the deployments. Not called by the Desk Publish button (see [Troubleshooting](troubleshooting.md#known-issues)). |
| `assign_guard(guard_row_name, deployment_name)` | [Standby Pool](../reference/standby-pool.md) | See `assign_standby_guard`. |
| `escalate()`, `resolve(resolution_notes=None)`, `close()` | [Occurrence](../reference/occurrence.md) | Status transitions with `escalated_to` / `resolved_by` / `closed_datetime`; saved with permissions ignored. |
| `populate_from_kit()` | [Guard Asset Issue](../reference/guard-asset-issue.md) | Fills the items table from the selected Guard Kit; throws **Select a Guard Kit first**. |

## Related

- [Developer: API reference](../developer/api-reference.md), [Mobile app administration](mobile-app-administration.md)
- [Logs and error messages](logs-and-errors.md)
