---
title: Corrective Action Plan
order: 220
---

A Corrective Action Plan (CAP) records the actions management commits to take to resolve an Audit Finding: who owns it, the target date, the milestones, cost and resources, progress, and how completion is verified. Management users update it as work proceeds and audit staff verify and close it. A finding can have more than one CAP.

**Module:** Findings. **Kind:** submittable, tracks changes.

![Corrective Action Plan list view with a sample record](../images/corrective-action-plan-01-list.png)

## Naming

Naming series (`naming_series` field), default `IIA-CAP-.YYYY.-.#####`.

Title field: `title`.

Search fields: `title,responsible_person,status`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select | v | `IIA-CAP-.YYYY.-.#####` | `IIA-CAP-.YYYY.-.#####` |  |
| **Plan ID** | `plan_id` | Data |  |  |  | Generated at naming time as CAP-<finding_id>-<NN>; the document name itself comes from the naming series. Read-only. Not copied. Fetched from `name`. List view. |
| **Audit Finding** | `audit_finding` | Link | v |  | -> [Audit Finding](audit-finding.md) | List view. List filter. |
| **Title** | `title` | Data | v |  |  | List view. |
| **Status** | `status` | Select | v |  | `Draft`, `Approved`, `In Progress`, `On Hold`, `Completed`, `Cancelled` | Driven by the Corrective Action Workflow; Completed also moves a finding from Action in Progress to Pending Verification. List view. List filter. |
| **Priority** | `priority` | Select | v |  | `Low`, `Medium`, `High`, `Critical` | Mapped from the finding's risk rating when the CAP is created from a finding. List view. List filter. |
| **Start Date** | `start_date` | Date |  |  |  |  |
| **Target Completion Date** | `target_completion_date` | Date | v |  |  | List filter. |
| **Actual Completion Date** | `actual_completion_date` | Date |  |  |  | Filled with today's date when the plan is Completed or submitted without one. |

### Action - Plan Details

![Corrective Action Plan form, Action tab with the action description and root cause analysis](../images/corrective-action-plan-03-tab-action.png)

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Action Description** | `action_description` | Text Editor | v |  |  |  |
| **Root Cause Analysis** | `root_cause_analysis` | Text Editor |  |  |  |  |
| **Expected Outcomes** | `expected_outcomes` | Text Editor |  |  |  |  |
| **Success Criteria** | `success_criteria` | Text Editor |  |  |  |  |

### Action - Responsibility

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Responsible Person** | `responsible_person` | Link | v |  | -> `User` | List view. |
| **Responsible Department** | `responsible_department` | Link | v |  | -> `Department` |  |
| **Accountable Person** | `accountable_person` | Link |  |  | -> `User` |  |
| **Supporting Team** | `supporting_team` | Small Text |  |  |  |  |

### Action - Resources

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Estimated Cost** | `estimated_cost` | Currency |  |  |  |  |
| **Actual Cost** | `actual_cost` | Currency |  |  |  |  |
| **Resources Required** | `resources_required` | Text |  |  |  |  |
| **Allocated Resources** | `allocated_resources` | Text |  |  |  |  |

### Milestones - Milestones

![Corrective Action Plan form, Milestones tab with the milestone table and progress tracking](../images/corrective-action-plan-04-tab-milestones.png)

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Milestones** | `milestones` | Table |  |  | -> `Finding Action Milestone` (child table) | Rows are entered by the user; the row-level checks defined on Finding Action Milestone are not invoked when the plan is saved. |

### Milestones - Progress Tracking

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Overall Progress** | `overall_progress` | Select |  |  | `Not Started`, `Planning`, `In Progress`, `Review`, `Testing`, `Completed` | Derived from `completion_percentage` when milestones exist (Not Started, Planning, In Progress, Review, Completed). |
| **Completion Percentage** | `completion_percentage` | Percent |  |  |  | Calculated from milestone rows when there are any; forced to 100 for Completed and 0 for Cancelled. |
| **Last Progress Update** | `last_progress_update` | Date |  |  |  | Set to today when the plan is saved with status In Progress or Completed; the web form can also set it. |
| **Progress Notes** | `progress_notes` | Text Editor |  |  |  |  |

### Milestones - Issues & Risks

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Identified Issues** | `identified_issues` | Text Editor |  |  |  |  |
| **Mitigation Actions** | `mitigation_actions` | Text Editor |  |  |  |  |
| **Escalation Required** | `escalation_required` | Check |  |  |  |  |
| **Escalation Details** | `escalation_details` | Text |  |  |  |  |

### Verification - Verification

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Verification Required** | `verification_required` | Check |  | `1` |  |  |
| **Verification Method** | `verification_method` | Select |  |  | `Document Review`, `Re-testing`, `Observation`, `Interview`, `Data Analysis`, `Audit Testing` |  |
| **Verification Date** | `verification_date` | Date |  |  |  |  |
| **Verified By** | `verified_by` | Link |  |  | -> `User` |  |
| **Verification Results** | `verification_results` | Text Editor |  |  |  |  |

### Verification - Approval

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Approval Required** | `approval_required` | Check |  |  |  |  |
| **Approved By** | `approved_by` | Link |  |  | -> `User` |  |
| **Approval Date** | `approval_date` | Date |  |  |  |  |
| **Approval Notes** | `approval_notes` | Text |  |  |  |  |

