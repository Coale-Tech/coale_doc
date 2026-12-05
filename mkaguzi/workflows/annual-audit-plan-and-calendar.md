---
title: Annual audit plan and calendar
order: 40
---

This page covers the three records that set the direction and timing of internal audit work: the [Audit Charter](../reference/audit-charter.md), which states the mandate of the function; the [Annual Audit Plan](../reference/annual-audit-plan.md), which lists the audits planned for a year, the auditors available and the days each needs; and the [Audit Calendar](../reference/audit-calendar.md), which schedules each audit on the timeline. It also covers how an approved plan turns into draft engagements.

## Goal

By the end of this workflow you have:

- an Active Audit Charter that approves the internal audit mandate;
- an Annual Audit Plan in Approved status, with planned audits, resources and a utilization figure;
- one draft [Audit Engagement](../reference/audit-engagement.md) for each planned audit that has a lead auditor;
- Audit Calendar entries that track planned and actual dates and warn of auditor clashes.

## Prerequisites

- At least one [Audit Universe](../reference/audit-universe.md) entry for each audit you plan. See [Audit universe and risk assessment](audit-universe-and-risk-assessment.md).
- Users with the audit roles described in [Roles and permissions](../getting-started/roles-and-permissions.md). The roles that matter on this page are:

| Role | Charter, Plan, Calendar |
|---|---|
| Chief Audit Executive | Read, write, create, delete |
| System Manager | Read, write, create, delete |
| Audit Manager | Read, write, create |
| Auditor, Audit Reviewer, Audit Committee Member | Read |

- Optional but recommended: an [Auditor Competency Profile](../reference/auditor-competency-profile.md) for each auditor you add as a resource (see [Time tracking and utilization](time-tracking-and-utilization.md)).

## Part 1: Approve the Audit Charter

1. Open the **Internal Audit** workspace and choose **Audit Charter**, or type `Audit Charter` in the search bar. Select **Add Audit Charter**.

   ![Audit Charter list showing existing charters](../images/audit-charter-01-list.png)

2. On the first tab, set **Effective Date** (required). Leave **Version** at `1.0` for a first charter. The format must be `X.Y`.
3. Open the **Charter Content** tab and fill the four required fields: **Purpose Statement**, **Authority Definition**, **Responsibility Definition** and **Reporting Structure**.
4. Open the **Key Personnel** tab and set **Chief Audit Executive** (required). **CAE Title**, **Audit Committee Chair** and **Review Schedule** are optional.
5. Save. The charter gets a name from the series `IIA-CHR-.YYYY.-` (for example `IIA-CHR-2026-00001`) and starts as Draft.
6. To approve it, set **Approval Status** to `Approved` and save. **Approved By** and **Approval Date** record the approval; if **Approval Date** is empty it is set to today.

![Audit Charter form for an Active charter, version 1.0](../images/audit-charter-02-form.png)

| Field | Options or default |
|---|---|
| **Status** | Draft, Active, Expired, Superseded |
| **Approval Status** | Pending, Approved, Rejected |
| **Version** | Default `1.0`; format `X.Y` |
| **Review Schedule** | Set to `Annually` on save when it is empty and an **Effective Date** exists |
| **IIA Compliant** | Ticked by default |

### What the system does for you

- Saving with **Approval Status** `Approved` on a Draft charter makes it **Active**.
- When a charter becomes Active and another Active charter exists, the earlier one is marked **Superseded**. The form shows `Warning: There is already an active Audit Charter. Previous charter will be marked as Superseded.`
- An **Effective Date** in the past does not block saving; the form shows `Warning: Effective Date is in the past`.

**Notes**

- Amend a charter (new minor version, new Draft, old charter Superseded) with the `amend_charter` API method; the form has no amend button. **Amendment Reason** is a read-only field that the method leaves empty. See [API reference](../developer/api-reference.md).
- Charter approval is a field, not a workflow: a user with write access sets **Approval Status** directly.

## Part 2: Build the Annual Audit Plan

1. Open **Annual Audit Plan** from the **Internal Audit** workspace and select **Add Annual Audit Plan**.

   ![Annual Audit Plan list](../images/annual-audit-plan-01-list.png)

2. On the **Plan Overview** tab, set **Plan Year** (required) and **Plan Period** (`Annual`, `Semi-Annual` or `Quarterly`). Fill **Plan Objectives**, **Scope and Coverage** and **Key Assumptions** as needed.
3. Set **Prepared By** and **Prepared Date**. Both are required.
4. On the **Planned Audits** tab, add a row for each audit. These fields are required in each row:

| Field | Notes |
|---|---|
| **Audit Universe** | The entity to audit. Each universe entry may appear only once per plan. |
| **Audit Type** | Financial, Operational, Compliance, IT, Integrated, Special Investigation, Follow-up |
| **Priority** | Critical, High, Medium, Low |
| **Planned Start Date**, **Planned End Date** | Must fall within the plan year |
| **Planned Days** | Enter the value directly |
| **Lead Auditor** | Needed to create an engagement later |

   Optional row fields are **Team Members**, **Objectives**, **Scope**, **Risk Assessment Reference** and **Budget Allocated**.

