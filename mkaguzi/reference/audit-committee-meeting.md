---
title: Audit Committee Meeting
order: 350
---

An Audit Committee Meeting records a meeting of the audit committee: when and where it was held, who chaired and attended, the agenda, discussion, decisions, action items and the approved minutes. It can reference the [Audit Committee Briefing](audit-committee-briefing.md) that was presented, and action items can point at an [Audit Finding](audit-finding.md). The Chief Audit Executive or Audit Manager prepares it, and submitting it records the minutes as approved.

**Module:** Audit. **Kind:** submittable, tracks changes.

![Audit Committee Meeting list view with a sample record](../images/audit-committee-meeting-01-list.png)

![Audit Committee Meeting form, Details tab with sample data](../images/audit-committee-meeting-02-form.png)

## Naming

Naming series (`naming_series` field), default `IIA-ACM-.YYYY.-.####`.

Title field: `meeting_title`.

Search fields: `meeting_title,chairperson,status`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select | v | `IIA-ACM-.YYYY.-.####` | `IIA-ACM-.YYYY.-.####` | Series `IIA-ACM-.YYYY.-.####` (mandatory, defaulted). |
| **Meeting Title** | `meeting_title` | Data | v |  |  | List view. |
| **Meeting Date** | `meeting_date` | Date | v |  |  | List view. List filter. |
| **Meeting Time** | `meeting_time` | Time |  |  |  |  |
| **Meeting Type** | `meeting_type` | Select | v | `Regular Quarterly` | `Regular Quarterly`, `Special Session`, `Annual Review`, `Closed Session`, `Joint Session` | Regular Quarterly, Special Session, Annual Review, Closed Session or Joint Session. List view. List filter. |
| **Location** | `location` | Data |  |  |  | Physical location or video conference URL |
| **Briefing Reference** | `briefing_reference` | Link |  |  | -> [Audit Committee Briefing](audit-committee-briefing.md) | The briefing presented at this meeting Link to the Audit Committee Briefing presented at this meeting; informational. |
| **Chairperson** | `chairperson` | Link | v |  | -> `User` | Mandatory user link. List view. |
| **Secretary** | `secretary` | Link |  |  | -> `User` | Optional user link for the minute-taker. |
| **Chief Audit Executive** | `chief_audit_executive` | Link |  |  | -> `User` |  |
| **Status** | `status` | Select | v | `Scheduled` | `Scheduled`, `In Progress`, `Minutes Drafted`, `Approved`, `Cancelled` | Scheduled, In Progress, Minutes Drafted, Approved or Cancelled; set to Approved automatically on submit. List view. List filter. |

### Attendees - Attendees

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Attendees** | `attendees` | Table |  |  | -> `Audit Committee Attendee` (child table) |  |

### Agenda & Discussion - Agenda & Discussion

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Agenda** | `agenda` | Text Editor |  |  |  |  |
| **Discussion Summary** | `discussion_summary` | Text Editor |  |  |  |  |
| **Decisions Made** | `decisions_made` | Text Editor |  |  |  |  |
| **Audit Plan Approved** | `audit_plan_approved` | Check |  |  |  | Tick when the committee approved the audit plan; no code reads it. |
| **CAE Report Received** | `cae_report_received` | Check |  |  |  | Also set automatically when a linked Audit Report is finalised or issued. |
| **Risk Outlook Reviewed** | `risk_outlook_reviewed` | Check |  |  |  | Tick when the committee reviewed the risk outlook; no code reads it. |

### Action Items - Action Items

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Action Items** | `action_items` | Table |  |  | -> `Audit Committee Action Item` (child table) |  |

### Minutes & Documentation - Minutes & Documentation

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Minutes** | `minutes_html` | Text Editor |  |  |  | Rich-text minutes. |
| **Minutes Approved Date** | `minutes_approved_date` | Date |  |  |  | Set to today when Status is Approved and Minutes Approved By is empty. |
| **Minutes Approved By** | `minutes_approved_by` | Link |  |  | -> `User` | Set to the saving user when Status is Approved and the field is empty. |
| **Next Meeting Date** | `next_meeting_date` | Date |  |  |  | Informational date for the next scheduled meeting. |

### Minutes & Documentation - Attachments

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Attachments List** | `attachments_list` | Small Text |  |  |  | Optional supporting documents Free text list of supporting documents. |
| **Amended From** | `amended_from` | Link |  |  | -> [Audit Committee Meeting](audit-committee-meeting.md) | Set by Frappe when a cancelled meeting is amended. Read-only. Not copied. |

## Child tables

