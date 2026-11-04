---
title: API reference (developer)
order: 50
---

How to call the Coale GuardaOps server API, how authentication works, and which client calls which method. The per-method signatures, effects and return shapes are in [Administration: API reference](../administration/api-reference.md); this page covers conventions and the caller matrix.

## Calling a method

All methods are Python functions marked `@frappe.whitelist()` in `coale_guardaops/api/`. They are reachable at `/api/method/<dotted.path>`.

```bash
# 1. Log in (guest-callable, POST only) and keep the token pair
curl -X POST https://<site>/api/method/coale_guardaops.api.auth.mobile_login \
  -H 'Content-Type: application/json' \
  -d '{"usr": "<user>", "pwd": "<password>"}'
# => {"message": {"api_key": "...", "api_secret": "...", "user": "...", "full_name": "..."}}

# 2. Call a method with token authentication
curl https://<site>/api/method/coale_guardaops.api.mobile.get_my_roster \
  -H 'Authorization: token <api_key>:<api_secret>'
# => {"message": [ {deployment...}, ... ]}

# 3. POST with JSON arguments
curl -X POST https://<site>/api/method/coale_guardaops.api.mobile.check_in \
  -H 'Authorization: token <api_key>:<api_secret>' \
  -H 'Content-Type: application/json' \
  -d '{"deployment_name": "DEP-2026-00006", "latitude": -1.2634, "longitude": 36.8040}'
```

In the browser, `frappe.call({ method: "coale_guardaops.api.mobile.get_my_roster", args: {...} })` from Desk or `createResource({ url: "coale_guardaops.api.mobile.get_my_roster" })` from the web app uses the session cookie and CSRF token. The coordinates in the example are illustrative.

Document methods (`publish`, `escalate`, `resolve`, `close`, `assign_guard`, `populate_from_kit`, `check_in`, `check_out` on the controllers) are called through Frappe's document method API, for example `frappe.call({ doc: <doc object>, method: "publish" })` or `POST /api/method/run_doc_method` with `docs` and `method`.

## Authentication

| Mechanism | Used by | Notes |
|---|---|---|
| Session cookie plus CSRF token | Desk and the web app | The `/guardaops` page injects `csrf_token` and `frappe_user`. |
| `Authorization: token <api_key>:<api_secret>` | Android app and scripts | `mobile_login` creates the key pair on first login and then reuses it; it never rotates. |
| Guest | `mobile_login` (POST) and `check_app_update` | The only two methods marked `allow_guest`. |

Frappe's normal login protections (rate limit and lock after repeated failures) apply to `mobile_login` because it uses the standard login manager.

## Permissions model

The methods do not check roles. They resolve the caller's Employee (`Employee.user_id` equals the session user) where they need one, and read or write with permission checks bypassed. Consequences for developers:

- Hiding a screen is not security. Any authenticated user can call every method, including `approve_replacement`, `create_deployment`, `create_client_site`, `send_push_notification` and `handle_consent_withdrawal`.
- `mobile.get_link_options(doctype, ...)` accepts any DocType name and returns `name` and a label for up to `limit` records with `frappe.get_all`, so it lists record names of any DocType for any logged-in user.
- Data returned by `get_coverage_dashboard`, the reports and the dashboard methods is not filtered by company unless a `company` argument is given.
- To add protection, call `frappe.has_permission(doctype, ptype, doc, throw=True)` or `frappe.only_for([...roles])` at the top of the method. See [Extending and testing](extending.md).

## Return and error shapes

- Success: HTTP 200 with `{"message": <value>}`. Methods that return a dict use `status: "ok"` plus data; list methods return a list of dicts.
- Validation failures use `frappe.throw` and come back as HTTP 417 with the translated text in `_server_messages`; permission failures are 403; unexpected exceptions are 500 with an `exc` traceback (in developer mode).
- `sync_offline_actions` never fails as a whole: it returns one `{action, status, ...}` per input item with `status` `synced`, `conflict` or `failed`, and an `error` text for the latter two.

## Who calls what

Key: **D** Desk (form scripts, number cards), **W** web app (`frontend/src`), **A** Android app, **S** replayed by the offline sync action of the same name, **none** no caller in the repository (a public method for integrations or unfinished feature).

