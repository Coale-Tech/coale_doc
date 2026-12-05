---
title: Engagement lifecycle
order: 50
---

An [Audit Engagement](../reference/audit-engagement.md) is one audit assignment. This page follows it from a Planning record to an issued report: what to fill in at each stage, who may move it forward, what the system does automatically at each move, and how hours are tracked against the budget.

## Goal

Take an engagement through the Audit Engagement Approval workflow:

Planning, Fieldwork, Reporting, Management Review, Quality Review, Finalized, Issued

with the side states On Hold and Cancelled.

## Prerequisites

- An engagement record. Create it from an approved plan (see [Annual audit plan and calendar](annual-audit-plan-and-calendar.md)) or with **Add Audit Engagement** from the **Audit Engagement** list.
- A required **Audit Universe** entry. See [Audit universe and risk assessment](audit-universe-and-risk-assessment.md).
- Users holding the roles in the table below. See [Roles and permissions](../getting-started/roles-and-permissions.md).

| Role | Audit Engagement permissions |
|---|---|
| Chief Audit Executive, System Manager | Read, write, create, delete, submit, cancel, amend |
| Audit Manager | Read, write, create, submit, cancel, amend |
| Auditor | Read, write, create |
| Quality Reviewer | Read, write |
| Audit Reviewer, Audit Committee Member | Read |

## Part 1: Complete the engagement record

The record is named from the series `IIA-ENG-.YYYY.-.#####` and its **Engagement ID** is `AE-<year>-<nnn>`. The tabs are **Details**, **Scope**, **Planning**, **Team**, **Execution** and **Reporting & QA**.

![Audit Engagement list showing engagements and their status](../images/audit-engagement-01-list.png)

1. On **Details**, set **Engagement Title**, **Audit Type**, **Audit Universe** (all required) and optionally **Risk Assessment Reference**. **Status** starts at `Planning`. **Audit Type** offers Financial, Operational, Compliance, IT, Integrated, Special Investigation, Follow-up, Advisory and the environmental and ESG types (Environmental Compliance, ESG Assessment, Sustainability Review, Carbon Footprint Audit, Biodiversity Impact, Supply Chain Sustainability, Climate Change, Social Responsibility, Governance Review).

   ![Audit Engagement form for Procure-to-Pay controls review FY2026 in Planning status](../images/audit-engagement-02-form.png)

2. On **Scope**, fill **Audit Objectives** and **Audit Scope** (both required). **Scope Exclusions** is optional.

3. On **Planning**, set **Audit Approach** (Risk-Based, Controls-Based, Substantive, Compliance or Combined) and **Period Start** and **Period End** (all required). Optional fields:

| Field | Purpose |
|---|---|
| **Materiality Threshold**, **Sampling Methodology** | Printed on the Audit Engagement Memo only. See the limits below. |
| **Data Periods** | Rows of data periods the auditee supplies. |
| **Planning Start/End**, **Fieldwork Start/End**, **Reporting Start/End** | Planned dates for each stage. The matching actual start is stamped for you (see Background behaviour). |
| **Actual Completion Date**, **Cancellation Date** | Read-only. Set by the system. |
| **On Hold Reason**, **Cancellation Reason** | Free text. Fill them in before the matching transition. |

4. On **Team**, set **Lead Auditor** (required) and add at least one row to **Audit Team** (required). A row has **Team Member**, **Role** (Audit Lead, Senior Auditor, Auditor, Trainee Auditor, IT Specialist, Subject Matter Expert), budgeted and actual hours, and **Status** (Assigned, Active, Completed, Removed). **Process Owner** and **Key Contacts** identify the auditee.

5. On **Execution**, set **Budgeted Hours** and, when you have a program, **Audit Program Reference**. **Working Papers Folder** is a text reference.

