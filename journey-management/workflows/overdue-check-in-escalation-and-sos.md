---
title: Overdue Check-in Escalation and SOS
order: 40
---

Two things tell the control room that a traveller is in trouble: a check-in that does not arrive, and an SOS that the traveller raises. This page describes both as the code implements them, what the control room should do today, and the defects that stop each one working as designed.

> **Read first.** On the current build the automatic missed-check-in alert fails before it sends anything, and the portal SOS button cannot succeed. Use the manual procedure in "What to do today" until the app is fixed. Every defect below is listed with its exact message.

## Goal

- **Overdue check-in:** the TRM Manager and Security Officer users learn that a live journey has missed its check-in, first as a reminder and later as an escalation.
- **SOS:** a SEV 1 Incident Report exists within seconds of the traveller pressing SOS and the same two roles are told.

## Prerequisites

- Journey Plans with `journey_status = In-Progress`, a **Check-in Frequency** and at least one check-in; see [Scheduled check-ins and geofences](./scheduled-check-ins-and-geofences.md).
- The scheduler enabled and a worker running (the check runs every 15 minutes); see [Installation](../getting-started/installation.md).
- E-mail and SMS set up, and the recipients holding the roles the code addresses: **TRM Manager** and **Security Officer**. Users who only have *Journey Security Officer* receive nothing. See [Roles and permissions](../getting-started/roles-and-permissions.md) and [Notifications](../administration/notifications.md).

## Part 1: overdue check-in escalation

### Intended behaviour

`journey_management.api.tracking.check_overdue_checkins` is a scheduled job (cron `*/15 * * * *`).

1. It reads the **grace period** and **escalation delay** (minutes) from the enabled [Alert Configuration](../reference/alert-configuration.md) of type *Missed Check-in*. With none enabled the defaults are **30** and **60**.
2. For every Journey Plan with `journey_status = In-Progress` that has a `last_check_in`:
   - expected check-in = last check-in + interval (Hourly 60, Every 4 Hours 240, Daily 1440, Custom 60 minutes);
   - overdue minutes = now minus expected check-in.
3. Decision:

   | Overdue minutes | Action |
   |---|---|
   | 0 or less | nothing |
   | 1 to the grace period (30) | nothing |
   | more than the grace period, up to interval + grace + escalation | **Reminder**: subject `Missed Check-in Reminder: <journey> (<n> min overdue)` |
   | more than interval + grace + escalation | **Escalation**: subject `ESCALATION — Missed Check-in: <journey> (<n> min overdue)`, body prefixed `ESCALATION: ` |

4. A notification is an e-mail (sent immediately) to every user with the role TRM Manager or Security Officer, then an SMS `[ESCALATION: ]Missed check-in! Journey <name> (<customer>) is <n> min overdue.` to the same users' mobile numbers.

Rules to know: a journey that has **never** checked in is skipped; the job keeps no record of what it has sent, so while a journey stays overdue a new message goes out **every 15 minutes**; and because the escalation threshold adds the interval to a figure that already excludes it, an Hourly journey escalates 150 minutes after the expected check-in (60 + 30 + 60), not 90.

### What actually happens

The job fails in its first step. `_get_grace_period_minutes` selects the columns `grace_period_minutes` and `escalation_delay_minutes` from Alert Configuration; the DocType has neither (it has `escalation_minutes` and no grace field). Running the function on the sandbox raises:

```
OperationalError (1054, "Unknown column 'grace_period_minutes' in 'SELECT'")
```

