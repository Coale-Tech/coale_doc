---
title: Findings and corrective actions
order: 90
---

This page covers the central records of the audit follow-through: the [Audit Finding](../reference/audit-finding.md), which states an issue in the condition, criteria, cause, consequence and recommendation structure (the "5C" fields), and the [Corrective Action Plan](../reference/corrective-action-plan.md) (CAP), which records what management will do about it. It also covers the [Finding Template](../reference/finding-template.md) library, the two approval workflows, the assignment rules, the notifications and the two portal web forms that management uses to respond. What happens after a plan is complete (verification, closure, repeat findings, weekly digest) is on [Follow-up and closure](follow-up-and-closure.md); the AI-assisted way to start a finding is on [AI finding assistant](ai-finding-assistant.md).

## Goal

By the end of this procedure you have:

- an Audit Finding with the 5C text, a risk rating, a severity, a recommendation and a responsible person;
- a management response recorded on the finding, either on the desk or through the portal web form;
- a Corrective Action Plan with milestones that moves from Draft to Completed under the Corrective Action Workflow;
- a finding that has moved through the Audit Finding Closure workflow to Pending Verification.

## Prerequisites

- You hold one of the roles in the table. See [Roles and permissions](../getting-started/roles-and-permissions.md) for the full matrix.

| Task | Roles that can do it |
|---|---|
| Create and edit findings and CAPs | Chief Audit Executive, Audit Manager, Auditor, System Manager |
| Submit findings and CAPs | the same four roles (the workflow, not the Submit button, is the normal route; see below) |
| Cancel or amend findings and CAPs | Chief Audit Executive, Audit Manager, System Manager |
| Delete findings and CAPs | Chief Audit Executive, System Manager |
| Create and edit Finding Templates | Chief Audit Executive, Audit Manager, System Manager (the Chief Audit Executive and System Manager can also delete) |
| Read findings and CAPs | Audit Reviewer, Audit Committee Member (all roles above), and Management (read, print and email only) |
| Workflow actions on a finding | Auditor (Assign Action), Management (Submit for Verification), Audit Manager (Verify and Close, Return for Rework, Accept as Risk, Management Override) |
| Workflow actions on a CAP | Audit Manager (Approve, Cancel, Put on Hold, Resume, Mark Complete), Management (Start) |

- An [Audit Engagement](../reference/audit-engagement.md) exists for the work the finding comes from. The engagement is optional on the form but the [Audit Report](audit-reports-and-board-reporting.md) pulls findings by engagement, so link it.
- The people who will own actions exist as Users and Departments.
- Outgoing email is configured on the site if you want the notifications in the last section to be delivered.
- The workflows have self approval switched off: the user who created a record cannot apply a workflow action to it (the Administrator user is exempt). Plan for a second person at each approval step and test the whole chain with at least two users.

## Part 1: Raise a finding

### 1. Open the register

Open the **Internal Audit** workspace, then choose **Findings** > **Audit Finding** in the sidebar. The **Findings and CAP** workspace shows the same list with number cards (Total Audit Findings, Critical Findings, Open Findings, High Risk Financial Findings) and the charts Findings by Severity, Findings by Status and CAP Status. The numbers and charts are described in [Number cards and charts](../administration/number-cards-and-charts.md).

![Audit Finding list in the Internal Audit workspace](../images/audit-finding-01-list.png)

### 2. Create the finding

Choose **Add Audit Finding**. The record name comes from the naming series `IIA-FND-.YYYY.-.#####` and the title shown in lists is **Finding Title**. The first **Details** tab holds the header fields (Finding ID, Audit Engagement, Finding Title, Finding Category, Working Paper); the 5C text and the evidence are on the next tab, also labelled **Details**. On a saved finding the top of the form shows a **Connections** strip with the linked Corrective Action Plan, Monitoring Exception and Whistleblower Report records.

![Audit Finding form, first Details tab, showing the header fields and the Connections strip](../images/audit-finding-02-form.png)