6. On **Reporting & QA**, name a **Quality Reviewer** before the engagement reaches Quality Review. The same tab holds **Overall Audit Opinion**, **Opinion Rationale**, **Report Reference**, **Report Issue Date**, **Follow-up Required**, **Follow-up Date**, **Review Date**, **Review Status**, **Review Comments**, **Quality Score** and the **Amendments** table. Amendment types are Scope Change, Timeline Extension, Budget Adjustment, Resource Change, Methodology Change and Other; amendment status is Draft, Approved, Rejected or Implemented. Environmental and ESG audit types show extra fields on this tab.

7. Save. These date checks run on every save:

| Message | Fix |
|---|---|
| `Period end date cannot be before period start date` | Correct **Period Start** or **Period End**. |
| `Planning end date cannot be before planning start date` | Correct the planning dates. |
| `Fieldwork end date cannot be before fieldwork start date` | Correct the fieldwork dates. |
| `Reporting end date cannot be before reporting start date` | Correct the reporting dates. |

**Notes**

- Row-level checks written for the rows of **Audit Team**, **Key Contacts**, **Data Periods** and **Amendments** (for example one lead per team, end date after start date) do not run when the engagement is saved; check these rows yourself.
- **Review Status**, **Quality Score**, **Working Papers Folder**, **Materiality Threshold** and **Sampling Methodology** are reference information only.
- If a team member or the lead auditor has an expired certification, the form shows `{0} has expired certifications: {1}`. Add the certification record to the member's [Auditor Competency Profile](../reference/auditor-competency-profile.md).

## Part 2: Move the engagement through the workflow

Status changes are made with the workflow buttons in the **Actions** menu, not by editing **Status**.

![Actions menu on an Audit Engagement showing the next workflow actions](../images/engagement-lifecycle-01-actions-menu.png)

### States

| State | Document status | Who may edit the form |
|---|---|---|
| Planning | Draft | Audit Manager |
| Fieldwork | Draft | Auditor |
| Reporting | Draft | Auditor |
| Management Review | Draft | Audit Manager |
| Quality Review | Draft | Quality Reviewer |
| Finalized | Draft | Audit Manager |
| Issued | Submitted | Audit Manager |
| On Hold | Draft | Audit Manager |
| Cancelled | Cancelled | Audit Manager |

### Transitions

| From | Action | To | Role that may apply it |
|---|---|---|---|
| Planning | Start Fieldwork | Fieldwork | Audit Manager |
| Fieldwork | Complete Fieldwork | Reporting | Auditor |
| Reporting | Submit for Review | Management Review | Auditor |
| Management Review | Send to Quality Review | Quality Review | Audit Manager |
| Quality Review | Finalize | Finalized | Quality Reviewer |
| Finalized | Issue Report | Issued | Audit Manager |
| Planning | Put on Hold | On Hold | Audit Manager |
| Fieldwork | Put on Hold | On Hold | Audit Manager |
| On Hold | Resume | Planning | Audit Manager |
| Planning | Cancel | Cancelled | Audit Manager |

Steps:

1. Open the engagement and choose the action from the **Actions** menu. The menu lists only the actions your roles allow from the current state.
2. Confirm. The state changes and the form reloads with the new **Status**.
3. For **Issue Report**, the document is also submitted (Document status Submitted). Link an Audit Program in **Audit Program Reference** first. See the notes below.

Points to know:

- **The person who created the engagement is not offered the buttons.** Every transition has self-approval switched off, so the record owner cannot apply them. Another user holding the right role must do it. The Administrator user is not affected.
- There are no Reject or Return actions. A record that needs more work stays in its state and is edited there.
- **On Hold** can be entered only from Planning or Fieldwork, and **Resume** returns only to Planning.
- No field check blocks **Send to Quality Review** when **Quality Reviewer** is empty, but the reviewer is not notified without it (see Background behaviour).
- Status changes also run permission checks in the engagement controller. These apply whether or not the workflow is active:

| Message | When |
|---|---|
| `You don't have permission to cancel this audit engagement` | The user lacks cancel permission and the new status is Cancelled. |
| `You don't have permission to place this engagement on hold` | The user lacks write permission and the new status is On Hold. |
| `You don't have permission to finalize this audit engagement` | The status moves from Quality Review to Finalized and the user lacks the `approve` permission on Audit Engagement. |

> **Unverified:** the app does not ship a Permission Type named `approve`, and no role in the shipped permissions grants it. Check on your site that the Quality Reviewer can apply **Finalize**, and if it is refused with the third message above, check the permission set-up in Role Permissions Manager.

> **Unverified:** the **Cancel** action from Planning moves a Draft document straight to Cancelled. The workflow engine is expected to stop this move with `Illegal Document Status for Cancelled`, and the standard **Cancel** button is hidden. **Put on Hold**, **Resume** and every other transition are not affected.

> **Unverified:** the **Issue Report** action runs the submit handler, which creates an Audit Program named `<engagement title> - Audit Program` when **Audit Program Reference** is empty. An Audit Program needs **Program Objectives** and **Program Procedures**, so that automatic step may be refused. Link a program before **Issue Report**. See [Audit programs and working papers](audit-programs-and-working-papers.md).

If no active workflow exists on your site, the controller applies its own transition table instead and refuses other moves with `Invalid status transition from {0} to {1}`. With the shipped workflow active, that message does not appear.

## Background behaviour

When **Status** changes, the engagement runs these actions without further input:

| What | Detail |
|---|---|
| Date stamps | **Planning Start**, **Fieldwork Start** and **Reporting Start** are set to today when empty and the status matches. **Actual Completion Date** is set at Finalized. **Cancellation Date** is set at Cancelled. |
| Calendar | The matching Audit Calendar entry is moved: Planning to Scheduled, Fieldwork and Reporting to In Progress, Finalized to Completed. See [Annual audit plan and calendar](annual-audit-plan-and-calendar.md). |
| Audit Program | The program in **Audit Program Reference** is re-saved. Audit Program has no status field, so nothing else changes. |
| Timeline | The document timeline gets `Status changed from <strong>old</strong> to <strong>new</strong>`. |
| Quality review email | When the new status is Quality Review and **Quality Reviewer** is filled, the **Mkaguzi - Engagement Quality Review** notification emails the reviewer with the subject `Quality Review Required: {{ doc.engagement_title }}`. |
| Stale check | The engagement is checked against these limits in days: Planning 30, Fieldwork 60, Reporting 30, Management Review 14, Quality Review 14, On Hold 90. When exceeded, `Stale Audit Engagement Alert: {engagement id}` is emailed to the Lead Auditor, or to the owner if no lead is set. |
| Archive on delete | Deleting an engagement writes a snapshot to [Audit Archive](../reference/audit-archive.md). |

**Notes**

- The stale check measures from the last modified date, and the status change saves the record just before the check, so a record that has just changed state is not reported as stale.
- Use the **Mkaguzi - Engagement Status Change** email template from the **Email** dialog when you send a status message by hand.

### Working papers created at Fieldwork

When an engagement enters Fieldwork and has no Working Paper yet, the system creates draft [Working Papers](../reference/working-paper.md) from Audit Test Templates, once per engagement. It selects templates by **Audit Type**:

| Engagement Audit Type | Template Audit Categories |
|---|---|
| Financial | Financial, General |
| IT | Access, General |
| Operational | General, Inventory, Procurement |
| Integrated | Financial, Access, General, Inventory, Procurement, HR |
| Any other type | General |

Each paper gets:

- **WP Reference No** = `<engagement name>-<nn>`
- **WP Title** = template name
- **Prepared By** = the Lead Auditor, or the owner if none
- **Preparation Date** = today
- **WP Type**: Controls Test and Compliance Test become Test of Controls, Substantive Test stays Substantive Test, Risk Assessment stays Risk Assessment, anything else becomes Other
- **Work Performed** = a numbered list of the template's procedures