| Method | D | W | A | S | Notes |
|---|---|---|---|---|---|
| `auth.mobile_login` | | | A | | Login screen |
| `mobile.get_my_roster` | | W | A | | Dashboard/roster |
| `mobile.check_in` | D | W | A | check_in (controller) | Desk button sends coordinates 0, 0 |
| `mobile.check_out` | D | W | A | check_out (controller) | |
| `mobile.report_occurrence` | | W | A | S | |
| `mobile.send_sos` | | W | A | S | |
| `mobile.get_coverage_dashboard` | | W | A | | |
| `mobile.get_my_profile` | | | A | | |
| `mobile.get_team_dashboard` | | | none | | |
| `mobile.create_guard_team` | | | A | | |
| `mobile.get_link_options` | | | A | | Autocomplete for Company, Shift Type, Client Site, Employee and similar |
| `mobile.get_client_sites` | | | none | | |
| `mobile.create_client_site` | | | A | | |
| `mobile.get_site_posts` | | | A | | |
| `mobile.create_deployment` | | | A | | |
| `mobile.get_open_deployments` | | | A | | |
| `mobile.get_standby_guards` | | | A | | |
| `mobile.create_standby_pool` | | | A | | |
| `mobile.assign_standby_guard` | | | A | | |
| `mobile.check_biometric_consent`, `grant_biometric_consent`, `withdraw_biometric_consent` | | | A | | Profile screen |
| `mobile.check_app_update` | | | A | | Guest-callable |
| `reports.get_deployment_report` | | W | A | | |
| `reports.get_hours_summary` | | W | A | | Web Monthly Compliance screen also uses it |
| `reports.get_reconciliation_report` | | W | A | | |
| `reports.get_monthly_compliance` | | | A | | |
| `reports.approve_replacement` | | W | A | S | |
| `dashboard.get_national_overview` | | | A | | KPI and Overview screens |
| `dashboard.get_guards_on_duty`, `get_no_shows_today` | D | | | | Desk number cards **Guards On Duty** and **No-Shows Today** (method-type number cards) |
| `face.enroll_face` | | | none | | Android enrollment result never posted |
| `face.get_face_templates` | | | A | | Template sync worker |
| `face.verify_supervisor_pin` | | | A | | |
| `face.log_verification_attempt` | | | A | | |
| `device.register_device` | | | A | | At app start |
| `device.send_push_notification` | | | none | | Placeholder |
| `sync.sync_offline_actions` | | | A | | Worker |
| `retention.handle_consent_withdrawal` | | | none | | Administrator or integration |
| `billing.generate_invoices` | | | none | | Fails today (see [Troubleshooting](../administration/troubleshooting.md#known-issues)) |

Generic methods used directly by clients: `frappe.client.get_list` (web app: Occurrence, Client Site, Employee, Guard Team, Guard Deployment, Standby Guard, Face Verification Log, Guard Face Enrollment, Mobile Device, Offline Sync Log, Activity Log; Android: role lookup and several lists), `frappe.client.get`, `save`, `call` and `attach_file` (Android, occurrence and team detail screens). These use Frappe's own permission checks.

Document methods called from Desk scripts: `Guard Deployment` (`check_in`, `check_out` through the module API above) and `Occurrence` (set fields, no method call). `RosterSchedule.publish`, `StandbyPool.assign_guard`, `Occurrence.escalate/resolve/close` and `Guard Asset Issue.populate_from_kit` are reached only through the API or controller code in this repository, and `populate_from_kit` has no button either.

## Realtime events

Published with `frappe.publish_realtime`; nothing in the web or Android code subscribes to them in the searched source.

| Event | Published by | Payload |
|---|---|---|
| `sos_alert` | `mobile.send_sos` | `employee`, `site`, `latitude`, `longitude`, `occurrence` |
| `no_show_alert` | `tasks.detect_no_shows` | `employee`, `site`, `post` |
| `coverage_gap` | `tasks.compute_daily_coverage` | `site`, `post`, `required`, `deployed`, `gap` |

## Related

- [Administration: API reference](../administration/api-reference.md), [Extending and testing](extending.md), [Architecture and data flow](architecture.md)