| Field | Required | Notes |
|---|---|---|
| Series | Yes | Preset to `IIA-FND-.YYYY.-.#####`. |
| Finding ID | No | Read-only. Generated as `FND-<engagement name, or GEN>-<year>-<NNN>`: the year is the engagement's Period Start year (the current year when there is no engagement) and `NNN` is the next number for that prefix. |
| Audit Engagement | No | Link to the engagement. |
| Working Paper | No | Link to the [Working Paper](../reference/working-paper.md) that evidences the issue. |
| Finding Title | Yes | Short statement of the issue. |
| Finding Category | Yes | Control Deficiency, Non-Compliance, Inefficiency, Error, Fraud Indicator, Best Practice Opportunity. |
| Condition (What was found) | Yes | Rich text. |
| Criteria (What should be) | Yes | Rich text. |
| Cause (Why it happened) | No | Rich text. |
| Consequence (Impact/Outcomes) | No | Rich text. |
| Affected Period | No | Free text, for example a quarter. |
| Affected Locations | No | Table: location, branch, system or unit affected. |
| Evidence | No | Table. Evidence Type (Document, Photo, Data Analysis, Interview, Observation, Confirmation) and Description are required per row; File, Source and Reference are optional. |
| Sample Size, Exceptions Found | No | Whole numbers. |
| Exception Rate | No | Read-only. Exceptions Found divided by Sample Size times 100, calculated on save when Sample Size is above 0. |

### 3. Rate the risk

Open the **Risk** tab.

| Field | Notes |
|---|---|
| Risk Area | Link to the [Audit Universe](../reference/audit-universe.md) entity the finding belongs to. |
| Risk Category | Financial, Operational, Compliance, IT, Reputational, Strategic. |
| Likelihood | Rare 1, Unlikely 2, Possible 3, Likely 4, Almost Certain 5. |
| Impact | Insignificant 1, Minor 2, Moderate 3, Major 4, Catastrophic 5. |
| Risk Score | Calculated on save as likelihood score times impact score (1 to 25) when both fields are set. |
| Risk Rating | When both Likelihood and Impact are set, set on save from the score: 16 or more Critical, 10 or more High, 6 or more Medium, otherwise Low. When either is empty, the value you choose stays. |
| Severity | Critical, High, Medium, Low. Always entered by you; never calculated. |
| Financial Impact, Financial Impact Type | Currency amount, and Actual Loss, Potential Loss, Revenue Leakage, Inefficiency Cost or Opportunity Cost. |

Risk Rating and Severity are two separate fields and different parts of the product read them:

| Reads Risk Rating | Reads Severity |
|---|---|
| Audit Report (which findings are pulled into the report), Management Dashboard counts, AI review and its mismatch check, the CAP Priority copied from the finding, the high-risk notification | [Open Findings by Severity](../reports/open-findings-by-severity.md), the Critical Findings and High Risk Financial Findings number cards, the Findings by Severity chart, the weekly digest, the Finding Assigned email |

Keep both fields aligned. If a finding is Critical in Risk Rating but Medium in Severity, the report and the dashboard treat it differently from the chart and the number cards.

### 4. Write the recommendation and the action plan

Open the **Recommendation** tab. **Recommendation** is required. Under **Corrective Action Plan** you can record the plan on the finding itself: Action Plan Description, Responsible Person (User), Responsible Department, Target Completion Date, Estimated Cost, Resources Required and a Milestones table (Milestone Description, Due Date and Status are required per row). These fields are what the system copies into a CAP and what the Finding Assigned notification uses.

### 5. Save

Choose **Save**. The finding is created with **Finding Status** `Open`. On every save the system:

- calculates Risk Score, Risk Rating and Exception Rate as described above;
- sets **Overdue Days**, **Escalation Required** and **Escalation Level** (see Part 3);
- sets **Next Follow-up Date** (see [Follow-up and closure](follow-up-and-closure.md));
- adds a row to **Status History** when the status changed on an existing finding.

If the rating changes to Critical or High on an existing finding that has a Responsible Person and no Corrective Action Plan linked, the system emails that person with the subject `Action needed: <rating> risk finding without a corrective plan`. It does not create a CAP in that case.

## Part 2: Use templates