and a call through the REST client method reports `DataError: Field not permitted in query: grace_period_minutes`. No journey is examined and **no missed-check-in message is ever sent**. The job's *Create Log* is off, so there is no Scheduled Job Log row either: the only signs are the job's *Last Execution* time advancing in **Scheduled Job Type** and the missing messages. See [Scheduled jobs](../administration/scheduled-jobs.md#check_overdue_checkins-every-15-minutes).

### What to do today (manual procedure)

1. Open the [Overdue Check-ins](../reports/overdue-check-ins.md) report (**Journey Management → Reports → Overdue Check-ins**). It lists journeys with `status` Approved or In Progress whose last check-in is older than the interval, most overdue first, with the security team's names. Set **Minimum Overdue Minutes** to your tolerance (for example 30).

   ![Overdue Check-ins report](../images/overdue-check-ins-01-report.png)

2. Look at the [TRM Command Center](./command-center-and-compliance-dashboard.md): the **Overdue Check-ins** card and the Last Check-in column.
3. Call the traveller and the **Assigned Team** members shown in the report.
4. If you cannot reach them, raise an Incident Report by hand ([Incident management](./incident-management-and-post-journey-review.md)).
5. Optional: create an **Auto Email Report** (Desk → Auto Email Report) on the Overdue Check-ins report with a short frequency so the list reaches the control room by e-mail.

Remember the three tools disagree about "overdue" (job: `journey_status`, grace and escalation; report: `status`, interval only, Custom = 480 minutes; Command Center: `status`, Custom = 60). Keep `journey_status` and `status` aligned; see [Status Field Model](../developer/status-fields.md).

## Part 2: SOS

### Intended behaviour

`journey_management.api.tracking.sos_alert(journey_plan, latitude, longitude, message="")`:

1. The journey must exist: `Journey Plan <name> does not exist.`
2. The caller must pass the journey access rule: Administrator, TRM Manager or Security Officer role, or an Employee on the journey's security team, or a Contact on its client travellers. Otherwise `You do not have permission to submit an SOS for this Journey Plan.`
3. It creates an **Incident Report** (ignoring permissions): type Security, severity **SEV 1 (Critical)**, status Open, incident date now, location as a GeoJSON point, description `SOS ALERT triggered from Journey Plan <name>.` plus the traveller's message (HTML-escaped) and `Location: <lat>, <lon>`.
4. It e-mails every TRM Manager and Security Officer user (`SOS ALERT — Journey Plan <name>`) with the location, the Incident Report name and the message.
5. It writes an Error Log `SOS ALERT: <journey>` and sends an SMS through two code paths, so each recipient with a mobile number gets two.
6. It returns `{"status": "sos_triggered", "incident_report": "<name>", "location": {...}}`.

The check does not require the journey to be In-Progress; any journey the user can access can raise an SOS.

### The portal SOS page

At `/journeyguard/sos` the traveller taps **SOS**, taps again within 5 seconds to confirm, and the page requests GPS and sends. If GPS is unavailable it sends latitude and longitude 0.

![Portal SOS page](../images/portal-desktop-05-sos.png)

### What actually happens

| Defect | Detail | Evidence |
|---|---|---|
| The portal sends an empty journey name | The SOS page always passes `journey_plan = ""`, so the API answers `Journey Plan  does not exist.` (two spaces). The page shows `Failed to send SOS. Please try again.` | Reproduced: `sos_alert("", 0, 0, "x")` raises `ValidationError: Journey Plan  does not exist.` |
| `frappe.has_role` does not exist | The access rule calls `frappe.has_role`, which Frappe 16.26.3 does not have. For every user except `Administrator`, `sos_alert` stops with `AttributeError: module 'frappe' has no attribute 'has_role'` before it creates anything | Reproduced for `get_journey_tracking`, the same helper; `sos_alert` calls the same function |
| Offline SOS is dead code | The service worker queue is never fed and never registered | See [Traveller portal](./traveller-portal.md) |
| Recipient roles | Only TRM Manager and Security Officer are addressed, not Journey Security Officer | `api/tracking.py` |
| Double SMS | Two SMS modules both run | [Notifications](../administration/notifications.md#sms) |

So today an SOS works only when an **Administrator** calls the API with a real journey name. It cannot succeed from the portal.

### What to do today

1. Give travellers a telephone number for the control room (and print it in the briefing; see [Briefings](./briefings.md)). Do not tell them the portal SOS is a safe channel.
2. Control-room staff who receive a call create the Incident Report by hand (type Security, severity SEV 1 (Critical)), as in [Incident management and post-journey review](./incident-management-and-post-journey-review.md).
3. Test any fix in a sandbox first: calling `sos_alert` sends real e-mail and SMS to the roles.

## Verify

- **Overdue job:** Desk → **Scheduled Job Type**, filter Method starts with `journey_management`: `check_overdue_checkins` shows a recent *Last Execution*. A fixed job produces, for a journey overdue beyond the grace period, an e-mail with the subject above in the recipients' inbox (none leaves a site that has `mute_emails` set) and an SMS to their mobile numbers.
- **SOS (after a fix, in a sandbox):** a new Incident Report with severity SEV 1 (Critical), the Error Log `SOS ALERT: <journey>`, and messages to the two roles.

## Common errors and fixes

| Symptom | Cause | Fix |
|---|---|---|
| No missed-check-in messages although journeys are overdue | `OperationalError (1054, "Unknown column 'grace_period_minutes' in 'SELECT'")` | App fix: read `escalation_minutes` (and add a grace field) in `_get_grace_period_minutes`; use the report meanwhile |
| Reminders every 15 minutes for the same journey | No de-duplication | App change; or set the journey's status so it is no longer In-Progress |
| Field staff are not alerted | They hold only *Journey Security Officer* | Add the *Security Officer* role |
| `Failed to send SOS. Please try again.` on the portal | Empty journey name sent | App fix; see [Traveller portal](./traveller-portal.md) |
| `AttributeError: module 'frappe' has no attribute 'has_role'` | The helper `_user_has_journey_access` | Replace with `"TRM Manager" in frappe.get_roles(user)` and the same for Security Officer |
| `You do not have permission to submit an SOS for this Journey Plan.` | User is not on the team or travellers (or has no Employee/Contact link) | Link the user's Employee to the security team row, or the Contact to the traveller row; see [Traveller portal access](../getting-started/traveller-portal-access.md) |
| The overdue report and the job list different journeys | They read different status fields and rules | See above |

## Related pages

- [Reference index](../reference/README.md)
- [Alert Configuration](../reference/alert-configuration.md)
- [Incident Report](../reference/incident-report.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
- [Check-ins and geofence tracking (developer)](../developer/check-ins-and-geofences.md)
