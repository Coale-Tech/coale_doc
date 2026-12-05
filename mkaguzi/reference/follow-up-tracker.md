---
title: Follow-up Tracker
order: 230
---

A Follow-up Tracker monitors the implementation of one Audit Finding after the report is issued. It records how often the audit team checks, the objective of the follow-up, each follow-up activity, the current status and ratings, and the closure decision. Auditors use it to schedule recurring checks and to show evidence that a finding was followed up until closure.

**Module:** Findings. **Kind:** tracks changes.

![Follow-up Tracker form, Details tab with sample data](../images/follow-up-tracker-02-form.png)

## Naming

Naming series (`naming_series` field), default `IIA-FUT-.YYYY.-.####`.

Title field: `tracker_id`.

Search fields: `title,status`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select | v | `IIA-FUT-.YYYY.-.####` | `IIA-FUT-.YYYY.-.####` |  |
| **Tracker ID** | `tracker_id` | Data |  |  |  | Generated at naming time as FUT-<finding_id>-<NN>; the document name itself comes from the naming series. Read-only. Not copied. Fetched from `name`. List view. |
| **Audit Finding** | `audit_finding` | Link | v |  | -> [Audit Finding](audit-finding.md) | List view. List filter. |
| **Finding Title** | `finding_title` | Data |  |  |  | Copied from the linked finding when empty. Read-only. List view. |
| **Status** | `status` | Select | v |  | `Active`, `Completed`, `On Hold`, `Cancelled` | List view. List filter. |
| **Follow-up Type** | `follow_up_type` | Select | v |  | `Corrective Action Monitoring`, `Preventive Measure Verification`, `Process Improvement Tracking`, `Risk Mitigation Assessment`, `Compliance Verification` | List view. List filter. |
| **Start Date** | `start_date` | Date | v |  |  |  |
| **Next Due Date** | `next_due_date` | Date |  |  |  | Calculated on save from the last follow-up (or start) date and the frequency; not changed for One-time and As Needed. List filter. |
| **Frequency** | `frequency` | Select | v |  | `Monthly`, `Quarterly`, `Semi-Annual`, `Annual`, `One-time`, `As Needed` |  |

### Details - Follow-up Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Follow-up Objective** | `follow_up_objective` | Text Editor | v |  |  |  |
| **Success Criteria** | `success_criteria` | Text Editor |  |  |  |  |
| **Responsible Person** | `responsible_person` | Link | v |  | -> `User` |  |
| **Responsible Department** | `responsible_department` | Link | v |  | -> `Department` |  |

### History & Progress - Follow-up History

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Follow-up Activities** | `follow_up_activities` | Table |  |  | -> `Finding Follow-up Activity` (child table) | Rows are entered by the user; the row-level checks defined on Finding Follow-up Activity are not invoked when the tracker is saved. |
| **Last Follow-up Date** | `last_follow_up_date` | Date |  |  |  | Read-only; taken from the newest row in Follow-up Activities. Read-only. |
| **Last Follow-up By** | `last_follow_up_by` | Link |  |  | -> `User` | Read-only; taken from the newest row in Follow-up Activities. Read-only. |
| **Last Findings** | `last_findings` | Text Editor |  |  |  | Read-only; copied from the Findings text of the newest follow-up activity. Read-only. |
| **Next Steps** | `next_steps` | Text Editor |  |  |  |  |

### History & Progress - Progress Assessment

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Current Status** | `current_status` | Select |  |  | `On Track`, `Behind Schedule`, `At Risk`, `Off Track`, `Completed Successfully` |  |
| **Progress Rating (1-5)** | `progress_rating` | Rating |  |  |  |  |
| **Effectiveness Rating (1-5)** | `effectiveness_rating` | Rating |  |  |  |  |
| **Issues Identified** | `issues_identified` | Text Editor |  |  |  |  |
| **Recommendations** | `recommendations` | Text Editor |  |  |  |  |

### Escalation - Escalation

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Escalation Required** | `escalation_required` | Check |  |  |  |  |
| **Escalation Level** | `escalation_level` | Select |  |  | `Manager`, `Senior Management`, `Audit Committee`, `Board` |  |
| **Escalation Reason** | `escalation_reason` | Text |  |  |  |  |
| **Escalation Date** | `escalation_date` | Date |  |  |  |  |