A [Finding Template](../reference/finding-template.md) holds reusable 5C wording for a recurring issue (segregation of duties, missing approvals, missing documentation and so on). Open **Internal Audit** > **Templates** > **Finding Template**.

| Field | Notes |
|---|---|
| Finding Category | Required. |
| Risk Category | Optional; same options as on the finding. |
| Suggested Severity | Optional: Low, Medium, High, Critical. |
| Is Active | Default on. Only active templates are offered by the template lookups. |
| Description | Free text, searched by the template lookups. |
| Condition, Criteria, Cause, Consequence, Recommendation Template | Rich text. At least one of Condition Template or Criteria Template must be filled. |
| Common Evidence Types, Action Plan Template, Responsible Roles, Estimated Effort (Days), Resources Template, Verification Methods, Tags | Stored for reference. |
| Template Name, Usage Count, Last Used | Read-only. |

The app installs a library of templates at installation. You can add your own. **Template Name** is read-only on the form, so a template you create by hand has an empty Template Name and is identified by its record name (series `IIA-FT-.#####`); when the AI Draft dialog uses such a template, the draft title starts with the Audit Area instead of a template name.

**How a template reaches a finding.** The Audit Finding form has no template button. The place a template is used in the interface is the **Finding Template (optional)** field in the AI Draft dialog, which copies the template's category, risk category and 5C text into the draft. See [AI finding assistant](ai-finding-assistant.md).

![Finding Template form](../images/finding-template-02-form.png)

**Notes.** The fields Action Plan Template, Responsible Roles, Estimated Effort (Days), Resources Template and Verification Methods are reference information stored with the template. The Suggested Severity is used by the `apply_finding_template` method (see the API list at the end), which has no button; Usage Count and Last Used change through that method when a template is applied.

## Part 3: Overdue and escalation

On every save of a finding, Overdue Days is today minus **Target Completion Date** when that is a positive number. When it is above 0, **Escalation Required** is ticked and **Escalation Level** is set:

| Overdue Days | Escalation Level |
|---|---|
| 1 to 30 | Manager |
| 31 to 60 | CAE |
| 61 to 90 | Audit Committee |
| More than 90 | Board |

When the finding is not overdue, Overdue Days is 0, Escalation Required is cleared and Escalation Level is blank. **Notes.** The calculation runs when the finding is saved and does not look at the finding status; reports and emails that show Overdue Days show the value from the last save, so save the finding to refresh it.

## Part 4: Record the management response

### On the desk

Open the **Response** tab and fill the **Management Response** section:

| Field | Notes |
|---|---|
| Management Agrees | Agree, Partially Agree, Disagree. |
| Management Comments | Rich text. |
| Response Date | Date of the response. |
| Responded By | Link to User. |
| Finding Status | Required. Starts at Open; under the workflow it changes through the **Actions** menu (Part 5). |
| Status History | Rows are added by the system when the status changes (Part 5). |

The Target Completion Date on the **Recommendation** tab must not be earlier than the Response Date (`Target Completion Date cannot be before Response Date`).

When you set **Responsible Person** and save, the notification **Mkaguzi - Finding Assigned** emails that person (subject `Audit Finding Assigned: <finding title>`), and the assignment rule **Audit Finding to Responsible Person** assigns the finding to them (see Part 8).

### On the portal: Management Response web form

Management users who should not open the desk can respond at `/management-response` (**Management Response to Audit Finding**). Login is required; guests are refused. The form edits an existing finding record. The form shows these fields read-only: **Finding ID**, **Finding Title**, **Condition (What was found)** and **Recommendation**. The user fills:

| Field | Required |
|---|---|
| Do you agree with this finding? (Management Agrees) | Yes |
| Management Comments | Yes |
| Action Plan Description | No |
| Responsible Person | No |
| Target Completion Date | No |
| Responded By | No (defaults to the current user) |
| Response Date | No (defaults to today) |

The button is **Submit Response**. On success the user sees `Thank you. Your response has been recorded and forwarded to the audit team.` and is sent to `/me`. Editing is allowed, multiple records per user are not, deleting is not allowed, and attachments up to 5 MB are shown. Saving goes through the Audit Finding controller, so every rule in this page applies.

