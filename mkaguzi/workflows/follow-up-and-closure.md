---
title: Follow-up and closure
order: 100
---

This page covers what happens after management has responded to a finding: scheduling follow-up, tracking it with a [Follow-up Tracker](../reference/follow-up-tracker.md), verifying that the corrective action worked, closing the [Audit Finding](../reference/audit-finding.md), flagging repeat findings, and the overdue emails and the weekly digest that keep open items visible. The finding itself and its [Corrective Action Plan](../reference/corrective-action-plan.md) are on [Findings and corrective actions](findings-and-corrective-actions.md).

## Goal

By the end of this procedure you have:

- a follow-up schedule on the finding and, where the work needs ongoing monitoring, a Follow-up Tracker with dated activities;
- a recorded verification (method, date, verifier, result, evidence);
- a finding that is Closed with a closure reason, or deliberately Accepted as Risk or overridden;
- repeat findings flagged;
- the weekly digest reaching the audit managers.

## Prerequisites

- The finding has a management response and, normally, a Corrective Action Plan that is Completed (the finding is then in Pending Verification). See [Findings and corrective actions](findings-and-corrective-actions.md).
- Your role. The finding permissions are in the table; the full matrix is in [Roles and permissions](../getting-started/roles-and-permissions.md).

| Task | Roles |
|---|---|
| Edit the follow-up, verification and closure fields on the finding | Chief Audit Executive, Audit Manager, Auditor, System Manager (writers); the workflow states set who may edit at each point |
| Apply **Verify and Close**, **Return for Rework**, **Accept as Risk**, **Management Override** | Audit Manager |
| Create and edit Follow-up Trackers | Chief Audit Executive, Audit Manager, Auditor, System Manager (the Chief Audit Executive and System Manager can also delete) |
| Read Follow-up Trackers | Audit Reviewer, Audit Committee Member, Management |
| Receive the weekly digest | Enabled users with the Audit Manager or Chief Audit Executive role |

## Part 1: Set the follow-up on the finding

### 1. Open the follow-up section

Open the finding and go to the **Response** tab. The follow-up block sits under the management response.