### Closure - Closure

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Closure Reason** | `closure_reason` | Select |  |  | `Successfully Completed`, `No Longer Applicable`, `Alternative Solution`, `Cancelled by Management` | Entered by the user; not mapped from the finding. |
| **Closure Notes** | `closure_notes` | Text Editor |  |  |  |  |
| **Lessons Learned** | `lessons_learned` | Text Editor |  |  |  |  |
| **Attachments** | `attachments` | Attach |  |  |  |  |
| **Created By** | `created_by` | Link |  |  | -> `User` | Read-only. |
| **Created On** | `created_on` | Datetime |  |  |  | Read-only. |

## Child tables

### Finding Action Milestone

Child table in field `milestones` (**Milestones**).

One row in the Milestones table of an Audit Finding or a Corrective Action Plan: a dated step of the action plan with its own status.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Milestone Description** | `milestone_description` | Data | v |  |  | List view. |
| **Due Date** | `due_date` | Date | v |  |  | List view. |
| **Status** | `status` | Select | v |  | `Not Started`, `In Progress`, `Completed`, `Delayed` | Options are Not Started, In Progress, Completed and Delayed; only Completed is counted in the CAP progress calculation. List view. |
| **Completion Date** | `completion_date` | Date |  |  |  | Entered by the user; the row-level default is not applied on save. |
| **Notes** | `notes` | Text |  |  |  |  |

- On a Corrective Action Plan, the share of rows with Status Completed drives the plan's completion percentage and overall progress.
- Milestone rows are saved as you enter them: set the milestone Status and fill **Completion Date** yourself when a milestone is Completed.

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| Chief Audit Executive | v | v | v | v | v | v | v | v | v | v |
| Audit Manager | v | v | v |  | v | v | v | v | v | v |
| Auditor | v | v | v |  | v |  |  | v | v | v |
| Audit Reviewer | v |  |  |  |  |  |  | v | v | v |
| Audit Committee Member | v |  |  |  |  |  |  | v |  | v |
| Management | v |  |  |  |  |  |  | v |  | v |
| System Manager | v | v | v | v | v | v | v | v | v | v |

## Linked DocTypes

- [Audit Finding](audit-finding.md): via `audit_finding`
- `User` (stock Frappe/ERPNext DocType): via `responsible_person`, `accountable_person`, `verified_by`, `approved_by`, `created_by`
- `Department` (stock Frappe/ERPNext DocType): via `responsible_department`

## Behaviour

- Naming: the document name comes from the naming series `IIA-CAP-.YYYY.-.#####`. The read-only `plan_id` is generated as `CAP-<finding_id of the linked finding>-<NN>`, where NN is the number of CAPs already linked to that finding plus one, padded to 2 digits.
- Date checks: `Start Date cannot be after Target Completion Date` (error). If `actual_completion_date` is later than `target_completion_date` the message `Plan completed after target date` is shown and the save continues.
- Progress from milestones: when the plan has milestone rows, `completion_percentage` = completed milestones / total milestones x 100 (a milestone counts when its Status is Completed) and `overall_progress` is set to Not Started (0%), Planning (under 25%), In Progress (under 75%), Review (under 100%) or Completed (100%). After that, a CAP whose `status` is Completed is forced to 100% and one whose `status` is Cancelled to 0%.
- When `status` is Completed and `actual_completion_date` is empty it is set to today on save, and `before_submit` also fills it if empty.
- Status guard: `validate` contains a hard-coded transition table (Draft to Approved or Cancelled; Approved to In Progress, On Hold or Cancelled; In Progress to On Hold, Completed or Cancelled; On Hold to In Progress, Completed or Cancelled; Completed and Cancelled are final) that raises `Invalid status transition from {0} to {1}`. It is skipped when an active Workflow exists for Corrective Action Plan, and the shipped Corrective Action Workflow is active. The previous status it compares against is captured in `before_save`, which runs after `validate`, so on an ordinary save the comparison is not applied.
- Submit: `before_submit` raises `Only completed action plans can be submitted` unless `status` is Completed.
- On update, when `status` is In Progress or Completed, `last_progress_update` is set to today. When `status` is Completed and the linked finding is in Action in Progress, the finding is moved to Pending Verification and saved.
- A draft CAP is created automatically from a finding when the finding moves to Action in Progress and has a responsible person, department and target completion date (see Audit Finding). You can also create one with Create > Corrective Action Plan on the finding.
- Whitelisted method `mkaguzi.findings.doctype.corrective_action_plan.corrective_action_plan.get_plan_summary(finding=None)` returns `{total, by_status, by_priority, avg_completion}` for all CAPs or for the CAPs of one finding.
- Workflow: the Corrective Action Workflow drives `status` (Draft, Approved, In Progress, On Hold, Completed, Cancelled). Completed is a submitted state and Cancelled is a cancelled state.
- Notifications: Mkaguzi - CAP Status Update emails the responsible and accountable persons whenever `status` changes; Mkaguzi - CAP Overdue emails them one day after the target completion date while the CAP is not Completed or Cancelled.
- The Corrective Action Plan web form (`cap-status-update`) lets a logged-in user update status, completion percentage, progress notes, issues, mitigation actions and the actual completion date.
- The CAP Status Letter print format produces a letter to the responsible person with the plan status, action plan, milestone progress and notes.
- An Assignment Rule, `Corrective Action Plan to Responsible Person`, assigns the CAP to `responsible_person` and closes the assignment when `status` is Completed or Cancelled.
- Deleting a CAP first stores a copy in an Audit Archive record.

## Related pages

- [Reference index](README.md)