**Notes.** The web form does not change **Finding Status**; the audit team moves the status through the workflow. `forwarded to the audit team` is the text of the success message; tell the audit team yourself when you need an immediate message. The Management role has read-only access to findings on the desk.

> **Unverified:** how a management user is pointed at a specific finding. The app ships no email, button or link generator that contains the web form address for a finding, and whether the form lists or opens a finding that the user did not create depends on your site's web form and document permissions. Test with a Management user before you announce the form.

## Part 5: Move the finding through the workflow

The workflow **Audit Finding Closure** (document type Audit Finding, state field `finding_status`, active) governs the status. Use the **Actions** menu on the finding.

```mermaid
flowchart LR
    O[Open] -->|Assign Action: Auditor| A[Action in Progress]
    A -->|Submit for Verification: Management| P[Pending Verification]
    P -->|Verify and Close: Audit Manager| C[Closed]
    P -->|Return for Rework: Audit Manager| A
    O -->|Accept as Risk: Audit Manager| R[Accepted as Risk]
    A -->|Management Override: Audit Manager| M[Management Override]
```

| State | Document status | Who can edit in this state |
|---|---|---|
| Open | Draft | Auditor |
| Action in Progress | Draft | Management |
| Pending Verification | Draft | Audit Manager |
| Closed | Submitted | Audit Manager |
| Accepted as Risk | Submitted | Audit Manager |
| Management Override | Submitted | Audit Manager |

No transition has a condition. Email alerts are on for the workflow. Closed, Accepted as Risk and Management Override are submitted states, so reaching one of them submits the finding. A submitted finding is not editable; cancelling and amending it is limited to Chief Audit Executive, Audit Manager and System Manager.

Typical order:

1. **Assign Action** (Auditor, who did not create the finding). Before you use it, fill Responsible Person, Responsible Department and Target Completion Date. When all three are filled and the finding has no CAP, the system creates a draft Corrective Action Plan and shows `Draft Corrective Action Plan <name> created.` If any of the three is empty, no CAP is created; create it yourself as described in Part 6.
2. **Submit for Verification** (Management) when management says the action is done. A CAP that reaches Completed does this for you when the finding is Action in Progress.
3. **Verify and Close** (Audit Manager) after verification (see [Follow-up and closure](follow-up-and-closure.md)), or **Return for Rework** to send it back to Action in Progress.
4. **Accept as Risk** (from Open) or **Management Override** (from Action in Progress) for the exceptional outcomes.

Each save of an existing finding adds a row to **Status History** (Previous Status, New Status, Changed On, Changed By, reason `Status updated via system`) and a timeline comment `Finding Status changed from <old> to <new>` when the status changed.

> **Unverified:** a workflow action into a submitted state is a submit, which does not run the step that adds the Status History row. The timeline comment is added in either case. Check on your site whether a Status History row appears after **Verify and Close**.

> **Unverified:** the submit check `Only closed findings can be submitted` is applied to every submitted state. For **Accept as Risk** and **Management Override**, which submit with a status other than Closed, expect that message when you apply those two actions. Confirm on a test site before relying on them.

## Part 6: Create and run a Corrective Action Plan

### 1. Create the plan

Create the CAP in any of three ways:

- on the finding, **Create** > **Corrective Action Plan** (shown on saved findings). It copies Finding Title to Title, Recommendation to Action Description, the audit finding link, Responsible Person, Responsible Department, Target Completion Date and a Priority taken from the Risk Rating (Medium when empty). Review the form and save;
- automatically as a draft, when the finding is moved to Action in Progress as described in Part 5;
- directly from **Internal Audit** > **Findings** > **Corrective Action Plan** > **Add Corrective Action Plan**.

The name comes from `IIA-CAP-.YYYY.-.#####`. The read-only **Plan ID** is `CAP-<finding ID>-<NN>`, where `NN` is the number of plans already linked to the finding plus one. A finding can have several plans.

Required: **Audit Finding**, **Title**, **Status**, **Priority** (Low, Medium, High, Critical), **Target Completion Date**, **Action Description**, **Responsible Person**, **Responsible Department**.

### 2. Fill the plan

