---
title: Testing
order: 90
---

The app ships **21 test files with 142 test methods** (counted from the source). They were read for this page; they were **not run** for this documentation, because running tests writes to the site database (the tests roll back, but they still create Customers and Journey Plans) and the sandbox is shared. Run them on a disposable development site.

## What exists

| Kind | Files | Base class | Touches the database |
|---|---|---|---|
| Pure logic | `utils/test_geo_utils.py` (12), `api/test_risk_intelligence.py` (6), `utils/test_sms_utils.py` (10), `tests/test_tasks.py` (3) | `unittest.TestCase`, `unittest.mock` | No (frappe is patched where needed) |
| API and controllers | `api/test_tracking.py` (28), `api/test_webhook.py` (6), `api/test_notifications.py` (8), `utils/test_push_utils.py` (6), and the DocType tests below | `frappe.tests.UnitTestCase` | Yes, rolled back in `tearDown` |
| DocType integration | `test_journey_plan.py` (2), `test_risk_assessment.py` (1), `test_travel_policy.py` (3), `test_traveler_profile.py` (3), `test_destination_risk_profile.py` (4), `test_approved_vendor.py` (1), `utils/test_risk_scoring.py` (6) | `frappe.tests.IntegrationTestCase` | Yes, rolled back |
| DocType unit | `test_alert_configuration.py` (9), `test_geofence_zone.py` (12), `test_incident_report.py` (13), `test_push_notification_settings.py` (4), `test_device_token.py` (2) | `UnitTestCase` | Yes, rolled back |
| End to end | `tests/test_e2e_journey_lifecycle.py` (3): full lifecycle, post-journey review idempotence, post-journey with no incidents | `IntegrationTestCase` | Yes |

Test helpers (`make_customer`, `make_journey_plan` in `api/test_tracking.py`; `_make_customer` in several DocType tests) create an ERPNext **Customer** because Journey Plan links to it, so the tests need ERPNext installed. Journey Plan, Risk Assessment and e2e tests skip `make_test_records` by calling `super(IntegrationTestCase, cls).setUpClass()` to avoid ERPNext's Cost Center dependency, then call `frappe.init(...)` with a hard-coded fallback site name that is misspelled; when you run them through `bench run-tests` the site comes from `frappe.local.site` and the fallback is not used.

## Running them

From the bench root, on a development site with the app installed:

```bash
bench --site <site> set-config allow_tests true      # if your Frappe version asks for it
bench --site <site> run-tests --app journey_management
bench --site <site> run-tests --module journey_management.api.test_tracking
bench --site <site> run-tests --doctype "Geofence Zone"
```

The pure-logic files also run without a site: `python -m unittest journey_management.utils.test_geo_utils` from the bench environment.

## What the tests do not cover

Verified against the code and the sandbox:

- **Roles other than Administrator.** `api/test_tracking.py` sets `frappe.set_user("Administrator")` in `setUp`, and `_user_has_journey_access` returns before reaching the broken `frappe.has_role` call for Administrator. The `AttributeError` for every other user (see the [API reference](./api-reference.md#access-rule-used-by-the-api)) is therefore never exercised. A regression test is one call: set a test user without the privileged roles, add them to a journey's security team, call `get_journey_tracking`.
- **Field names used by the portal.** Nothing checks that `frontend/src` requests fields that exist (see [Traveller portal known issues](./portal.md#known-issues)). A cheap guard is a test that loads the portal's field lists and compares them to `frappe.get_meta(...)`.
- **The scheduled jobs against the real schema.** `tests/test_tasks.py` patches `frappe` entirely, so `check_expiring_journeys` (which filters on `end_date`, a column Journey Plan does not have) is not tested at all. `TestCheckOverdueCheckins` in `api/test_tracking.py` does call `check_overdue_checkins` unpatched; its `_get_grace_period_minutes` selects `grace_period_minutes` and `escalation_delay_minutes` from Alert Configuration, columns the DocType does not have (it has `escalation_minutes`), which is the error that the sandbox's Scheduled Job Log shows (`Unknown column 'grace_period_minutes'`). Expect `test_overdue_journey_detected` and its neighbours to fail on a site with this schema; they were not run here.
- **The three status fields.** A test that completes a journey through the three-field model would show the inconsistency documented in [Status fields](./status-fields.md).
- **Workflows.** The Journey Approval and Incident Management workflows are fixtures; no test checks their transitions.

## Writing a test

Follow `api/test_tracking.py`: create fixtures in the test (customer, journey), call the function, assert on return value and database state, roll back in `tearDown`. For code that sends SMS, email or push, patch the sender (`unittest.mock.patch("journey_management.api.notifications.send_sos_sms")`), as the existing tests do, so no message leaves the machine. For anything dependent on the clock, pass explicit dates rather than `now()`.

Each new DocType controller gets a `test_<name>.py` that covers its `validate` rules (see `geofence_zone/test_geofence_zone.py` for 12 examples of boundary checks).
