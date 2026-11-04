---
title: Extending the App
order: 80
---

Recipes for the extensions that fit the app's structure. Each recipe names the files to touch and the existing code to copy. Rules that apply to all of them:

- Work in the app repository, never in Frappe or ERPNext.
- The app adds no custom fields to stock DocTypes and should keep it that way; use your own app for site-specific customisation (Custom Fields, client scripts, `doc_events` entries).
- After changing a DocType JSON run `bench --site <site> migrate`; after changing Python run `bench restart` (workers and the scheduler load code once); after changing `frontend/` run `yarn build` (see [Traveller portal](./portal.md#build-and-development)).
- Add a test next to the code (see [Testing](./testing.md)).

## Add a risk intelligence provider

Providers implement the three methods of `RiskIntelligenceAdapter` in `api/risk_intelligence.py`:

| Method | Returns |
|---|---|
| `get_country_risk(country_code)` | dict with exactly the six keys `political_stability_score`, `security_threat_score`, `crime_level_score`, `health_risk_score`, `natural_disaster_risk_score`, `infrastructure_quality_score`, each 1-10 |
| `get_city_risk(country_code, city)` | same keys |
| `get_active_alerts(country_code)` | list of `{alert_type, severity, title, description, issued_date}` |

1. Subclass `RiskIntelligenceAdapter` (the placeholder `InternationalSOSAdapter` shows the shape; it reads `isos_api_key` and `isos_base_url` from site config and throws `International SOS integration not yet configured`).
2. Register it in the `providers` dict inside `get_risk_provider()`. The key is the text that the Travel Policy field `risk_intelligence_provider` must contain; unknown names fall back to `MockRiskProvider`.
3. Add the name to the options of `risk_intelligence_provider` in `travel_policy.json` (currently `Mock` and `International SOS`, one per line).
4. Keep secrets in site config (`frappe.conf.get(...)`), never in a DocType or the repository.

What uses it: the daily `tasks.sync_risk_intelligence` (calls `get_city_risk` when the profile has a city, otherwise `get_country_risk`, with the profile's `country` field as the argument) and the two `fetch_*` endpoints in the [API reference](./api-reference.md). The country argument is the value of the Link to Country (a country name such as `Kenya`), not an ISO code, so a provider must map names to its own identifiers; the Mock provider's profile table is keyed by ISO codes (`US`, `GB`, `IQ`, ...) and falls back to a middling base risk for every other value.

## Add an alert type or notification channel

Notifications follow one pattern: build the message, send to role members, log failures instead of raising.

1. **Message template.** Add a key to `_SMS_TEMPLATES` in `utils/sms_utils.py`; `get_alert_message(key, context)` formats it with `str.format`, so every placeholder must be present in the context or a `KeyError` is raised.
2. **Recipients.** `sms_utils.get_role_phone_numbers(roles)` and `notifications.send_sms_to_roles(roles, message)` resolve roles to numbers. Note the role-name mismatch (`Security Officer` in the code versus `Journey Security Officer` in permissions) described in [Architecture](./architecture.md#roles-in-code-versus-roles-in-permissions); pass both if you want both groups.
3. **Call site.** Wrap the call in `try/except` and log with `frappe.log_error(title=..., message=frappe.get_traceback())`, as `checkin` and `sos_alert` do, so a failed SMS never blocks the primary action.
4. **Configuration.** The [Alert Configuration](../reference/alert-configuration.md) field `alert_type` is a fixed Select (`Geofence Breach`, `Missed Check-in`, `SOS Activated`, `Incident Reported`, `Schedule Deviation`). Only `Missed Check-in` is read by code (`tracking._get_grace_period_minutes`, which selects `grace_period_minutes` and `escalation_delay_minutes` on that record, columns the DocType does not currently have (it has `escalation_minutes`): see [Check-ins and geofence tracking](./check-ins-and-geofences.md#overdue-check-ins)). A new type needs a new Select option, a migrate, and the code that reads the row.
5. **Push.** `utils.push_utils.send_alert_push(alert_type, journey_plan=None, **kwargs)` knows five keys (`checkin_reminder`, `sos_alert`, `geofence_breach`, `incident`, `status_change`), each gated by a `notify_on_*` check box on [Push Notification Settings](../reference/push-notification-settings.md); it sends to `TRM Manager` and `Journey Security Officer` users with an active Device Token. A new key needs an entry in `notification_map` and a new check box.

## Add a field or rule to risk scoring

Read [Risk scoring](./risk-scoring.md) first. A new input needs: a parameter in `calculate_overall_risk_score` (`utils/risk_scoring.py`), a field on Risk Assessment to store it, a change in `JourneyPlan._create_risk_assessment`, and an updated worked example. Thresholds come from the Travel Policy singleton; the hard-coded fallbacks (20/40/60/80) live in the `JourneyPlan` and `RiskAssessment` controllers and the defaults in `install.py`, so changing the default breakpoints means changing all three.

## Add a scheduled job

1. Write a plain function in `tasks.py` (or `api/tracking.py` for tracking jobs). Keep it idempotent: the scheduler can run a job twice after a restart.
2. Add its dotted path under `daily`, `hourly` or a `cron` expression in `scheduler_events` in `hooks.py` (see [Hooks](./hooks.md#scheduler-events)).
3. Run `bench --site <site> migrate` so a **Scheduled Job Type** row is created. Check **Scheduled Job Log** after the first run; exceptions are logged there, not shown anywhere in the app.
4. The existing jobs call `frappe.db.commit()` themselves after writing; do the same for consistency.

## Add a report

Copy `report/overdue_check_ins/` (the smallest): a folder with `__init__.py`, `<name>.json` (a Script Report with `ref_doctype`, roles `TRM Manager` and `Journey Security Officer`), `<name>.py` with `execute(filters=None)` returning `(columns, data)` and `<name>.js` for filters. Use parameterised SQL (`%(name)s` placeholders or `frappe.get_all`), never f-strings with user input. Run `migrate` to sync the report record, then document it under `reports/` using the existing pages as a model.

Be aware of which status field you filter on; the report set is split (see [Status fields](./status-fields.md)).

## Add a Desk page

Copy `page/compliance_dashboard/`: a folder with `<page>.json` (the Page record, with `roles`), `<page>.js` (`frappe.pages["<page>"].on_page_load = ...`), and optionally `.css`. Call whitelisted methods with `frappe.call`. Build the DOM with `textContent`, not string-concatenated HTML, for any value that comes from user input (the Command Center does).

## Add a DocType

1. Create it in Desk (Developer Mode on, module **Journey Management**) so the JSON and controller are written under `journey_management/journey_management/doctype/<slug>/`. Keep the app's naming pattern for transactional records (`JG-JP-`, `JG-RA-`, `JG-IR-`, `JG-RTP-`, `JG-BA-` with `.YYYY.-.#####` in the DocType JSON `autoname`).
2. Add role permissions in the JSON: use the app's roles (`TRM Manager`, `Journey Manager`, `Journey Security Officer`, `Journey HR Manager`, `Journey Executive`). Do not add permission rows by hand in the database; they would be lost on the next migrate.
3. Put validation in the controller (`validate`), as the existing DocTypes do, and write `test_<name>.py` beside it.
4. Link it from the Journey Management workspace JSON (`workspace_sidebar/`) if it should appear in the sidebar, and document it under `reference/`.

## Add a portal page

1. Create `frontend/src/pages/<Name>.vue` using `<script setup>` and `createResource`/`createListResource` from `frappe-ui` (copy `Briefings.vue`).
2. Add a lazy route in `frontend/src/router/index.js` and a link in `App.vue`.
3. If the page needs data that DocType permissions do not allow the traveller to read, add a whitelisted method that performs the access check with `_user_has_journey_access` and returns only the fields needed.
4. `yarn build`, commit `journey_management/public/frontend/` and `journey_management/www/journeyguard.html` (the build copies it).
5. Check against the real DocType fields before shipping: the existing pages request several fields that do not exist (see the [known issues](./portal.md#known-issues)).

## Hook into journey events from another app

Use your own app's `doc_events` for `Journey Plan` (`on_update`, `on_submit`, `on_cancel`) rather than editing `hooks.py` here. Test for `doc.journey_status` as well as `doc.status` because they change independently (see [Status fields](./status-fields.md)).
