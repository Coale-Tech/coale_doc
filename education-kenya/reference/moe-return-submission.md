---
title: MoE Return Submission
order: 175
---

A **MoE Return Submission** is one filing of a statutory return for one reporting period, for example the enrolment return for Term 3 2026. It follows the return from draft to acknowledgement: the due date, the status, when and how it was sent, the NEMIS reference and the Ministry's acknowledgement. It is always created against a [MoE Return Template](moe-return-template.md). The process is described in [MoE returns](../workflows/moe-returns.md).

![Acknowledged MoE Return Submission with the submission details](../images/moe-return-submission-01-acknowledged.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| MoE Return Template | `template` | Link → [MoE Return Template](moe-return-template.md) | Yes | The return being filed. Part of the record name. Shown in the list. |
| Template Name | `template_name` | Data | | Read-only. Copied from the template when the submission is saved. |
| Return Type | `return_type` | Data | | Read-only. Copied from the template when the submission is saved. |
| Reporting Period | `reporting_period` | Data | Yes | Free text such as `Term 1 2026` or `January 2026`. Part of the record name. Shown in the list. |
| Due Date | `due_date` | Date | | The date the return is due. The deadline reminders read it. |
| Status | `submission_status` | Select | Yes | `Draft`, `Validating`, `Ready for Review`, `Submitted`, `Acknowledged`, `Rejected` or `Overdue`. Shown in the list. |
| Submission Date | `submission_date` | Date | | Submission Details section. When the return was sent. |
| Submitted By | `submitted_by` | Link → User | | Who sent it. |
| Submission Method | `submission_method` | Select | | `NEMIS Portal`, `Email`, `Physical Delivery`, `API Upload` or `County Office`. |
| Generated Report File | `generated_report` | Attach | | The prepared return that was sent. |
| MoE Acknowledgement | `acknowledgement` | Attach | | The Ministry's receipt or acknowledgement. |
| NEMIS Reference Number | `nemis_reference_number` | Data | | The reference issued by NEMIS or the receiving office. |
| Validation Status | `data_validation_status` | Select | | Data Validation section. `Not Validated`, `Valid`, `Has Warnings` or `Has Errors`. Read-only. |
| Validation Messages | `validation_errors` | Text | | Read-only. |
| Internal Notes | `internal_notes` | Text Editor | | Notes for the school's own staff. |

**Validation Status** and **Validation Messages** are read-only and Frappe shows a read-only field only once it holds a value, so the Data Validation section does not appear on a new submission. The app does not fill them in.

![Draft MoE Return Submission](../images/moe-return-submission-02-draft.png)

![MoE Return Submission list showing every status](../images/moe-returns-02-submissions-list.png)

## Naming

- Name: `MOE-{template}-{reporting_period}-{#####}`, for example `MOE-EMIS-003-Term 2 2026-00044`. The number is a running series, so two submissions for the same period get different names. Not submittable; track changes is on. No child tables.

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | report, export, print, email, share |
| MoE Reporter | Yes | Yes | Yes | Yes | report, export, print, email, share |
| Academic Admin | Yes | Yes | Yes | | report, export, print, email, share |
| Head Teacher | Yes | | | | |

A record-level rule (`has_moe_permission` in `permissions.py`) also applies: **System Manager**, **Head Teacher** and **MoE Reporter** pass it, and so does the role `Kenya System Administrator` if you create it. **Head Teacher** therefore reads individual submissions but cannot change them. **Academic Admin** is listed in the table and works from the list; for day-to-day filing give the user the **MoE Reporter** role. Roles are explained on [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- **On save**, when **MoE Return Template** is set and **Template Name** is empty, the **Template Name** and **Return Type** are copied from the template. Nothing else is checked: the dates, the status and the submission details are accepted as entered, and the status can be set to any value. There is no required order, so move a return forward by editing **Status** as you progress: `Draft` while you collect the data, `Validating` while it is checked, `Ready for Review` when it can go to the Head Teacher, `Submitted` once sent, then `Acknowledged` or `Rejected` when the Ministry replies. Fill in **Submission Date**, **Submitted By**, **Submission Method** and, on acknowledgement, **NEMIS Reference Number** and **MoE Acknowledgement** yourself.
- **Daily deadline check** ([scheduled jobs](../administration/scheduled-jobs.md#moe-deadline-check)). For submissions in `Draft`, `Validating` or `Ready for Review` that have a **Due Date**, once today is on or after *Due Date − the template's Reminder Days Before Due*, the job publishes a realtime event `moe_deadline_reminder` (carrying the submission, template name and due date) to every user holding the template's **Responsible Role**, and sets the status to `Overdue` if the due date has passed. The event is not stored as a notification and the app shows nothing for it on screen, so check due dates in the list: filter **Status** to the open statuses and sort by **Due Date**. A submission with no **Due Date** is not examined; set one when you create the submission. A submission already in `Submitted`, `Acknowledged` or `Rejected` is never changed by the job.
- **Monthly enrolment draft.** On the first of each month the job `auto_generate_monthly_enrolment_return` looks for a submission of `EMIS-001` whose **Reporting Period** is the current month and year (for example `December 2026`). If there is none it creates a `Draft` submission with that period. It does not set a **Due Date**; open the draft and enter one so the deadline check can follow it, as the sample draft `MOE-EMIS-001-November 2026-00026` still needs. The job does nothing if the `EMIS-001` template has been removed.

## Related pages

- [MoE returns](../workflows/moe-returns.md)
- [MoE Return Template](moe-return-template.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
