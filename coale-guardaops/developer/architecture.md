---
title: Architecture and data flow
order: 10
---

Coale GuardaOps is a single Frappe app (`coale_guardaops`) that serves three user interfaces from one set of DocTypes and whitelisted methods. It requires `frappe`, `erpnext` and `hrms` (`required_apps` in `hooks.py`) and targets Frappe 16 (`pyproject.toml` notes `frappe~=16.0.0` as installed and managed by bench, and requires Python 3.12 or newer; the only declared extra dependency is `langdetect`).

## Components

| Component | Location in the app repository | Role |
|---|---|---|
| Desk module **GuardForce Operations** | `coale_guardaops/guardforce_operations/` | 24 DocTypes, 7 script reports, a workspace, number cards and dashboard charts. The back-office UI. |
| Server API | `coale_guardaops/api/` (`mobile.py`, `reports.py`, `dashboard.py`, `face.py`, `device.py`, `sync.py`, `retention.py`, `billing.py`, `auth.py`) | Whitelisted methods for the web and Android apps. See [API reference](api-reference.md). |
| Background tasks | `coale_guardaops/tasks.py`, `utils/translation.py`, `api/retention.py` | Scheduler jobs. See [Scheduled jobs](../administration/scheduled-jobs.md). |
| Document events | `coale_guardaops/events/employee.py`, `utils/translation.py` | Reactions to Employee, Occurrence and Client Site saves. |
| Web app | `frontend/` (source), `coale_guardaops/public/frontend/` (build), `coale_guardaops/www/guardaops.html` (entry) | Vue 3 single-page app served at `/guardaops`. See [Web frontend](web-frontend.md). |
| Android app | `mobile/android/` | Native Kotlin app. See [Mobile app](mobile-app.md). |
| Desk client assets | `coale_guardaops/public/js/coale_guardaops.js`, `public/css/coale_guardaops.css`, and the `.js` beside four DocTypes | Branding, list indicators and form buttons. |

## One model, three front ends

```
Desk (forms, reports)  ──┐
Web app /guardaops     ──┼──►  /api/method/coale_guardaops.api.*   ──►  DocTypes (MariaDB)
Android app            ──┘      frappe.client.get_list / get / save        │
                                                                          ├─► HRMS Attendance (on check-out)
                                                                          ├─► Sales Invoice (billing, defective)
                                                                          └─► Material Request (Employee hook, defective)
```

- All writes made by the APIs use `ignore_permissions=True`; the methods themselves do not check roles. Access control is therefore the responsibility of who can log in and, for Desk, of the DocType permissions. See [API reference](../administration/api-reference.md).
- The web app and the Android app share most methods. Several Android screens use the generic `frappe.client.get_list`, `get`, `save` and `attach_file` methods directly; these do respect DocType permissions.

## Main data flows

### Planning to delivery

1. A [Roster Schedule](../reference/roster-schedule.md) with [Roster Lines](../reference/roster-line.md) (employee, post, shift type, weekday flags) is created for a site and period.
2. `RosterSchedule.publish()` creates one [Guard Deployment](../reference/guard-deployment.md) per line per matching day (status `Scheduled`, `planned_employee` = `employee`). It skips a day that already has a deployment for the same site, post and shift type. Nothing in Desk, web or Android calls `publish()` (see [Troubleshooting](../administration/troubleshooting.md#known-issues)).
3. The guard opens the deployment in the app. `mobile.check_in` verifies that the caller's Employee is the deployment's employee and that the date is today, then runs `GuardDeployment.check_in`: status must be `Scheduled` or `No-Show`; with GPS supplied the geofence is validated (radius from the site, default 200 m); a failure is allowed only with an `override_method`; status becomes `Checked-In`. A [Face Verification Log](../reference/face-verification-log.md) is written.
4. `mobile.check_out` requires status `Checked-In`, sets the time, computes `delivered_hours` and overtime, saves, and creates and submits an HRMS Attendance (status Present) unless one already exists for the employee, date and company.
5. If the guard does not check in within 30 minutes of shift start the 15-minute job marks the deployment `No-Show` and publishes the `no_show_alert` realtime event. A supervisor can assign a standby guard (`StandbyPool.assign_guard`), which changes the deployment's employee and keeps the original in `planned_employee`.
6. Reports read the deployments: [Delivered Hours Summary](../reports/delivered-hours-summary.md), [Daily Reconciliation](../reports/daily-reconciliation.md), [Monthly Compliance](../reports/monthly-compliance.md), [Billing Exceptions](../reports/billing-exceptions.md) and [Site Profitability](../reports/site-profitability.md).

### Incidents

`mobile.report_occurrence` or `mobile.send_sos` inserts an [Occurrence](../reference/occurrence.md). The controller derives severity from fatalities and injuries, `after_insert` e-mails site contacts according to the site's notification level and auto-assigns High and Critical occurrences to an Ops Manager. The hourly job escalates open ones. Saving a description or resolution notes triggers asynchronous EN/FR translation. See [Notifications](../administration/notifications.md) and [Translation](../administration/translation.md).

### Offline

The Android app is designed to queue actions in an encrypted local database and send them to `api.sync.sync_offline_actions`, which replays each action and writes an [Offline Sync Log](../reference/offline-sync-log.md). As the source stands, the queue is read by the sync worker but no screen writes to it (see [Mobile app](mobile-app.md)).

### Biometrics

A guard grants consent ([Biometric Consent](../reference/biometric-consent.md)), enrolls a face template ([Guard Face Enrollment](../reference/guard-face-enrollment.md)), templates are downloaded to phones by hash, matching happens on the phone (cosine similarity at or above 0.75 by default), and the attempt is logged. The server never receives the camera image for matching. Retention is enforced by a daily job ([Data retention](../administration/data-retention.md)).

## Naming and conventions

- Python uses tabs (see `pyproject.toml`: ruff `indent-style = "tab"`, line length 110); the Desk module folder is `guardforce_operations`, the Python package `coale_guardaops`.
- Roles are created in `install.after_install` and exported as fixtures (`Role` with name like `GuardForce%`) together with four Custom Fields (see [Hooks explained](hooks.md)).
- User-facing server strings go through `frappe._()` and translations live in `translations/fr.csv`.

## Related

- [Hooks explained](hooks.md), [API reference](api-reference.md), [Extending and testing](extending.md)