The message is `{0} draft Working Papers created from Audit Test Templates.` This selection ignores the template's **Is Active** switch. See [Testing and sampling](testing-and-sampling.md).

## Budget and findings fields

| Field | How it is set |
|---|---|
| **Budgeted Hours** | You enter it on the **Execution** tab. |
| **Actual Hours** | Total of non-cancelled [Audit Time Log](../reference/audit-time-log.md) hours for the engagement. See [Time tracking and utilization](time-tracking-and-utilization.md). |
| **Budget Variance** | Actual Hours minus Budgeted Hours. |
| **Budget Variance %** | Variance divided by Budgeted Hours, times 100. |
| **Findings Count** | Count of submitted Audit Findings that name the engagement in **Engagement Reference**. |
| **High Risk Findings Count** | The same count, limited to a risk rating of Critical or High. |

In the sandbox, IIA-ENG-2026-00001 (Procure-to-Pay controls review FY2026) has 140 budgeted hours and 13.5 actual hours. The form shows variance -126.50 and -90.36%, which is `(13.5 - 140) / 140 x 100`.

On a save of the engagement itself, the two variance fields are recalculated only when both **Budgeted Hours** and **Actual Hours** are non-zero. Otherwise both are set to 0. The time log writes them again at the next log change.

The number cards **Pending Reviews** (Management Review or Quality Review), **Total Audit Engagements**, **Average Engagement Cycle Time** and **Budget Variance Average** summarise this data. The **Audit Execution** workspace groups the related lists. See [Number cards and charts](../administration/number-cards-and-charts.md).

The **Audit Engagement Memo** print format prints the engagement. The **Audit Information Request** web form (route `/audit-data-request`) lets editors update **Data Periods** and **Notes**. See [Web forms and print formats](../administration/web-forms-and-print-formats.md).

> **Unverified:** how an auditee user is given access to the Audit Information Request web form. Confirm the web form settings on your site.

## How to verify

1. Open the engagement after each action. **Status** shows the new state and the timeline shows the `Status changed from ... to ...` entry.
2. After Start Fieldwork, check that **Fieldwork Start** has today's date and that the **Working Paper** list shows drafts named after the templates.
3. After Send to Quality Review, the Quality Reviewer receives the `Quality Review Required: ...` email.
4. After Finalize, **Actual Completion Date** is filled and the matching calendar entry shows **Completed**.
5. After Issue Report, **Status** shows `Issued` and the document is read-only.

## Common errors

| Message | Cause and fix |
|---|---|
| The workflow button is missing | You are the record owner, or you lack the role for the state. Ask another user with the role in the transition table. |
| `You don't have permission to finalize this audit engagement` | See the Unverified note under Part 2. |
| `You don't have permission to place this engagement on hold` | You need write permission on Audit Engagement. |
| `You don't have permission to cancel this audit engagement` | You need cancel permission on Audit Engagement. |
| `Cannot create Working Paper for engagement in '{0}' status` | A Working Paper cannot be created while the engagement is Cancelled or On Hold. Resume the engagement first. |
| `Actual end date is required when status is Completed` | Raised by a linked Audit Calendar entry that the engagement tries to move to Completed at Finalize. Fill **Actual End Date** on the calendar entry, then retry. |

## Related pages

- [Annual audit plan and calendar](annual-audit-plan-and-calendar.md)
- [Audit programs and working papers](audit-programs-and-working-papers.md)
- [Time tracking and utilization](time-tracking-and-utilization.md)
- [Testing and sampling](testing-and-sampling.md)
- [Findings and corrective actions](findings-and-corrective-actions.md)
- [Audit reports and board reporting](audit-reports-and-board-reporting.md)
- [Follow-up and closure](follow-up-and-closure.md)
- [Notifications and emails](../administration/notifications-and-emails.md)