![Corrective Action Plan form, Details tab](../images/corrective-action-plan-02-form.png)

| Tab | Content |
|---|---|
| Details | Plan ID (read-only), Audit Finding, Title, Status, Priority; Start Date, Target Completion Date, Actual Completion Date. |
| Action | Action Description, Root Cause Analysis, Expected Outcomes, Success Criteria; Responsible Person, Responsible Department, Accountable Person, Supporting Team; Estimated Cost, Actual Cost, Resources Required, Allocated Resources. |
| Milestones | Milestones table; Overall Progress, Completion Percentage, Last Progress Update, Progress Notes; Identified Issues, Mitigation Actions, Escalation Required, Escalation Details. |
| Verification | Verification Required (default on), Verification Method (Document Review, Re-testing, Observation, Interview, Data Analysis, Audit Testing), Verification Date, Verified By, Verification Results; Approval Required, Approved By, Approval Date, Approval Notes. |
| Closure | Closure Reason (Successfully Completed, No Longer Applicable, Alternative Solution, Cancelled by Management), Closure Notes, Lessons Learned, Attachments. |

Milestone rows have **Milestone Description**, **Due Date** and **Status** (Not Started, In Progress, Completed, Delayed) as required columns, plus Completion Date and Notes.

On save:

- `Start Date cannot be after Target Completion Date` blocks the save when the dates are reversed. If Actual Completion Date is later than Target Completion Date, the message `Plan completed after target date` is shown and the save continues.
- When the plan has milestones, **Completion Percentage** is the number of milestones with status Completed divided by the total times 100, and **Overall Progress** is set to Not Started (0), Planning (under 25), In Progress (under 75), Review (under 100) or Completed (100). A plan with status Completed is then forced to 100 percent and one with status Cancelled to 0.
- When the status is Completed and Actual Completion Date is empty, it is set to today.

**Notes.** The extra checks written for individual milestone rows (flagging an overdue milestone, filling a Completion Date when a row is set to Completed, counting delayed days) do not run when the plan is saved; fill Completion Date on a Completed milestone yourself. **Approval Required**, **Approved By**, the Verification fields and Closure Reason are for your own records; no check requires them before a plan is completed.

### 3. Run the Corrective Action Workflow

The workflow **Corrective Action Workflow** (document type Corrective Action Plan, state field `status`, active) governs the plan.

```mermaid
flowchart LR
    D[Draft] -->|Approve: Audit Manager| A[Approved]
    D -->|Cancel: Audit Manager| X[Cancelled]
    A -->|Start: Management| I[In Progress]
    I -->|Put on Hold: Audit Manager| H[On Hold]
    H -->|Resume: Audit Manager| I
    I -->|Mark Complete: Audit Manager| C[Completed]
    I -->|Cancel: Audit Manager| X
```

| State | Document status | Who can edit in this state |
|---|---|---|
| Draft | Draft | Auditor |
| Approved, In Progress | Draft | Management |
| On Hold | Draft | Audit Manager |
| Completed | Submitted | Audit Manager |
| Cancelled | Cancelled | Audit Manager |

What the system does around the workflow:

- When the status is In Progress or Completed, **Last Progress Update** is set to today on save.
- When the status becomes **Completed** and the linked finding is in Action in Progress, the finding is moved to **Pending Verification**.
- Completed is a submitted state. A plan can be submitted only when its status is Completed (`Only completed action plans can be submitted`).

> **Unverified:** both **Cancel** actions go from an unsubmitted plan to the Cancelled (cancelled document) state. Expect the message `Illegal Document Status for Cancelled` when applying **Cancel** from Draft or from In Progress. Confirm on a test site before depending on it.

### 4. Update progress on the portal: CAP Status Update web form

Responsible people can update a plan without the desk at `/cap-status-update` (**Corrective Action Plan Status Update**). Login is required. The form shows **Plan ID**, **Title** and **Audit Finding** read-only and lets the user edit:

| Field | Required |
|---|---|
| Status | Yes |
| Completion Percentage | No |
| Last Progress Update | No |
| Progress Notes | No |
| Identified Issues | No |
| Mitigation Actions | No |
| Actual Completion Date | No |