5. On the **Resources & Budget** tab, add a row for each available auditor: **Auditor**, **Role** (Lead Auditor, Senior Auditor, Auditor, Trainee, Specialist) and **Available Days** (required). **Allocated Days**, **Utilization %** and **Competency Profile** are read-only.
6. Save. The plan gets its name from the series `IIA-AAP-.YYYY.-` and a **Plan ID** of the form `AAP-<year>-<ANN|SEM|QTR>-<nnn>`.

![Annual Audit Plan form, Details tab](../images/annual-audit-plan-02-form.png)

### Totals and warnings on save

- **Total Available Days** and **Total Planned Days** are totalled from the resource and planned-audit rows, and **Utilization Percentage** is derived from them.
- If planned days exceed available days the form shows `Warning: Planned audit days exceed available resource days by {0}%`. The plan still saves.
- If a resource auditor has an expired certification the form shows `{0} has expired certifications: {1}`. The warning names the auditor and the certifications.

### Approve the plan

The Annual Audit Plan has no workflow. You change **Status** directly. The values are Draft, Submitted for Approval, Approved, Rejected, Active and Completed.

1. Set **Status** to `Submitted for Approval`. **Prepared By** must be filled.
2. For `Approved` or `Rejected`, set **Approved By**. **Approved Date** is set to today if empty.
3. Save.

**Notes**

- The plan is not a submittable document; create calendar entries yourself (Part 4).
- **Risk-Based Prioritization**, the budget rows, **Contingency Plan** and **Monitoring and Reporting** are reference information only.
- **Allocated Days** is read-only and is filled by import, so **Utilization %** in the resource rows shows a value when you import **Allocated Days**.
- **Team Members** and **Budget Allocated** on a planned-audit row are informational.
- Check the dates on each row yourself against the plan year; the row message `Planned end date cannot be before planned start date` does not appear when the plan is saved.

### Errors when saving a plan

| Message | Cause and fix |
|---|---|
| `Plan year cannot be in the past` | **Plan Year** is earlier than the current year. This is checked on every save, so an old plan cannot be edited. |
| `Duplicate audit universe '{0}' in planned audits` | The same universe appears in two rows. Remove one. |
| `Planned start date for '{0}' is outside the plan year` | Move the date into the plan year. A matching message exists for the end date. |
| `Approved By is required when status is {0}` | Fill **Approved By** for `Approved` or `Rejected`. |
| `Prepared By is required before submitting for approval` | Fill **Prepared By** before setting `Submitted for Approval`. |

## Part 3: Create engagements from the plan

1. Set the plan **Status** to `Approved` and save.
2. Choose **Actions > Create Engagements**. The button appears only on a saved plan with **Status** `Approved`.
3. Confirm `Create Draft Audit Engagements (status Planning) from the planned audits?`.
4. The system reports `Created {0} Draft engagement(s)`. Rows without a **Lead Auditor** are skipped and listed as `. Skipped {0} with no lead auditor: <universes>`.

Each created engagement is an [Audit Engagement](../reference/audit-engagement.md) with these values:

| Field | Value |
|---|---|
| **Engagement Title** | `<universe> - <year>` |
| **Audit Type**, **Audit Objectives**, **Audit Scope** | From the planned-audit row. Empty objectives and scope become `To be defined during planning.` |
| **Audit Approach** | `Risk-Based` |
| **Period Start**, **Period End** | The planned start and end dates |
| **Status** | `Planning` |
| **Planned Audit Reference** | The plan name |
| **Audit Team** | One row: the lead auditor, role `Audit Lead`, **Is Lead** ticked |

The lead auditor receives the email `New Draft Audit Engagement: {title}`.

You can run **Create Engagements** again after adding rows. Rows whose universe already has an engagement with the same **Planned Audit Reference** are skipped.

| Message | Cause and fix |
|---|---|
| `Engagements can only be created from an Approved plan` | Set **Status** to `Approved` and save. |
| `This plan has no planned audits to create engagements from` | Add at least one row on **Planned Audits**. |

Continue with [Engagement lifecycle](engagement-lifecycle.md).

## Part 4: Schedule audits on the Audit Calendar

Audit Calendar entries are created by hand. Each entry schedules one audit of one Audit Universe entry.

1. Open **Audit Calendar** from the **Internal Audit** workspace and select **Add Audit Calendar**.

   ![Audit Calendar list](../images/audit-calendar-01-list.png)