| Field | Notes |
|---|---|
| Follow-up Required | Default on. |
| Follow-up Frequency | Monthly, Quarterly, Semi-Annual, Annual, One-time. |
| Next Follow-up Date | Calculated on every save (see below). |
| Follow-up History | Table of follow-up activities (step 3 below). |
| Overdue Days, Escalation Required | Read-only; calculated on save (see [Findings and corrective actions](findings-and-corrective-actions.md#part-3-overdue-and-escalation)). |
| Escalation Level | Manager, CAE, Audit Committee, Board; set with the overdue calculation. |

### 2. Know how Next Follow-up Date is calculated

On every save of the finding, when **Follow-up Required** is ticked and a frequency is chosen, the system takes the **Response Date** (or, when that is empty, the creation date of the finding, or the date of the save when the finding is new) and adds 30 days for Monthly, 90 for Quarterly, 180 for Semi-Annual or 365 for Annual. **One-time** sets nothing.

**Notes.** The date is anchored on the response date; recording an activity does not move it. The overdue emails use the Target Completion Date, so send reminders for this date yourself.

### 3. Record an activity on the finding

In **Follow-up History**, choose **Add Row**. The row type is **Finding Follow-up Activity**.

| Field | Required | Notes |
|---|---|---|
| Follow-up Date | Yes | |
| Follow-up Type | Yes | Status Check, Progress Review, Implementation Verification, Effectiveness Assessment, Closure Review. |
| Follow-up By | Yes | User. |
| Findings/Observations | No | |
| Actions Taken | No | |
| Next Follow-up Date | No | |
| Status | Yes | Open, In Progress, Completed, Overdue. |

**Notes.** The row-level checks written for this table (setting Status to Overdue when the row's Next Follow-up Date has passed, a reminder to document observations on a Completed row, and defaulting Follow-up By) do not run when the finding is saved. Set Status and Follow-up By yourself.

## Part 2: Track follow-up with a Follow-up Tracker

Use a tracker when the follow-up needs its own owner, schedule, assessment and closure, separate from the finding form. Open **Internal Audit** > **Findings** > **Follow-up Tracker** > **Add Follow-up Tracker**.

![Follow-up Tracker list](../images/follow-up-tracker-01-list.png)

### 1. Fill the header

| Field | Required | Notes |
|---|---|---|
| Series | Yes | `IIA-FUT-.YYYY.-.####`. |
| Tracker ID | No | Read-only. `FUT-<finding ID>-<NN>` where `NN` is the number of trackers already linked to the finding plus one. |
| Audit Finding | Yes | Link. |
| Finding Title | No | Read-only; copied from the finding on save when empty. |
| Status | Yes | Active, Completed, On Hold, Cancelled. |
| Follow-up Type | Yes | Corrective Action Monitoring, Preventive Measure Verification, Process Improvement Tracking, Risk Mitigation Assessment, Compliance Verification. |
| Start Date | Yes | |
| Frequency | Yes | Monthly, Quarterly, Semi-Annual, Annual, One-time, As Needed. |
| Next Due Date | No | Calculated, see below. |

### 2. Fill the Details tab

**Follow-up Objective** (required), **Success Criteria**, **Responsible Person** (User, required) and **Responsible Department** (required).

### 3. Record progress on the History & Progress tab

| Field | Notes |
|---|---|
| Follow-up Activities | Table of Finding Follow-up Activity rows (the same columns as in Part 1). |
| Last Follow-up Date, Last Follow-up By, Last Findings | Read-only roll-up from the activity with the latest Follow-up Date, refreshed on save. |
| Next Steps | Text. |
| Current Status | On Track, Behind Schedule, At Risk, Off Track, Completed Successfully. |
| Progress Rating (1-5), Effectiveness Rating (1-5) | Star ratings. |
| Issues Identified, Recommendations | Text. |

**Next Due Date** is recalculated on every save. The base date is **Last Follow-up Date** when there is one, otherwise **Start Date**; the tracker adds 1 month (Monthly), 3 (Quarterly), 6 (Semi-Annual) or 12 (Annual). For **One-time** and **As Needed** the date is left as you entered it.

### 4. Escalate when needed

On the **Escalation** tab tick **Escalation Required**, choose **Escalation Level** (Manager, Senior Management, Audit Committee, Board) and fill **Escalation Reason** and **Escalation Date**. These are manual fields: no process escalates a tracker for you.

### 5. Close the tracker

On the **Closure** tab tick **Closure Criteria Met**. When the Closure Date is empty it is set to today on save. Fill **Closed By**, **Closure Reason** (Successfully Completed, No Longer Required, Alternative Solution Implemented, Management Decision), **Final Assessment**, **Attachments** and **Notes**, then set **Status** to Completed.

A tracker cannot be set to Completed unless Closure Criteria Met is ticked: `Cannot mark as completed without meeting closure criteria`.

### 6. What a Completed tracker does to the finding

When a tracker is saved with Status Completed, the system checks the linked finding. If the finding has **Follow-up Required** ticked and its status is **Pending Verification**, and every tracker linked to the finding is Completed, the system sets the finding's status to **Closed** and saves it.

> **Unverified:** how this automatic close interacts with the Audit Finding Closure workflow, under which Closed is a submitted state that is normally reached through **Verify and Close** by an Audit Manager. The closure date, verification and approval fields on the finding are not filled by this step. Test on your site before you rely on a tracker to close findings; the safe route is the workflow action in Part 4.

**Notes.** The tracker has no form buttons and no workflow. Its Next Due Date is independent of the finding's Next Follow-up Date; review it from the list, since nothing is sent when it passes. Two helper methods exist for integrations, `mkaguzi.findings.doctype.follow_up_tracker.follow_up_tracker.get_overdue_trackers` (active trackers whose Next Due Date is before today) and `...get_tracker_summary` (counts by status, type and current status, plus the number overdue); there is no screen for them.

## Part 3: Verify the corrective action

### 1. Record the verification

Open the finding, then the **Verification** tab.

| Field | Notes |
|---|---|
| Verification Required | Default on. |
| Verification Date | Date you tested the fix. |
| Verified By | User. |
| Verification Method | Document Review, Re-testing, Observation, Interview, Data Analysis. |
| Verification Results | Text. |
| Verification Status | Pending, Verified-Closed, Verified-Partially Implemented, Not Implemented. |
| Verification Evidence | Attachment. |

The same Verification block exists on the Corrective Action Plan (Verification Required, Verification Method with the extra option Audit Testing, Verification Date, Verified By, Verification Results); the plan and the finding keep their own copies.

### 2. Decide the outcome

- Verified and effective: apply **Verify and Close** (Audit Manager) from Pending Verification.
- Not yet effective: apply **Return for Rework** (Audit Manager). The finding goes back to Action in Progress. Set **Verification Status** to Verified-Partially Implemented or Not Implemented first so the record shows why.

**Notes.** Verification Required, Verification Status and Verification Date are for your own records: **Verify and Close** is available whether or not they are filled. The Corrective Action Plan's verification and approval fields work the same way.

## Part 4: Close the finding

### 1. Fill the closure fields

Open the **Closure & History** tab, **Closure Information**.

| Field | Notes |
|---|---|
| Closure Date | Set to today on submit when empty. |
| Closed By | Set to the submitting user on submit when empty. |
| Closure Reason | Fully Implemented, Accepted as Risk, No Longer Applicable, Management Override. |
| Closure Notes | Text. |
| Approval Required for Closure, Closure Approved By, Closure Approval Date | Recorded as entered; no check or workflow step uses them. |

The same tab holds the reporting flags (**Include in Report**, **Reported to Management**, **Reported to Audit Committee**, **Reported to Board**, **Report Reference**), **Related Findings**, the repeat fields in Part 5, **Attachments** and **Notes**.

**Notes.** The reporting flags on the finding are records for your own use; no print format depends on them. Which findings print in an audit report is controlled by the **Include in Report** column on the report's own Detailed Findings table; see [Audit reports and board reporting](audit-reports-and-board-reporting.md).

### 2. Apply the closing action

From the **Actions** menu choose one of:

| Action | From status | Result status | Use when |
|---|---|---|---|
| Verify and Close | Pending Verification | Closed | The action is implemented and verified. |
| Accept as Risk | Open | Accepted as Risk | Management accepts the risk without action. |
| Management Override | Action in Progress | Management Override | Management overrides the finding. |

Closed, Accepted as Risk and Management Override are submitted states. On submit the system fills Closure Date and Closed By if they are empty.

After the finding is Closed or Accepted as Risk it no longer counts in the **Open Findings** number card (which counts only Open and Action in Progress) and it leaves the digest in Part 6. A Management Override finding stays in the digest, which excludes only Closed and Accepted as Risk. Deleting a finding archives a copy to the [Audit Archive](../reference/audit-archive.md); see [Audit trail and integrity](audit-trail-and-integrity.md).

> **Unverified:** **Accept as Risk** and **Management Override** may raise `Only closed findings can be submitted`; see [Findings and corrective actions](findings-and-corrective-actions.md#part-5-move-the-finding-through-the-workflow).

### 3. Check the dates

- `Verification Date cannot be before Closure Date` blocks the save when the Verification Date is earlier than the Closure Date. When you fill both dates, enter a Verification Date on or after the Closure Date.
- `Finding closed after target completion date` is information only. The save continues.

## Part 5: Flag repeat findings

On the **Closure & History** tab, under the repeat fields, tick **Repeat Finding** when the same issue was reported before. Then fill **Previous Finding Reference** (link to the earlier finding), **Previous Finding Date** and **Repeat Count**.

- These four fields are filled by you; the system does not detect repeats.
- The **Audit Finding Sheet** print format shows a REPEAT FINDING banner with the previous reference and repeat count when the box is ticked.
- The Number Card **Repeat Findings Rate** (method `mkaguzi.api.audit_kpis.repeat_findings_rate`) is the number of findings with Repeat Finding ticked divided by all findings times 100, to two decimals.

## Part 6: Overdue emails and the weekly digest

### Overdue emails

Two notifications chase late work (details in [Findings and corrective actions](findings-and-corrective-actions.md#notifications)):

- **Mkaguzi - Finding Overdue**, one day after the Target Completion Date, for findings in Open, Action in Progress or Pending Verification. Sent to the Responsible Person. Subject `OVERDUE: Audit Finding <name> — Action Required`.
- **Mkaguzi - CAP Overdue**, one day after the plan's Target Completion Date, for plans not Completed or Cancelled. Sent to the Responsible Person and the Accountable Person. Subject `OVERDUE: Corrective Action Plan <name> — <title>`.

They run through Frappe's daily notification processing, so they need the scheduler enabled on the site ([Scheduled jobs](../administration/scheduled-jobs.md)) and an outgoing email account ([Notifications and emails](../administration/notifications-and-emails.md)).

### Weekly digest

The job `mkaguzi.api.email_digest.send_weekly_digest` runs on the cron schedule `0 7 * * 1` (Mondays at 07:00 server time). It sends one HTML email to each enabled user who holds the **Audit Manager** or **Chief Audit Executive** role. Every recipient gets the same content.

- Subject: `Audit Digest — Week of <MMM dd>`.
- Headline: the number of open findings whose **Severity** is Critical or High, labelled "Critical & High Findings Open". Open here means the status is not Closed or Accepted as Risk, so Management Override findings are still counted.
- Sections:

| Section | Content | Rows shown |
|---|---|---|
| New Findings This Week | Findings created in the last 7 days | up to 20 |
| Overdue Findings | Target Completion Date before today and status not Closed or Accepted as Risk | up to 20 |
| Upcoming (Next 14 Days) | Findings with a target date in the next 14 days | up to 15 |
| Overdue Corrective Actions | Plans not Completed or Cancelled with a target date before today | up to 20 |

- Each row links to the record in the desk; the footer links to the Internal Audit workspace.
- A recipient gets no email when all four sections are empty. The headline count of Critical and High findings on its own does not trigger a send.
- Overdue Days in the tables is the value stored at the last save of each finding.

## How to verify it worked

1. On a finding in Pending Verification, fill the **Verification** tab and apply **Verify and Close** as an Audit Manager who did not create the finding. The status becomes Closed, Closure Date is today, Closed By is the Audit Manager, and the finding no longer counts in **Open Findings**.
2. On a finding with Follow-up Frequency Quarterly and a Response Date, save and read **Next Follow-up Date**: it is 90 days after the Response Date.
3. On a tracker with Frequency Monthly and Start Date 2026-03-31, save: **Next Due Date** is 2026-04-30.
4. Open **Scheduled Job Type** and confirm the weekly digest job is listed and enabled. After the next Monday 07:00 run, check the **Email Queue** for the subject `Audit Digest — Week of <date>`.

## Common errors

| Message | Cause and fix |
|---|---|
| `Cannot mark as completed without meeting closure criteria` | Tracker Status is Completed while Closure Criteria Met is not ticked. Tick it on the **Closure** tab. |
| `Verification Date cannot be before Closure Date` | The two dates on the finding are in the wrong order. Correct the Verification Date. |
| `Only closed findings can be submitted` | A submit was attempted with a status other than Closed. Use **Verify and Close**. |
| `Target Completion Date cannot be before Response Date` | Correct the dates on the finding. |
| No digest email arrives | The recipient is disabled, does not hold Audit Manager or Chief Audit Executive, all four sections were empty, or the scheduler or email account is not configured. |
| No **Verify and Close** action is shown | The finding is not in Pending Verification, you do not hold Audit Manager, or you created the finding (self approval is off). |

## Related pages

- [Findings and corrective actions](findings-and-corrective-actions.md)
- [Audit reports and board reporting](audit-reports-and-board-reporting.md)
- [Audit trail and integrity](audit-trail-and-integrity.md)
- [Number cards and charts](../administration/number-cards-and-charts.md)
- [Follow-up Tracker](../reference/follow-up-tracker.md), [Audit Finding](../reference/audit-finding.md)
