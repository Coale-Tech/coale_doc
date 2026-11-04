---
title: SOS panic alert
order: 80
---

The SOS button lets a guard raise an emergency in one touch. The server creates a **Critical** [Occurrence](../reference/occurrence.md) with the guard's position, publishes a realtime alert and tries to text a site contact.

## Goal

Raise and understand an emergency alert, and know what it does and does not do.

## Prerequisites

- The guard has a user linked to an Employee (**User ID**).
- Location permission on the device (optional: SOS still works without it).
- At least one Active Client Site exists (needed to attach the occurrence).

## Steps (guard)

1. Tap the red **SOS** button that floats on every web app screen, or the **SOS** item in the phone's bottom navigation (Guard layout), which opens `/guardaops/sos`.
2. Optionally type what is happening.
3. Tap the large red **SOS** button. The browser reads the position (10 s timeout; if it is refused the alert is sent without coordinates).
4. The screen shows `Alert Sent` with the occurrence reference and "Help is on the way".

![SOS screen](../images/web-app-and-mobile-app-07-sos.png)

## What the system does

`coale_guardaops.api.mobile.send_sos(latitude, longitude, message)`:

1. Resolves the caller's Employee.
2. Looks for the guard's deployment today with status `Scheduled` or `Checked-In` to get the site and post. No deployment: the site is shown as `Unknown` in the alert.
3. Creates an Occurrence: category `Security`, severity `Critical`, description `SOS ALERT from <employee name>. <message or "Emergency assistance requested.">`, reporter, time, GPS if sent. The client site is the deployment's site; otherwise the first Active site of the guard's company; otherwise any Active site; with none it throws `No active Client Site found. Please contact your administrator.` The four impact answers default to `No`.
4. Inserting the occurrence triggers the normal [Occurrence rules](incidents-and-sla-notifications.md): client e-mail if the site level is `All`, `High and Critical` or `Critical Only`, and auto-assignment to the first Ops Manager.
5. Publishes the realtime event `sos_alert` (employee name, site, coordinates, occurrence name).
6. Tries an SMS to the **first** Site Contact of the site that has a phone number, through Frappe's SMS settings: `SOS ALERT: <name> at <site>. GPS: <lat>,<lng>. <message>`. Failure is logged as `SOS SMS fallback failed`; nothing else is affected.
7. Returns the occurrence name.

From a phone that is offline the action is queued as `sos` and handled first by the sync worker ([Mobile offline sync](offline-sync.md)); the phone's own SMS fallback module is never called ([Known issue 6](../administration/troubleshooting.md#known-issues)).

## Verify

1. Desk **Occurrence** list: a Critical `Security` record with the SOS text and status `Assigned` (when an Ops Manager exists). The sandbox example is one of OCC-2026-00003 to OCC-2026-00006.
2. The Critical Incidents shortcut and number card **Open Occurrences** include it.
3. The site contact received an SMS if SMS Settings are configured and the first contact has a phone.

## Common errors

| Symptom | Cause | Fix |
|---|---|---|
| `Failed to send SOS: ...` on screen | Network error or server exception | Retry; check connectivity; see the Error Log |
| `No Employee record linked to your user account` | Missing Employee link | Link the Employee |
| Alert attached to the wrong site | The guard had no Scheduled or Checked-In deployment today | Expected; the first Active site is used |
| No SMS | No contact with a phone first in order, or SMS Settings not configured | Put the on-call contact first and configure SMS Settings |
| Nobody is notified on screen | No handler listens for `sos_alert` in the source | Rely on the assigned occurrence, e-mail and SMS |