### Closure - Closure

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Closure Criteria Met** | `closure_criteria_met` | Check |  |  |  |  |
| **Closure Date** | `closure_date` | Date |  |  |  | Set to today on save when Closure Criteria Met is checked and no date is entered. |
| **Closed By** | `closed_by` | Link |  |  | -> `User` |  |
| **Closure Reason** | `closure_reason` | Select |  |  | `Successfully Completed`, `No Longer Required`, `Alternative Solution Implemented`, `Management Decision` |  |
| **Final Assessment** | `final_assessment` | Text Editor |  |  |  |  |
| **Attachments** | `attachments` | Attach |  |  |  |  |
| **Notes** | `notes` | Text Editor |  |  |  |  |

## Child tables

### Finding Follow-up Activity

Child table in field `follow_up_activities` (**Follow-up Activities**).

One row in the Follow-up History table of an Audit Finding, or in the Follow-up Activities table of a Follow-up Tracker: a dated check on the progress of a finding's remediation.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Follow-up Date** | `follow_up_date` | Date | v |  |  | List view. |
| **Follow-up Type** | `follow_up_type` | Select | v |  | `Status Check`, `Progress Review`, `Implementation Verification`, `Effectiveness Assessment`, `Closure Review` | List view. |
| **Follow-up By** | `follow_up_by` | Link | v |  | -> `User` | List view. |
| **Findings/Observations** | `findings` | Text |  |  |  |  |
| **Actions Taken** | `actions_taken` | Text |  |  |  |  |
| **Next Follow-up Date** | `next_follow_up_date` | Date |  |  |  | Entered by the user for the row; the tracker's own next due date is calculated from the frequency instead. |
| **Status** | `status` | Select | v |  | `Open`, `In Progress`, `Completed`, `Overdue` | Options are Open, In Progress, Completed and Overdue; Overdue is not set automatically on save. List view. |

- On a Follow-up Tracker, the row with the latest `follow_up_date` sets the tracker's last follow-up date, user and findings text and restarts the next due date calculation.
- Follow-up activity rows are saved as you enter them: set the row Status (including Overdue), the findings or observations of a completed follow-up and **Follow-up By** yourself.

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| Chief Audit Executive | v | v | v | v | v | v | v |
| Audit Manager | v | v | v |  | v | v | v |
| Auditor | v | v | v |  | v | v | v |
| Audit Reviewer | v |  |  |  | v | v | v |
| Audit Committee Member | v |  |  |  | v |  | v |
| Management | v |  |  |  | v |  | v |
| System Manager | v | v | v | v | v | v | v |

## Linked DocTypes

- [Audit Finding](audit-finding.md): via `audit_finding`
- `User` (stock Frappe/ERPNext DocType): via `responsible_person`, `last_follow_up_by`, `closed_by`, `Finding Follow-up Activity.follow_up_by`
- `Department` (stock Frappe/ERPNext DocType): via `responsible_department`

## Behaviour

- Naming: the document name comes from the naming series `IIA-FUT-.YYYY.-.####`. The read-only `tracker_id` is generated as `FUT-<finding_id of the linked finding>-<NN>`, where NN is the number of trackers already linked to that finding plus one, padded to 2 digits.
- On save, if `finding_title` is empty it is copied from the linked finding.
- Next due date: `next_due_date` = the base date plus 1 (Monthly), 3 (Quarterly), 6 (Semi-Annual) or 12 (Annual) months, where the base date is `last_follow_up_date` when set, otherwise `start_date`. One-time and As Needed leave `next_due_date` unchanged.
- Activity roll-up: when `follow_up_activities` has rows, the row with the latest `follow_up_date` is used to set `last_follow_up_date`, `last_follow_up_by` and `last_findings` (from the activity's Findings), and the next due date is then recalculated from that date.
- Closure: when `closure_criteria_met` is checked and `closure_date` is empty, `closure_date` is set to today on save.
- The tracker has no form script, no whitelisted methods and no workflow. The `status` field (Active, Completed, On Hold, Cancelled) is changed by hand.
- The tracker's `next_due_date` is independent of the Audit Finding's own `next_follow_up_date`; neither updates the other.
- No notification, email or scheduled job in the app uses `next_due_date`; the Mkaguzi - Follow-up Due email template is based on the Audit Finding's `next_follow_up_date` field (see the notes).

## Related pages

- [Reference index](README.md)
