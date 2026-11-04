---
title: First-run checklist
order: 40
---

An ordered path from a fresh install to the first checked-in guard. Each step names the page with the detail. Tick them off in order; later steps depend on earlier ones.

## A. Platform

- [ ] **Scheduler running.** `bench --site <site> scheduler status` reports enabled. Without it no-shows, coverage gaps and escalations never run. See [Scheduled jobs](../administration/scheduled-jobs.md).
- [ ] **Outgoing e-mail account configured** if you want client occurrence notices ([Notifications](../administration/notifications.md)).
- [ ] **Migrated and cache cleared** after install ([Installation](installation.md)).
- [ ] **Optional:** `deepl_api_key` set and a `long` queue worker running for automatic translation ([Settings and configuration](settings-and-configuration.md)).

## B. People

- [ ] **Users created** with the right GuardForce role ([Roles and permissions](roles-and-permissions.md)).
- [ ] **Employees linked** to those users through **User ID**, with **GW Number** and **Guard Rank** filled.
- [ ] **Shift Types** exist with Start Time and End Time (stock HRMS: for example a day shift and a night shift). The no-show job and contracted hours need them.

## C. Customers and sites

- [ ] **Customer** exists (ERPNext). See [Client sites and guard posts](../workflows/client-sites-and-guard-posts.md).
- [ ] **Client Site** created with Company, Customer, Status `Active`, latitude, longitude and geofence radius.
- [ ] **Guard Posts** added to the site, each with required headcount, shift and rates.
- [ ] **Site Contacts** added; tick **Receives Notifications** and set **Client Notification Level** if the client should be e-mailed.
- [ ] **Supervisor PIN** set if supervisors will override failed face checks.

## D. Teams and rosters

- [ ] **Guard Team** created per site and shift ([Guard teams and supervision](../workflows/teams-and-supervision.md)).
- [ ] **Roster Schedule** created in Draft with a Roster Line per guard and post, then **published** so Guard Deployments exist ([Weekly rostering and publishing](../workflows/weekly-rostering-and-publishing.md)). Note the Desk **Publish** button only sets the status; check that deployments were created.
- [ ] **Standby Pool** created for the day and shift ([Standby pool and relief](../workflows/standby-and-replacement.md)).

## E. Kit and biometrics (if used)

- [ ] **Guard Kit** template created ([Guard kit and asset issue](../workflows/uniform-and-asset-issue.md)).
- [ ] **Biometric Consent** recorded before any **Guard Face Enrollment** ([Biometric consent and face verification](../workflows/biometric-consent-and-face-verification.md)).

## F. Devices

- [ ] **Android app** installed; a guard logs in once while online so a **Mobile Device** record is created ([Web app and mobile app](web-app-and-mobile-app.md)).

## G. Smoke test

1. Open the guard's roster in the web app (`/guardaops/roster`) and confirm today's deployment appears.
2. Check in from a phone inside the geofence. The Guard Deployment becomes **Checked-In** and a Face Verification Log is written.
3. Check out. Delivered hours are filled and an HRMS Attendance record is created ([Check-in and check-out](../workflows/check-in-and-check-out.md)).
4. Report a test incident from the web app and see it on Desk under **Occurrence** ([Incidents](../workflows/incidents-and-sla-notifications.md)).
5. Open the [Daily Reconciliation](../reports/daily-reconciliation.md) report for the day.

If a step fails, go to [Troubleshooting](../administration/troubleshooting.md).
