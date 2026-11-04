---
title: Occurrence
order: 120
---

An **Occurrence** is an incident report: a security event, operational problem, HR matter, client complaint or health-and-safety issue raised at a [Client Site](client-site.md). The form follows the incident-report layout used by the customer (impact questions, reporter details, location), plus status, assignment, escalation, resolution, attachments and action items. Guards raise occurrences from the mobile or web app; supervisors work them in Desk.

![Occurrence form, top half](../images/occurrence-01-form-part1.png)

![Occurrence form, bottom half](../images/occurrence-01-form-part2.png)

![Occurrence list view](../images/occurrence-02-list.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Series** | `naming_series` | Select |  | Options: `OCC-.YYYY.-.#####`. |
| **Company** | `company` | Link | Yes | Company of the site. Mobile reports take it from the reporting employee. |
| **Client Site** | `client_site` | Link | Yes | Site where it happened. Its **Client Notification Level** decides whether the client is e-mailed. |
| **Guard Post** | `guard_post` | Data |  | Post name as free text. |
| **Category** | `category` | Select | Yes | `Security`, `Operational`, `HR`, `Client Complaint` or `Health and Safety`. Options: `Security`, `Operational`, `HR`, `Client Complaint`, `Health and Safety`. |
| **Severity** | `severity` | Select | Yes | `Critical`, `High`, `Medium` or `Low`. Raised automatically by `auto_set_severity` (see Behaviour). Options: `Critical`, `High`, `Medium`, `Low`. |
| **Reported By** | `reported_by` | Link |  | Employee who reported it. |
| **Reported Date/Time** | `reported_datetime` | Datetime | Yes | Filled with the current time on save when empty. |
| **Description** | `description` | Text Editor | Yes | What happened. Saving queues an English/French translation into the hidden `description_en` and `description_fr` fields. |
| **Zone / Area Details** | `zone_details` | Small Text |  | Zone or area of the site. |
| **Shift / Equipe** | `shift_type` | Link |  | Shift during which it happened (label **Shift / Equipe**). |
| **Arrest Made?** | `arrest_made` | Select | Yes | Required Yes/No (the first option is blank, so it must be chosen). When `Yes`, **Arrest Details** appears. Options: (blank), `Yes`, `No`. |
| **Arrest Details** | `arrest_details` | Small Text |  | Shown only when `doc.arrest_made=='Yes'`. |
| **Injuries Reported?** | `injuries_reported` | Select | Yes | Required Yes/No. `Yes` raises severity to at least `High`. Options: (blank), `Yes`, `No`. |
| **Injury Details** | `injury_details` | Small Text |  | Shown only when `doc.injuries_reported=='Yes'`. |
| **Fatalities Reported?** | `fatalities_reported` | Select | Yes | Required Yes/No. `Yes` forces severity `Critical`. Options: (blank), `Yes`, `No`. |
| **Fatality Details** | `fatality_details` | Small Text |  | Shown only when `doc.fatalities_reported=='Yes'`. |
| **Property Damage?** | `property_damage` | Select | Yes | Required Yes/No. When `Yes`, **Damage Details** appears. Options: (blank), `Yes`, `No`. |
| **Damage Details** | `damage_details` | Small Text |  | Shown only when `doc.property_damage=='Yes'`. |
| **Reporter Name** | `reporter_name` | Data | Yes | Required. Mobile reports fill it with the employee name unless overridden. |
| **Reporter Rank** | `reporter_rank` | Data |  | Rank of the reporter; mobile reports fill it from the Employee `guard_rank` custom field. |
| **Reporter Badge Number (GW)** | `reporter_badge_number` | Data |  | GW number of the reporter; mobile reports fill it from the Employee `gw_number` custom field. |
| **GPS Latitude** | `gps_latitude` | Float |  | Latitude of the incident (precision 8). Enables the **View on Map** button. Precision 8. |
| **GPS Longitude** | `gps_longitude` | Float |  | Longitude of the incident (precision 8). Precision 8. |
| **Status** | `status` | Select |  | Workflow state; default `Open`. Moved by the form buttons, by auto-assignment and by escalation. Options: `Open`, `Assigned`, `Investigating`, `Action Required`, `Escalated`, `Resolved`, `Closed`. Default `Open`. |
| **Assigned To** | `assigned_to` | Link |  | Employee responsible. Set by the **Assign** button or by auto-assignment of High and Critical occurrences. |
| **Escalated To** | `escalated_to` | Link |  | Employee the occurrence was escalated to. |
| **Escalation Level** | `escalation_level` | Int |  | 0 = not escalated. Incremented by `escalate()`; used by the hourly auto-escalation. Default `0`. |
| **Escalation Date/Time** | `escalation_datetime` | Datetime |  | Time of the last escalation. Shown only when `doc.escalation_level > 0 // doc.status == 'Escalated'`. |
| **Resolution Notes** | `resolution_notes` | Text |  | How it was resolved. Set by the **Resolve** button. |
| **Resolved By** | `resolved_by` | Link |  | Employee who resolved it. Shown only when `doc.status == 'Resolved' // doc.status == 'Closed'`. |
| **Closed Date/Time** | `closed_datetime` | Datetime |  | Set by the **Resolve** and **Close** buttons. |
| **Client Notified** | `client_notified` | Check |  | Read-only; set to 1 when the e-mail to the site contacts was sent. Default: unchecked. Read-only. |
| **Attachments** | `attachments` | Table |  | Photos and documents. See [Occurrence Attachment](occurrence-attachment.md). |
| **Action Items** | `action_items` | Table |  | Follow-up tasks. See [Occurrence Action Item](occurrence-action-item.md). |
| **Description (EN)** | `description_en` | Text Editor |  | Machine translation target; written by the translation job. Hidden on the form. |
| **Description (FR)** | `description_fr` | Text Editor |  | Machine translation target; written by the translation job. Hidden on the form. |
| **Resolution Notes (EN)** | `resolution_notes_en` | Text |  | Machine translation target; written by the translation job. Hidden on the form. |
| **Resolution Notes (FR)** | `resolution_notes_fr` | Text |  | Machine translation target; written by the translation job. Hidden on the form. |

Sections on the form, in order: **Impact Assessment**, **Reporter & Location**, **Status & Assignment**, **Attachments**, **Action Items**, **Translations**.

## Naming, type and linked DocTypes

Naming series field `naming_series` with the single option `OCC-.YYYY.-.#####` (for example `OCC-2026-00001`). Submittable: no. Track changes: on. Title field: `category`. Default sort: `reported_datetime` DESC.

Child tables: [Occurrence Attachment](occurrence-attachment.md) (`attachments`) and [Occurrence Action Item](occurrence-action-item.md) (`action_items`). Links to [Client Site](client-site.md), the stock **Company**, **Employee** and **Shift Type**. The DocType JSON defines dashboard links to **Guard Deployment** (matched on `client_site`) and **Client Site**; the form script adds similar groups.

> **Unverified in the sandbox:** the four `*_en`/`*_fr` translation fields are defined in the source JSON; the sandbox database was behind the source and may not show them.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| GuardForce Guard | Yes | Yes | Yes |  |  |  |  |  |  |
| GuardForce Site Supervisor | Yes | Yes | Yes |  |  |  |  |  |  |
| GuardForce Ops Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| GuardForce Country Manager | Yes |  |  |  | Yes | Yes | Yes |  |  |
| GuardForce Regional Director | Yes |  |  |  | Yes | Yes | Yes |  |  |
| GuardForce Admin | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

The DocType is not submittable, so Submit and Cancel do not apply.

## Behaviour

**On every save** (`validate`): fills `reported_datetime` when empty and runs `auto_set_severity`: `fatalities_reported = Yes` sets `Critical`; otherwise `injuries_reported = Yes` raises a `Medium` or `Low` severity to `High` (it never lowers a `High` or `Critical`).

**After insert** (`after_insert`):
1. `notify_client_if_configured`: depending on the site's **Client Notification Level** (`All`; `High and Critical`; `Critical Only`; `None` sends nothing) it e-mails every site contact that has **Receives Notifications** and an e-mail address, with subject `[<severity>] Occurrence at <site name>: <category>`, then sets **Client Notified**. A mail failure is logged to the Error Log with the title `Occurrence notification failed for <name>` and is otherwise ignored.
2. For `Critical` and `High` occurrences `auto_assign_ops_manager` picks the first user holding the role `GuardForce Ops Manager`, takes that user's Employee and, if one exists, sets **Assigned To** and status `Assigned`. The lookup is by role only, not by company or site, and the first row returned wins.

**Form buttons** (`occurrence.js`): **Assign** (status `Open`) opens a dialog for the assignee and sets `Assigned`; **Escalate** (status `Assigned` or `Investigating`) asks for the employee and level and sets `Escalated`; **Resolve** (any status except `Resolved` and `Closed`) asks for notes, sets resolver, `closed_datetime` and `Resolved`; **Close** (status `Resolved`) sets `Closed`; **View on Map** appears with coordinates. Indicator colours: Open red, Assigned blue, Investigating orange, Action Required yellow, Escalated red, Resolved green, Closed dark grey; the severity pill is red, orange, yellow, grey. The **Resolve** button also fills `closed_datetime` even though the status is `Resolved`, not `Closed`.

**Whitelisted methods** on the document: `escalate()` (adds 1 to the level, status `Escalated`, `escalation_datetime` now, then picks the first user with `GuardForce Country Manager` at level 1 or `GuardForce Regional Director` at higher levels and sets **Escalated To** to that user's Employee), `resolve(resolution_notes)` and `close()`.

**Scheduled jobs.** `auto_escalate_occurrences` (hourly) escalates occurrences whose status is not `Resolved`, `Closed` or `Escalated`: `Critical` open for at least 4 hours with level below 2; `High` open at least 24 hours with level below 1; any severity open at least 48 hours with level below 2. `flag_overdue_action_items` (daily) marks overdue action items. See [Scheduled jobs](../administration/scheduled-jobs.md).

**Mobile API.** `report_occurrence(...)` creates an occurrence for the calling employee; the four Yes/No questions default to `No`. `send_sos(latitude, longitude, message)` creates a `Critical` occurrence of category `Security` with description `SOS ALERT from <name>. <message or "Emergency assistance requested.">`, uses today's deployment site (or the first active site of the company, then any active site, otherwise throws `No active Client Site found. Please contact your administrator.`), publishes the realtime event `sos_alert` and tries a server-side SMS to the first site contact. See [SOS panic alert](../workflows/sos-panic-alert.md).

## Related pages

- [Occurrence Action Item](occurrence-action-item.md)
- [Occurrence Attachment](occurrence-attachment.md)
- [Client Site](client-site.md)
- [Incidents and SLA notifications](../workflows/incidents-and-sla-notifications.md)
- [SOS panic alert](../workflows/sos-panic-alert.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
- [Translation](../administration/translation.md)