2. Fill the required fields on the **Details** tab: **Audit Universe**, **Audit Type**, **Status**, **Planned Start Date** and **Planned End Date**. Optionally set **Annual Audit Plan** to tie the entry to a plan.
3. Fill **Lead Auditor** and **Estimated Days** (both required), and optionally **Team Members**.
4. Save. The entry is named from `IIA-CAL-.YYYY.-.####` and gets a **Calendar ID** of the form `AC-<year>-<3 letters>-<nnn>`.

![Audit Calendar form, Details tab, status Scheduled](../images/audit-calendar-02-form.png)

The other tabs hold:

| Tab | Fields |
|---|---|
| **Audit Details** | **Objectives**, **Scope**, **Key Risks** |
| **Execution** | **Conflicts Identified**, **Conflict Resolution**, **Rescheduled Date**, **Progress Percentage**, **Milestones**, **Next Milestone**, **Budget Utilized**, **Issues Encountered**, **Lessons Learned** |
| **Completion** | **Completion Status**, **Final Report Date**, **Audit Findings Summary**, **Notes**, **Attachments** |

### Status changes

Change **Status** and save. Only these moves are accepted:

| From | To |
|---|---|
| Planned | Scheduled, Cancelled |
| Scheduled | In Progress, On Hold, Cancelled, Rescheduled |
| In Progress | On Hold, Completed, Rescheduled |
| On Hold | In Progress, Scheduled, Cancelled |
| Rescheduled | Scheduled, In Progress, Cancelled |
| Completed, Cancelled | None |

### What the system does for you

- **Progress Percentage** is 100 when **Status** is `Completed`. For `In Progress` it is the days elapsed since **Actual Start Date** over the planned length, up to 100. It is 0 for `Planned` and `Scheduled`.
- When the entry moves to `In Progress`, the linked Audit Universe entry gets **Last Audit Date** = the actual start date. At `Completed` it gets **Last Audit Date** = the actual end date and **Last Audit Reference** = this calendar entry.
- When the lead auditor or a team member is booked on another entry with overlapping dates, the system writes `Resource conflicts with: <id> (<universe>), ...` to **Conflicts Identified** and shows the orange message `Resource conflicts detected. Please review and resolve.` The entry still saves.
- The engagement workflow moves the matching entry for you (same **Annual Audit Plan** as the engagement's **Planned Audit Reference**, same **Audit Universe**): Planning sets `Scheduled`, Fieldwork or Reporting sets `In Progress`, and Finalized sets `Completed`. Set **Actual End Date** first, or the move to `Completed` is refused with the message below.

> **Unverified:** the automatic update uses the same status table as a manual change. An entry that is not in a status that allows the move (for example `Scheduled` when the engagement is Finalized) is expected to stop the engagement save with `Invalid status transition from {0} to {1}`. Move calendar entries along as the engagement progresses.

**Notes**

- Enter **Progress Percentage** on the calendar entry; milestone rows do not feed it.
- **Rescheduled Date** is reference information only.

### Errors

| Message | Fix |
|---|---|
| `Invalid status transition from {0} to {1}` | Follow the table above. |
| `Planned end date cannot be before planned start date` | Correct the dates. |
| `Actual end date cannot be before actual start date` | Correct the dates. |
| `Actual end date is required when status is Completed` | Fill **Actual End Date** before setting `Completed`. |
| `Resource conflicts detected. Please review and resolve.` | A notice, not an error. Read **Conflicts Identified**, then move the dates or change the team. |

## Reports and cards

- The [Plan vs execution variance](../reports/plan-vs-execution-variance.md) report compares each plan row with its engagement. A plan row matches an engagement by **Planned Audit Reference**, and otherwise by **Audit Universe**. The status shown is Executed, In Progress, Cancelled, Delayed, Planned or Unplanned.
- The number cards **Plan Executed Rate**, **Unplanned Audits** and **Audit Plan Completion Rate** read the same data. See [Number cards and charts](../administration/number-cards-and-charts.md).
- `get_plan_summary`, `get_resource_utilization`, `get_calendar_conflicts` and `get_auditor_schedule` are available as API methods. See [API reference](../developer/api-reference.md).

## How to verify

1. Open the saved plan. **Total Available Days**, **Total Planned Days** and **Utilization Percentage** show values.
2. After **Create Engagements**, open the **Audit Engagement** list. Each created engagement has **Status** `Planning` and the plan name in **Planned Audit Reference**. See [Engagement lifecycle](engagement-lifecycle.md).
3. Open the **Audit Charter** list. Exactly one charter has **Status** `Active`.
4. Open a calendar entry and set it to `In Progress`. In the linked Audit Universe entry, **Last Audit Date** equals the actual start date.

## Related pages

- [Audit universe and risk assessment](audit-universe-and-risk-assessment.md)
- [Engagement lifecycle](engagement-lifecycle.md)
- [Time tracking and utilization](time-tracking-and-utilization.md)
- [Plan vs execution variance](../reports/plan-vs-execution-variance.md)
- [Roles and permissions](../getting-started/roles-and-permissions.md)
