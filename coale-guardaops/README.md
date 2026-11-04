---
title: Coale GuardaOps
order: 10
---

Coale GuardaOps is the operations platform for manned-guarding firms, built as a Frappe app (module `coale_guardaops`, Desk module **GuardForce Operations**) on top of ERPNext and HRMS. It covers the whole life of a guarding contract: client sites and guard posts, guard teams, weekly rosters that turn into daily deployments, GPS-checked check-in and check-out from a phone, no-show and coverage detection, standby relief, incident (occurrence) reporting with escalation, an SOS panic button, uniform and kit issue, biometric consent with face verification, and reports for reconciliation, hours and contract expiry. Content is bilingual (English and French).

## Who this is for

| Reader | Start with |
|---|---|
| Administrator installing or configuring the app | [Getting started](getting-started/README.md), then [Administration](administration/README.md) |
| Operations manager running rosters, sites and incidents | [Workflows](workflows/README.md) |
| Site supervisor or guard using the web app or phone | [Accessing the web app and the mobile app](getting-started/web-app-and-mobile-app.md), [Check-in and check-out](workflows/check-in-and-check-out.md) |
| Analyst or finance user | [Reports](reports/README.md) |
| Developer extending the app | [Developer](developer/README.md), [Reference](reference/README.md) |

## Architecture at a glance

The app has three surfaces that share one ERPNext database.

| Surface | What it is | Used for |
|---|---|---|
| **Desk** (`/app/guardforce-operations`) | The standard Frappe back office: 24 DocTypes, 7 script reports, a workspace with number cards and charts | Master data, rostering, incident handling, kits, biometrics, reports |
| **Web app** (`/guardaops`) | A Vue single-page app served by the site, installable as a PWA | Field staff: dashboard, roster, check-in, incidents, coverage, SOS. 30 screens exist in the source; the build on the reference site contains 8 (see [Web app and mobile app](getting-started/web-app-and-mobile-app.md)) |
| **Android app** | A native Kotlin shell with native camera, GPS and face screens, plus the web app in a WebView | Guards and supervisors in the field |

Nothing runs outside the standard Frappe scheduler and workers. The app adds six scheduled jobs (see [Scheduled jobs](administration/scheduled-jobs.md)).

![The GuardForce Operations workspace in Desk](images/desk-workspace-01-guardforce-operations.png)

## The operating cycle

1. A **Client Site** is set up with its **Guard Posts** (required headcount, shift, rate), contacts, GPS position and geofence radius. See [Client sites and guard posts](workflows/client-sites-and-guard-posts.md).
2. **Guard Teams** group guards per site and shift. See [Guard teams and supervision](workflows/teams-and-supervision.md).
3. A **Roster Schedule** assigns a guard to a post for each weekday of a period. Publishing it generates one **Guard Deployment** per guard, post, shift and day. See [Weekly rostering and publishing](workflows/weekly-rostering-and-publishing.md).
4. On the day, the guard **checks in** (GPS geofence, optional face check) and **checks out**. Hours are calculated and an HRMS Attendance record is written. See [Check-in and check-out](workflows/check-in-and-check-out.md).
5. A scheduled job marks late guards **No-Show**; a supervisor assigns a **standby guard**. See [No-show and coverage detection](workflows/no-show-and-coverage-detection.md) and [Standby pool and relief](workflows/standby-and-replacement.md).
6. Incidents are reported as **Occurrences**, escalated by severity and time, and optionally e-mailed to the client. An **SOS** creates a Critical occurrence at once. See [Incidents](workflows/incidents-and-sla-notifications.md) and [SOS](workflows/sos-panic-alert.md).
7. Kit and uniforms are issued and returned ([Guard kit and asset issue](workflows/uniform-and-asset-issue.md)); face enrollment needs prior consent ([Biometric consent and face verification](workflows/biometric-consent-and-face-verification.md)); phones sync queued actions ([Mobile offline sync](workflows/offline-sync.md)).
8. Reports and invoicing close the loop. See [Reports](reports/README.md) and [Roster-to-invoice billing](workflows/roster-to-invoice-billing.md), which has a known defect.

## What it adds to ERPNext

- Three custom fields on stock DocTypes: **GW Number**, **Guard Rank** (Employee, section "GuardForce Details") and **Face Verified** (Attendance). See [Custom fields on stock DocTypes](reference/custom-fields-on-stock-doctypes.md).
- Six roles, created at install: GuardForce Guard, Site Supervisor, Ops Manager, Country Manager, Regional Director and Admin. See [Roles and permissions](getting-started/roles-and-permissions.md).
- One hook on **Employee** (kit provisioning) and one on **Occurrence** and **Client Site** (translation).

Requires Frappe v16, ERPNext and HRMS (`required_apps = ["frappe", "erpnext", "hrms"]` in `hooks.py`).

## Sections

| Section | Contents |
|---|---|
| [Getting started](getting-started/README.md) | Installation, settings, roles, first-run checklist, web and mobile access |
| [Workflows](workflows/README.md) | One step-by-step page per business process |
| [Reference](reference/README.md) | Every DocType: fields, permissions, rules |
| [Reports](reports/README.md) | The seven script reports |
| [Administration](administration/README.md) | Scheduled jobs, notifications, API, logs, retention, translation, phones, troubleshooting |
| [Developer](developer/README.md) | Architecture, hooks, web frontend, mobile app, extending |

> **Known issues.** Several behaviours described in the workflow pages are defective in the current source (billing, Desk Publish, Employee kit hook, SOS SMS fallback and others). Each page links to the numbered entry in [Troubleshooting](administration/troubleshooting.md#known-issues).