### Audit Committee Attendee

Child table in field `attendees` (**Attendees**).

One row in the Attendees table of an [Audit Committee Meeting](audit-committee-meeting.md): a committee member or guest and whether they were present, absent, remote or arrived late.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Attendee User** | `attendee_user` | Link |  |  | -> `User` | List view. |
| **Attendee Name** | `attendee_name` | Data |  |  |  | List view. |
| **Role at Meeting** | `role_at_meeting` | Select | v |  | `Chairperson`, `Member`, `Secretary`, `Chief Audit Executive`, `Observer`, `Management Representative`, `External Auditor`, `Guest` |  |
| **Attendance Status** | `attendance_status` | Select |  | `Present` | `Present`, `Absent`, `Remote`, `Late Arrival` | Present, Absent, Remote or Late Arrival; defaults to Present. List view. |
| **Remarks** | `remarks` | Small Text |  |  |  |  |

- If Attendee User is set and Attendee Name is empty, the name is filled from the user's full name when the row is saved.

### Audit Committee Action Item

Child table in field `action_items` (**Action Items**).

One row in the Action Items table of an [Audit Committee Meeting](audit-committee-meeting.md): an action the committee agreed, its owner, due date, status and an optional link to an [Audit Finding](audit-finding.md).

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Action Description** | `action_description` | Small Text | v |  |  | List view. |
| **Responsible Person** | `responsible_person` | Link |  |  | -> `User` | List view. |
| **Due Date** | `due_date` | Date |  |  |  | List view. |
| **Priority** | `priority` | Select |  | `Medium` | `High`, `Medium`, `Low` |  |
| **Status** | `status` | Select |  | `Open` | `Open`, `In Progress`, `Completed`, `Deferred`, `Cancelled` | Open, In Progress, Completed, Deferred or Cancelled; not updated automatically. List view. |
| **Linked Finding** | `linked_finding` | Link |  |  | -> [Audit Finding](audit-finding.md) | Optional link to a finding Optional link to an Audit Finding that receives a comment when the meeting is submitted. |
| **Closure Notes** | `closure_notes` | Small Text |  |  |  |  |

- When the parent meeting is submitted, a row with a Linked Finding that exists adds a Comment on that finding quoting the action description, responsible person and due date.

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| Chief Audit Executive | v | v | v |  | v | v | v |  |  |  |
| Audit Manager | v | v | v |  | v | v | v |  |  |  |
| Auditor | v |  |  |  |  |  |  |  |  |  |
| Audit Committee Member | v | v |  |  | v |  |  |  |  |  |
| System Manager | v | v | v | v | v | v | v |  |  |  |

## Linked DocTypes

- [Audit Committee Briefing](audit-committee-briefing.md): via `briefing_reference`
- `User` (stock Frappe/ERPNext DocType): via `chairperson`, `secretary`, `chief_audit_executive`, `minutes_approved_by`, `Audit Committee Attendee.attendee_user`, `Audit Committee Action Item.responsible_person`
- [Audit Committee Meeting](audit-committee-meeting.md): via `amended_from`
- [Audit Finding](audit-finding.md): via `Audit Committee Action Item.linked_finding`

## Behaviour

- On save, if the Attendees table is empty the alert `No attendees recorded for this meeting.` is shown. The save is not blocked.
- On save, if Status is `Approved` and Minutes Approved By is empty, Minutes Approved By is set to the saving user and Minutes Approved Date to today.
- On submit, Status is set to `Approved` directly in the database, and each row in Action Items that has a Linked Finding pointing to an existing [Audit Finding](audit-finding.md) causes a Comment to be added on that finding: `Audit Committee action: <action description> (assigned to <responsible person>, due <due date>)`. The comment is created even if the submitting user cannot write to the finding. A failure on one row is written to the error log and does not stop the submit.
- When an [Audit Report](audit-report.md) that has this meeting in its Presented At (Committee Meeting) field reaches status Finalized or Issued, the report's save ticks CAE Report Received on this meeting without changing its modified timestamp.
- A new Audit Committee Attendee row with an Attendee User and no Attendee Name gets the user's full name automatically.
- Action Items rows keep their own status (Open, In Progress, Completed, Deferred, Cancelled); the sync to findings happens once, on submit, and later row changes do not update the finding.
- There is no form script, workflow or notification on this DocType.
- Permissions: Chief Audit Executive, Audit Manager and System Manager (create, write, submit, cancel, amend; System Manager can also delete), Audit Committee Member (read, write, submit), Auditor (read only).

## Related pages

- [Reference index](README.md)