The button is **Save Update**; on success the user sees `Status update saved. The audit team will review your submission.` and goes to `/me`. The form edits the existing CAP, so the validations, the CAP Status Update notification and the finding update on Completed all apply. Attachments up to 5 MB are shown; multiple records per user and deletion are not allowed.

**Notes.** Both web forms require login and neither allows guest access. The status choices on the form are the same six values as on the desk.

> **Unverified:** the effect of saving a changed **Status** through the form on a plan that is under the Corrective Action Workflow. Test with a Management user.

## Part 7: Print

| Print format | Document | What it shows |
|---|---|---|
| Audit Finding Sheet | Audit Finding | Title, name, engagement and category; badges for Severity, Risk Rating and Likelihood / Impact; Condition, Criteria, Cause and Consequence; a Financial Impact box; Recommendation; the corrective action plan block with milestones; Management Response; Verification and Closure table; a REPEAT FINDING banner with the previous reference and repeat count when **Repeat Finding** is ticked; footer with name, title and print date. |
| CAP Status Letter | Corrective Action Plan | A letter dated today to the Responsible Person (full name and department), subject `RE: Corrective Action Plan Status Update - <name> | Finding: <audit finding>`, a status block (Plan Status, Priority, Overall Progress, Completion, Start, Target, Actual, Last Update), the action plan, milestone progress, progress notes, identified issues, mitigation actions, expected outcomes and success criteria, signed `Internal Audit Function` and the Verified By user; footer `<name> - CONFIDENTIAL`. |

Open a record, then **Menu** > **Print** and choose the format. Details of both formats are in [Web forms and print formats](../administration/web-forms-and-print-formats.md).

## Part 8: Assignment rules and notifications

### Assignment rules

Two Assignment Rules are installed and use the field **Responsible Person**.

| Rule | Assigns | Closes the assignment when |
|---|---|---|
| Audit Finding to Responsible Person | An Audit Finding whose Responsible Person is set, to that person | Finding Status is Closed, Accepted as Risk or Management Override |
| Corrective Action Plan to Responsible Person | A Corrective Action Plan whose Responsible Person is set, to that person | Status is Completed or Cancelled |

The assignee sees the record in their ToDo list. Rules are skipped when an Assignment Rule of the same name already exists at installation.

### Notifications

All five are Email notifications created at installation. Their text can be edited under **Notification** (see [Notifications and emails](../administration/notifications-and-emails.md)).

| Notification | Document and event | Condition | Recipients | Subject |
|---|---|---|---|---|
| Mkaguzi - Finding Assigned | Audit Finding, value change of Responsible Person | Responsible Person is set | Responsible Person | `Audit Finding Assigned: <finding title>` |
| Mkaguzi - Finding Overdue | Audit Finding, 1 day after Target Completion Date | Status is Open, Action in Progress or Pending Verification, and a target date exists | Responsible Person | `OVERDUE: Audit Finding <name> — Action Required` |
| Mkaguzi - CAP Status Update | Corrective Action Plan, value change of Status | none | Responsible Person and Accountable Person | `Corrective Action Plan Status Update: <title>` |
| Mkaguzi - CAP Overdue | Corrective Action Plan, 1 day after Target Completion Date | Status is not Completed or Cancelled, and a target date exists | Responsible Person and Accountable Person | `OVERDUE: Corrective Action Plan <name> — <title>` |
| Mkaguzi - Audit Report Issued | Audit Report, on submit | Report Status is Issued | Prepared By, Reviewed By, Approved By | `Audit Report Issued: <report title>` |

The "1 day after" notifications are evaluated by Frappe's daily notification processing; the app has no scheduled job of its own for findings or plans. The finding emails are built from the Email Templates **Mkaguzi - Finding Assigned** (banner ACTION REQUIRED), **Mkaguzi - Finding Overdue** (banner OVERDUE; shows days overdue and responsible department), **Mkaguzi - CAP Status Update** (banner STATUS CHANGE) and **Mkaguzi - CAP Overdue** (banner OVERDUE). An Email Template **Mkaguzi - Follow-up Due** (banner REMINDER, subject `Follow-up Due in 7 Days: <finding title>`) also exists, but no notification or job sends it; it is available only for manual use from the Email dialog.

