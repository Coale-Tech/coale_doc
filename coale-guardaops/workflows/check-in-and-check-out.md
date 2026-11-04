---
title: Check-in and check-out
order: 40
---

A guard proves presence by checking in against the day's **Guard Deployment** and ends the shift by checking out. Check-in compares the phone's GPS position with the site's geofence; check-out calculates delivered hours, flags overtime and writes an HRMS Attendance record.

## Goal

Record attendance for one shift accurately, from the web app or the Android app (or from Desk as a fallback).

## Prerequisites

- A published roster so a deployment exists for today ([Weekly rostering](weekly-rostering-and-publishing.md)).
- The login user is linked to the Employee through **User ID**. The deployment's **Employee** must be that person.
- Site latitude, longitude and radius filled ([Client sites](client-sites-and-guard-posts.md)).
- On the phone: location permission; for face check also an [enrolled face](biometric-consent-and-face-verification.md).

## Steps (guard, web app)

1. Open `/guardaops/roster`. Today's deployment shows the post, site, date, shift and a **Scheduled** badge.
2. Tap **Check In**. The page `/guardaops/checkin/<deployment>` asks the browser for GPS (high accuracy, 15 s timeout).
3. Tap **Check In Now**. On success the screen says "Checked In Successfully" and returns to the roster, where the badge reads **Checked-In**.
4. At the end of the shift tap **Check Out** on the roster. The browser location is sent with it.

![Roster with a scheduled deployment](../images/web-app-and-mobile-app-02-roster.png)

![Check-in screen](../images/web-app-and-mobile-app-03-check-in.png)

## Steps (guard, Android app)

The native `CheckInActivity` shows the site, post, shift and date, lets the guard run face verification, and offers an override method list: `None`, `Supervisor Override`, `Manual GPS`. It sends latitude, longitude, face result and override to `coale_guardaops.api.mobile.check_in`. `CheckOutActivity` calls `check_out`. See [Biometric consent and face verification](biometric-consent-and-face-verification.md) for the face part.

## Steps (supervisor, Desk)

1. Open the deployment from **GuardForce Operations > Scheduling > Guard Deployment** (`/app/guard-deployment`).
2. With status `Scheduled` a **Check In** button appears; with `Checked-In` a **Check Out** button.

![A scheduled Guard Deployment with the Check In button](../images/check-in-and-check-out-01-scheduled-deployment.png)

The Desk buttons send latitude 0 and longitude 0. On any site that has coordinates this fails the geofence test:

![Geofence error on Desk check-in](../images/check-in-and-check-out-02-desk-geofence-error.png)

Use the apps for GPS check-in; Desk check-in only works for sites with no coordinates. See [Troubleshooting](../administration/troubleshooting.md).

## What the system does

**Check-in** (`api.mobile.check_in`, then `GuardDeployment.check_in`):

1. Refuses if the deployment's employee is not the caller: `This deployment is not assigned to you`.
2. Refuses if the date is not today: `Can only check in for today's deployment`.
3. Refuses unless the status is `Scheduled` or `No-Show` (so a late guard flagged No-Show can still check in): `Cannot check in from status '<status>'. Deployment must be Scheduled or No-Show.`
4. If GPS was sent: stores it in **Check In GPS Latitude/Longitude** and measures the haversine distance to the site. Inside the radius sets **GPS Verified**. Outside, it throws `You are <n>m from the site. Must be within <r>m to check in.` unless an **Override Method** was sent; with an override the check-in proceeds with **GPS Verified** off. A site without coordinates skips the test.
5. If no GPS was sent, **GPS Verified** is off and the check-in proceeds.
6. Stores **Face Verified**, **Face Confidence** and **Override Method**, **Check In Time** = now, status `Checked-In`.
7. Writes a [Face Verification Log](../reference/face-verification-log.md) for the check-in (verified 1 or 0, confidence, timestamp). Because the face result defaults to false, a web-app check-in logs an unverified entry.

**Check-out** (`api.mobile.check_out`, then `GuardDeployment.check_out`):

1. Same employee and same-day checks, with `Can only check out for today's deployment`.
2. Requires status `Checked-In`: `Cannot check out from status '<status>'. Guard must be Checked-In first.`
3. Stores the GPS position (not checked against the geofence), **Check Out Time** = now, status `Checked-Out`.
4. **Delivered Hours** = check-out minus check-in in hours, 2 decimals. **Is Overtime** and **Overtime Hours** are set when delivered exceeds **Contracted Hours**.
5. Creates and submits an HRMS **Attendance** (status Present, shift = the deployment's shift type, company), unless an Attendance already exists for that employee, date and company. **Face Verified** is copied to the Attendance custom field. **Attendance Synced** is set. See [Custom fields on stock DocTypes](../reference/custom-fields-on-stock-doctypes.md).

![Guard Deployment form with check-in details](../images/guard-deployment-01-form-part1.png)

![Guard Deployment form with verification and hours](../images/guard-deployment-01-form-part2.png)

## Verify

1. Deployment status is `Checked-In` then `Checked-Out`; **Check In Time**, **Check Out Time**, **Delivered Hours** are filled.
2. **Attendance** list shows a submitted Present record for that day.
3. [Daily Reconciliation](../reports/daily-reconciliation.md) and [Delivered Hours Summary](../reports/delivered-hours-summary.md) include the shift.
4. A Face Verification Log exists for the check-in.

## Common errors

| Message | Meaning | Fix |
|---|---|---|
| `You are <n>m from the site. Must be within <r>m to check in.` | Outside the radius | Move closer, widen the radius, correct the site coordinates, or use an override method on the phone |
| `This deployment is not assigned to you` | Different employee on the deployment | Use the right login, or reassign through a [standby replacement](standby-and-replacement.md) |
| `Can only check in for today's deployment` | Wrong date | Open today's deployment |
| `Cannot check in from status 'Checked-In'. ...` | Already checked in | Nothing to do |
| `Cannot check out from status ... Guard must be Checked-In first.` | Never checked in | Check in first |
| `No Employee record linked to your user account` | Missing Employee **User ID** | Link the Employee |
| `GPS error: ... Please enable location services.` (web app) | Browser denied location | Allow location for the site |
| Attendance not created | Attendance already existed for the day and company | Expected; **Attendance Synced** is still set |
