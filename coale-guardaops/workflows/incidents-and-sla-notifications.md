---
title: Incidents and SLA notifications
order: 70
---

An **Occurrence** is an incident reported at a site: a break-in attempt, a complaint, an injury, an equipment failure. The app sets a minimum severity from the impact fields, e-mails the client according to the site's notification level, assigns High and Critical occurrences to an operations manager, and escalates unresolved ones over time.

## Goal

Report an incident, work it through to closure, and understand who is notified and when it escalates.

## Prerequisites

- A [Client Site](client-sites-and-guard-posts.md); for client e-mails, **Client Notification Level** plus at least one Site Contact with an e-mail and **Receives Notifications** ticked, and an outgoing e-mail account ([Notifications](../administration/notifications.md)).
- Role: Guards and Site Supervisors can create and edit occurrences; Ops Manager and Admin can also delete.

## Steps: report (field)

1. In the web app open **Incidents** (`/guardaops/occurrences`) and tap **+ Report**, or go to `/guardaops/occurrences/new`.
2. Choose the **Site** (Active sites only), type a **Guard Post** (optional), choose **Category** (`Security`, `Operational`, `HR`, `Client Complaint`, `Health and Safety`; default `Operational`) and **Severity** (`Low`, `Medium` default, `High`, `Critical`), and write the **Description**.
3. Submit. The screen shows `Occurrence Reported` and the reference (for example `OCC-2026-00003`).

![Incident list in the web app](../images/web-app-and-mobile-app-04-incidents.png)

![Report Occurrence](../images/web-app-and-mobile-app-05-report-incident.png)

The Android app's native incident screen sends the full KCC-format report through the same method (`report_occurrence`), adding shift, zone, arrest, injury, fatality and property-damage answers and the reporter's name, rank and badge number.

## Steps: handle (Desk)

1. Open **GuardForce Operations > Incidents > Occurrence** (`/app/occurrence`). Statuses: `Open`, `Assigned`, `Investigating`, `Action Required`, `Escalated`, `Resolved`, `Closed`.
2. On an `Open` occurrence click **Assign**, pick the Employee, and confirm: **Assigned To** is set and status becomes `Assigned`.
3. While `Assigned` or `Investigating` an **Escalate** button asks for the person and the level.
4. Add corrective work in **Action Items** (description, assignee, due date, status) and evidence in **Attachments**.
5. Click **Resolve** and enter **Resolution Notes**: status `Resolved`. Then **Close**: status `Closed` and **Closed Datetime** is stamped.

![Occurrence form, top](../images/occurrence-01-form-part1.png)

![Occurrence form, bottom](../images/occurrence-01-form-part2.png)

![Action items](../images/occurrence-action-item-01-grid.png)

![Attachments](../images/occurrence-attachment-01-grid.png)

![Occurrence list](../images/occurrence-02-list.png)

Field details: [Occurrence](../reference/occurrence.md), [Occurrence Action Item](../reference/occurrence-action-item.md), [Occurrence Attachment](../reference/occurrence-attachment.md).

## What the system does

- **Validate**: **Reported Datetime** defaults to now. **Severity** is raised automatically: **Fatalities Reported** `Yes` forces `Critical`; **Injuries Reported** `Yes` forces at least `High` (a Low or Medium becomes High).
- **After insert**:
  1. Client e-mail by site level: `All` sends for every occurrence; `High and Critical` for those two severities; `Critical Only` for Critical; `None` never. Recipients are the Site Contacts with an e-mail and **Receives Notifications**. Subject: `[<severity>] Occurrence at <site>: <category>`; body lists site, category, severity and description. On success **Client Notified** is ticked. A mail failure is logged in the Error Log and does not block the occurrence.
  2. For `Critical` and `High`: auto-assign. The first user holding `GuardForce Ops Manager` who has an Employee becomes **Assigned To**, and status becomes `Assigned` ([Known issue 7](../administration/troubleshooting.md#known-issues)).
- **Hourly escalation** (`auto_escalate_occurrences`) examines occurrences whose status is not `Resolved`, `Closed` or `Escalated`:
  - `Critical` open 4 hours or more with escalation level below 2;
  - `High` open 24 hours or more with level below 1;
  - any severity open 48 hours or more with level below 2.
  It calls the controller `escalate()`: level +1, status `Escalated`, **Escalation Datetime** now, **Escalated To** = first Country Manager (level 1) or first Regional Director (later levels) who has an Employee.
- **Daily** `flag_overdue_action_items` sets action items past their due date from `Pending` or `In Progress` to `Overdue`.
- **Translation**: description and resolution notes are queued for English/French translation on save ([Translation](../administration/translation.md)).
- **SLA fields**: **SLA Response Time (minutes)** and **SLA Document** on the site are stored and shown on the phone; the server does not measure or enforce a response time, so "SLA notifications" means the client e-mail level above and the time-based escalation.

> The Desk buttons Assign, Escalate, Resolve and Close set the fields in the form and save; they do not call the controller methods. Desk escalation therefore uses the level typed in the dialog, and the automatic choice of the next-level manager and `closed_datetime` handling run only through the API or the hourly job. See [Known issue 4](../administration/troubleshooting.md#known-issues).

## Verify

1. The new occurrence appears in the web app list and in Desk. A fatality gives Critical; check **Severity**.
2. For a High or Critical occurrence: **Assigned To** and status `Assigned`.
3. With level `All` and a contact e-mail: the Email Queue has a row for the occurrence; **Client Notified** is ticked.
4. Number cards **Open Occurrences** and chart **Occurrences by Severity** reflect it.

## Common errors

| Symptom | Cause | Fix |
|---|---|---|
| No e-mail to the client | Level `None`, severity below the level, no contact with e-mail, contact not flagged, or no outgoing e-mail | Check the site and contact fields ([Notifications](../administration/notifications.md)) |
| `Occurrence notification failed for <name>` in Error Log | Mail sending raised an error | Fix the e-mail account |
| High occurrence not assigned | No user holds Ops Manager, or that user has no Employee | Link the Employee or assign by hand |
| Escalated to someone in another company | First role holder returned regardless of company | Known defect |
| Reporter error `No Employee record linked to your user account` | Missing **User ID** on Employee | Link the Employee |
