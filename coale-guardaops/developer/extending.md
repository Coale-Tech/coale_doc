---
title: Extending and testing
order: 60
---

How to change Coale GuardaOps safely: where each kind of change goes, the project's conventions, what tests exist and how to run them, and a checklist of defects to fix first.

## Ground rules

- Develop in the app repository (`apps/coale_guardaops`). Do not edit `frappe`, `erpnext` or `hrms`.
- Python style is enforced by `ruff` settings in `pyproject.toml`: line length 110, tab indentation, double quotes, target Python 3.12. Run `ruff check` and `ruff format` from the app folder.
- User-facing text goes through `frappe._()` (server) and `__()` (Desk JavaScript and Vue). Add the French string to `coale_guardaops/translations/fr.csv` as `source,French,` per line.
- DocType changes: edit the DocType in Desk in developer mode (writes the JSON in `guardforce_operations/doctype/<name>/`), or edit the JSON and migrate the site. Commit the JSON.
- A site must be migrated after changing DocTypes or adding patches, otherwise code and database disagree (the sandbox's `Unknown column` problems are of this kind).

## Where to put a change

| You want to | Do this |
|---|---|
| Add a field to an app DocType | Edit the DocType, migrate. Add the field to the right section and update the [reference page](../reference/README.md). |
| Add a field to a stock DocType (Employee, Attendance, ...) | Create a Custom Field and add its name to the `Custom Field` fixture filter in `hooks.py`, then `bench export-fixtures`. |
| React when a stock or app document is saved | Add to `doc_events` in `hooks.py` and put the handler in `coale_guardaops/events/` (signature `(doc, method)`). |
| Run something periodically | Add the dotted path to `scheduler_events` and implement it in `tasks.py` or the relevant module; make it idempotent and commit if it writes (see [Scheduled jobs](../administration/scheduled-jobs.md)). |
| Add an endpoint for a client | Add a `@frappe.whitelist()` function in `coale_guardaops/api/`; add the permission check the existing methods lack (below); document it in [Administration: API reference](../administration/api-reference.md) and the caller matrix. |
| Add a Desk report | Create a Script Report under `guardforce_operations/report/<slug>/` with `<slug>.py`, `<slug>.json` (roles, `is_standard: Yes`) and `<slug>.js` for filters; add a page under `reports/` here. |
| Add a web screen | See [Web frontend](web-frontend.md#adding-a-screen). |
| Add an Android screen | Add a fragment under `fragments/`, register its route in `NativeMainActivity.getFragmentForRoute`, and add an entry to `RoleNavConfig` if it needs a bottom-bar slot. |
| Translate another free-text field | Add `"<DocType>": ["field"]` to `TRANSLATABLE_FIELDS` in `utils/translation.py`, add `<field>_en` and `<field>_fr` fields to the DocType and the `doc_events` entry for the DocType if missing (see [Translation](../administration/translation.md)). |
| Add a role | Add its name to `install.create_roles` and to the allowed list in `utils/check_app_permission`; update the DocType permission rows. |

## Adding permission checks to an API method

None of the existing whitelisted methods check roles. A minimal pattern:

```python
@frappe.whitelist()
def approve_replacement(deployment_name):
    frappe.only_for(["GuardForce Site Supervisor", "GuardForce Ops Manager", "GuardForce Admin"])
    ...
```

or, to follow DocType permissions:

```python
frappe.has_permission("Guard Deployment", "write", deployment_name, throw=True)
```

Replace `ignore_permissions=True` on saves with a document-level check when the caller is acting for someone else. Decide the allowed roles from the permission tables on the [reference pages](../reference/README.md) and the audience per role in [Mobile app administration](../administration/mobile-app-administration.md#navigation-by-role).

## Frequently needed code locations

| Behaviour | Code |
|---|---|
| Hours, replacement flag, geofence, Attendance write-back | `guardforce_operations/doctype/guard_deployment/guard_deployment.py` |
| Deployment generation from a roster | `roster_schedule/roster_schedule.py` (`generate_deployments`) |
| Severity from fatalities and injuries, assignment, escalation | `occurrence/occurrence.py` |
| Standby assignment | `standby_pool/standby_pool.py` |
| Contract status from end date | `client_site/client_site.py` (`compute_contract_status`) |
| Face consent and enrollment rules | `biometric_consent/biometric_consent.py`, `guard_face_enrollment/guard_face_enrollment.py` |
| Reports | `guardforce_operations/report/*/` |
| JSON API used by apps | `coale_guardaops/api/*.py` |
| Retention and translation | `api/retention.py`, `utils/translation.py`, `utils/deepl.py`, `utils/localization.py` |

## Tests that exist

| File | Type | Covers |
|---|---|---|
| `coale_guardaops/api/test_mobile.py` | Frappe `IntegrationTestCase` | `get_link_options` for Company and Shift Type, `check_app_update` without settings, `create_client_site` duplicate-name rejection |
| `coale_guardaops/api/test_face.py` | `IntegrationTestCase` | `verify_supervisor_pin` without a PIN, `log_verification_attempt` (failed and successful) |
| `guardforce_operations/doctype/biometric_consent/test_biometric_consent.py` | `IntegrationTestCase` | Creating a consent, withdrawal sets the timestamp, no duplicate active consent |
| `guardforce_operations/doctype/guard_face_enrollment/test_guard_face_enrollment.py` | `IntegrationTestCase` | Enrollment with a valid consent works; without a consent or with a withdrawn consent it fails |
| `coale_guardaops/tests/test_translation.py` | `unittest` with mocks | `call_deepl` (success, no key, request exception, malformed response, upper-case language codes) and `detect_language` (short text, French, English, other languages, exception) |
| `mobile/android/app/src/test/.../CosineSimilarityTest.kt` | JUnit | Cosine similarity, `isMatch` thresholds, best-of-three matching, mismatched vector lengths |

Not covered by any test: roster publishing, check-in and check-out and geofence, reports, standby assignment, retention, scheduler jobs, billing, the web app.

### Running them

```bash
# from the bench folder, on a test site (never a production site)
bench --site <test-site> set-config allow_tests true
bench --site <test-site> run-tests --app coale_guardaops
bench --site <test-site> run-tests --module coale_guardaops.tests.test_translation

# Android unit tests
cd apps/coale_guardaops/mobile/android && ./gradlew testDebugUnitTest
```

These commands were not run while writing this documentation. The integration tests create records (for example a `_Test Customer`) and the one test of duplicate site creation needs a Company on the test site; a test that finds no Company skips itself.

## Writing a test

Follow the existing pattern: subclass `frappe.tests.IntegrationTestCase`, create documents with `.insert(ignore_permissions=True)`, and roll back in `tearDown` (`frappe.db.rollback()`). For logic that does not need the database (for example language detection) patch `frappe` with `unittest.mock`, as `test_translation.py` does. To test a scheduler function call it directly:

```python
from coale_guardaops.tasks import detect_no_shows
detect_no_shows()
```

Good first tests, because they guard the highest-risk logic: `RosterSchedule.generate_deployments` (duplicates, effective dates), `GuardDeployment.check_in` (geofence with and without override), the hours and overtime calculation including an overnight shift, `Occurrence.auto_set_severity`, and the 30-minute no-show boundary.

## Fix these before extending

The known defects in [Troubleshooting](../administration/troubleshooting.md#known-issues) that most affect new work: invoice generation (`reference_name`), the Employee kit hook (`default_warehouse`), the unconnected Desk Publish button, role-free API methods, and the unconnected Android enrollment and offline queue. Add a test with each fix.

## Related

- [Architecture and data flow](architecture.md), [Hooks explained](hooks.md), [API reference](api-reference.md)