The workflows for Audit Finding and Corrective Action Plan also have workflow email alerts switched on.

## How to verify it worked

1. Open the saved finding. **Finding ID** is filled, **Risk Score** and **Risk Rating** match the Likelihood and Impact you chose, and **Finding Status** is `Open`.
2. Apply **Assign Action** with Responsible Person, Responsible Department and Target Completion Date filled. The message `Draft Corrective Action Plan <name> created.` appears, the finding status is Action in Progress, and the finding timeline shows `Finding Status changed from Open to Action in Progress`.
3. Open the plan from the finding's **Connections** panel. **Plan ID** reads `CAP-<finding ID>-01`.
4. Add three milestones and set one to Completed: **Completion Percentage** is 33.33 and **Overall Progress** is In Progress.
5. Approve the plan (Audit Manager), start it (Management), then **Mark Complete** (Audit Manager), using users who did not create the plan. The linked finding moves to Pending Verification.
6. Check the **ToDo** list of the Responsible Person for the assignment, and the **Email Queue** for the notification emails.

## Common errors

| Message | Where | Cause and fix |
|---|---|---|
| `Target Completion Date cannot be before Response Date` | Audit Finding | Response Date is later than Target Completion Date. Correct one of them. |
| `Verification Date cannot be before Closure Date` | Audit Finding | The two dates are reversed. See [Follow-up and closure](follow-up-and-closure.md). |
| `Finding closed after target completion date` | Audit Finding | Information only: Closure Date is later than Target Completion Date. The save continues. |
| `Only closed findings can be submitted` | Audit Finding | Submit attempted with a status other than Closed. Use the workflow action **Verify and Close**. |
| `Draft Corrective Action Plan <name> created.` | Audit Finding | Information only. Shown when Assign Action created a plan. |
| `Start Date cannot be after Target Completion Date` | Corrective Action Plan | Reverse the dates. |
| `Plan completed after target date` | Corrective Action Plan | Information only: Actual Completion Date is later than Target Completion Date. |
| `Only completed action plans can be submitted` | Corrective Action Plan | Submit attempted with a status other than Completed. Use **Mark Complete**. |
| `At least Condition or Criteria template must be provided` | Finding Template | Both text fields are empty. Fill at least one. |
| No workflow button appears | Finding or CAP | Your role does not hold the transition for the current state, or you are the person who owns the record and self approval is not allowed. Ask a second user with the required role. |

## API methods without a button

These whitelisted methods are available over `/api/method/<path>` for integrations and have no form button.

| Path | Result |
|---|---|
| `mkaguzi.findings.doctype.audit_finding.audit_finding.get_finding_summary` | For an engagement: total and counts by status, risk and category. |
| `mkaguzi.findings.doctype.corrective_action_plan.corrective_action_plan.get_plan_summary` | Counts by status and priority, and average completion, for all plans or one finding. |
| `mkaguzi.findings.doctype.finding_template.finding_template.apply_finding_template` | Copies template text into a finding (not inserted), sets Severity from Suggested Severity, increases Usage Count and sets Last Used. |
| `mkaguzi.findings.doctype.finding_template.finding_template.get_template_suggestions` | Up to 10 active templates by usage. |
| `mkaguzi.findings.doctype.finding_template.finding_template.create_common_finding_templates` | Creates four starter templates that do not exist yet. |

## Related pages

- [Follow-up and closure](follow-up-and-closure.md)
- [AI finding assistant](ai-finding-assistant.md)
- [Audit reports and board reporting](audit-reports-and-board-reporting.md)
- [Audit programs and working papers](audit-programs-and-working-papers.md)
- [Audit trail and integrity](audit-trail-and-integrity.md)
- [Audit Finding](../reference/audit-finding.md), [Corrective Action Plan](../reference/corrective-action-plan.md), [Finding Template](../reference/finding-template.md)
- [Open Findings by Severity](../reports/open-findings-by-severity.md), [CAP Aging Report](../reports/cap-aging-report.md)
