---
title: Audit programs and working papers
order: 60
---

An [Audit Program](../reference/audit-program.md) lists the procedures the team will perform in an engagement. A [Working Paper](../reference/working-paper.md) records the evidence for one piece of that work, and passes through a review sign-off workflow. This page covers both, plus the [Audit Archive](../reference/audit-archive.md) that keeps a copy of deleted audit records.

## Goal

- Build an Audit Program for an engagement, with objectives, risk areas and procedures.
- Record each piece of work in a Working Paper: sample, exceptions, results and conclusion.
- Take each Working Paper through review sign-off.
- Turn findings recorded in a Working Paper into Audit Finding documents.

## Prerequisites

- An [Audit Engagement](../reference/audit-engagement.md). See [Engagement lifecycle](engagement-lifecycle.md).
- Roles from [Roles and permissions](../getting-started/roles-and-permissions.md):

| Role | Audit Program | Working Paper | Audit Archive |
|---|---|---|---|
| Chief Audit Executive, System Manager | Read, write, create, delete | Read, write, create, delete | Read, write, create, delete |
| Audit Manager | Read, write, create | Read, write, create | Read, write, create |
| Auditor | Read | Read, write, create | Read, write, create |
| Quality Reviewer | Read | Read, write | Read, write |
| Audit Reviewer, Audit Committee Member | Read | Read | Read |

## Part 1: Build the Audit Program

1. Open **Audit Program** from the **Internal Audit** workspace and select **Add Audit Program**.

   ![Audit Program list](../images/audit-program-01-list.png)

2. On the **Details** tab, set **Program Name** and **Audit Type** (both required). **Audit Type** offers Financial, Operational, Compliance, IT, Inventory, Cash, Sales and Procurement. Leave **Is Template** unticked for a program that belongs to one engagement, and set **Engagement Reference**.

   ![Audit Program form for the Procure-to-Pay audit program, linked to IIA-ENG-2026-00001](../images/audit-program-02-form.png)

3. On **Objectives & Procedures**, write **Program Objectives** (required) and add rows to **Program Procedures** (required). Each procedure has these fields:

| Field | Notes |
|---|---|
| **Procedure No** | Required. |
| **Procedure Section** | Optional grouping. |
| **Procedure Description** | Required. |
| **Procedure Type** | Required: Inquiry, Observation, Inspection, Re-performance, Analytical, Confirmation, Computation. |
| **Control Objective** | Optional. |
| **Assertion** | Existence, Completeness, Accuracy, Valuation, Rights, Presentation, Occurrence, Cutoff. |
| **Sample Size**, **Sampling Method** | Sampling Method: Random, Systematic, Judgmental, 100%, Other. |
| **Assigned To**, **Budgeted Hours**, **Actual Hours** | Planning and effort. |
| **Status** | Not Started, In Progress, Completed, Not Applicable. |
| **Completion Date**, **Working Paper Reference**, **Conclusion**, **Notes** | Optional. |
| **Findings Count** | Read-only. |

4. On **Risk & Completion**, add **Risk Areas** if useful. Each row has **Risk Description**, **Risk Rating** (High, Medium, Low) and **Procedures Addressing Risk**. The **Completion Summary** counts are read-only.

5. Save. The record is named from the series `IIA-PRG-.YYYY.-.####` and its **Program ID** is `AP-<nnnn>`.
6. Open the engagement and set **Audit Program Reference** on the **Execution** tab. Saving the program does not fill this reference for you.

### What the system does on save

- **Total Procedures**, **Completed Procedures**, **Not Applicable Procedures** and **Completion Percent** are recalculated. Completion Percent = Completed / (Total - Not Applicable) x 100, rounded.
- **Created By** and **Created On** are filled. The **Audit Information** tab also shows **Approved By** and **Approved Date**, which no process sets.
- The linked engagement is saved again, so its own checks run.

| Message | Fix |
|---|---|
| `Template programs cannot have an engagement reference` | Clear **Engagement Reference** or untick **Is Template**. |
| `Non-template programs must have an engagement reference` | Set **Engagement Reference**, or tick **Is Template**. |
| `Row {0}: Procedure description is required` | Fill **Procedure Description** in that row. |
| `Row {0}: Procedure type is required` | Fill **Procedure Type** in that row. |

**Notes**

- Enter **Completion Date** and **Findings Count** on procedure rows yourself; they keep their stored values when the program is saved.
- The program carries no status of its own, and the engagement receives no program status; track progress through the procedure statuses.

### Templates and library programs

Set **Is Template** to keep a reusable program. Template programs do not take an **Engagement Reference**. Two API methods use them. There is no form button for either; see [API reference](../developer/api-reference.md).

| Method | What it does |
|---|---|
| `create_program_from_template(template_name, engagement_name)` | Copies a template into a new program named `<template> - <engagement title>`, with procedures set to Not Started, and links it into the engagement's **Audit Program Reference**. Refuses a program that is not a template with `Selected program is not a template`. |
| `create_default_program_templates()` | Creates ten starter templates: Inventory, Cash & Bank, Sales & Receivables, Purchases & Payables, Payroll, Fixed Assets, Revenue, Procurement, IT General Controls and Compliance (Kenya Regulations). Starter procedures exist only for the Inventory, Cash, Sales, Procurement, IT and Compliance audit types. |

Two more methods exist: `duplicate_program`, whose copy has no **Engagement Reference** and so needs one before it saves unless it is a template, and `get_procedure_findings`.

> **Unverified:** `create_program_from_template` copies a data-source value for each procedure from a field that the Audit Procedure row does not have. Test it on a template that contains procedures before relying on it.

> **Unverified:** `get_program_progress` is intended to return procedure counts for a program. Confirm the return value on your site before using it.

Audit Test Templates, which seed Working Papers, are covered in [Testing and sampling](testing-and-sampling.md).

## Part 2: Record work in a Working Paper

1. Open **Working Paper** from the **Internal Audit** workspace and select **Add Working Paper**.

   ![Working Paper list showing one paper, Not Reviewed, type Test of Controls](../images/working-paper-01-list.png)

   Working Papers are also created for you when an engagement enters Fieldwork. See [Engagement lifecycle](engagement-lifecycle.md).

2. On the first tab, set **Engagement Reference**, **WP Reference No**, **WP Title**, **Prepared By** and **Preparation Date** (all required). **Procedure Reference** links the paper to a procedure of the engagement's program. **Review Status** starts as `Not Reviewed`.
3. On the **Details** tab, set **WP Type** (required): Planning Memo, Risk Assessment, Walkthrough, Test of Controls, Substantive Test, Analytical Review, Data Analytics, Summary or Other. Fill **Objective**, **Scope** and **Methodology**.
4. On **Data & Work**, fill **Work Performed** (required). **Data Source**, **ERPNext DocType** and **Data Query** record where the data came from. The query is text only and is not run.
5. On **Testing & Results**, record the sample and results:

| Table or field | Contents |
|---|---|
| **Sample Selection** | Sample Item rows: **Item ID**, **Item Description**, **Sample Amount**, **Test Result** (Pass, Fail, Not Tested), **Exception Found**, **Exception Details** |
| **Total Sample Size**, **Items Tested**, **Exceptions Found**, **Exception Rate** | Calculated from the Sample Selection rows. Exception Rate = Exceptions Found / Items Tested x 100. |
| **Errors Found** | Error Exception rows: **Error ID**, **Error Type** (Mathematical Error, Omission, Duplication, Misclassification, Timing Difference, Other), **Error Description**, **Severity**, **Impact Amount**, **Root Cause**, **Corrective Action**, **Status** (Open, Resolved, Accepted) |
| **Analytical Procedures** | Rows with **Procedure Name**, **Procedure Type** (Ratio Analysis, Trend Analysis, Reasonableness Test, Regression Analysis, Other), **Expected Result**, **Actual Result**, **Variance**, **Variance %**, **Threshold %**, **Result Status**, **Analysis Notes** |

6. On **Conclusions**, fill **Findings Identified**, **Conclusion**, **Recommendations**, **Management Comments** and **Cross References**.
7. On **Version & Attachments**, tick **Version Control** to keep a revision history. Use **Attachments** for evidence files.
8. Save. The paper gets its name from `IIA-WP-.YYYY.-.#####` and a **Working Paper ID** of the form `WP-<year>-<nnnn>`.

### What the system does on save

- Sample statistics are recalculated from the **Sample Selection** rows.
- With **Version Control** ticked, a content change on an existing paper raises **Version Number** by 0.1 and appends a **Revision History** row with the reason `Content Update` and the note `Working paper content updated`.
- If **Procedure Reference** is set and the paper has rows in **Findings Identified**, the procedure's **Status** is written: `Issues Found` when any inline finding is Open or Action in Progress, otherwise `Completed`. A paper with no inline finding rows does not change the procedure.

**Notes**

- Working Paper sets a procedure to `Issues Found` from its inline findings. The standard Audit Procedure **Status** options are Not Started, In Progress, Completed and Not Applicable, so that value can appear outside the standard list.
- Fill **WP Reference No**, **Preparation Date** and **Work Performed** on a paper that the `create_working_paper_from_procedure` API method creates; these fields are required before the paper can be saved again. [Unverified: derived from the field list, not run.]

| Message | Fix |
|---|---|
| `Preparation Date cannot be in the future` | Use today or an earlier date. |
| `Review Date cannot be before Preparation Date` | Correct **Review Date**. |
| `Cannot create Working Paper for engagement in '{0}' status` | The engagement is Cancelled or On Hold. Resume it first. |
| `Procedure does not belong to the selected engagement` | Choose a procedure from the program that is linked to this engagement. |

### Promote findings to Audit Finding

Rows you add to **Findings Identified** are inline notes. To turn them into findings:

1. Save the paper. The **Actions > Promote Findings to Audit Finding** button appears when the paper is saved and has at least one inline row.
2. Choose it and confirm `Create Audit Finding documents from the {0} inline finding row(s)?`.
3. The system reports `Created {0} Audit Finding(s)`. It creates one draft [Audit Finding](../reference/audit-finding.md) per row with status Open. Missing text is filled with `To be documented`.

If the paper has no inline rows the system says `This working paper has no inline findings to promote`. Continue in [Findings and corrective actions](findings-and-corrective-actions.md).

## Part 3: Review sign-off for Working Papers

The Working Paper Sign-off workflow uses **Review Status** as its state field. Every state is a Draft document.

| State | Who may edit the form |
|---|---|
| Not Reviewed | Auditor |
| Revision Required | Auditor |
| Under Review | Audit Reviewer |
| Review Complete | Audit Manager |

| From | Action | To | Role |
|---|---|---|---|
| Not Reviewed | Submit for Review | Under Review | Auditor |
| Revision Required | Resubmit for Review | Under Review | Auditor |
| Under Review | Request Revision | Revision Required | Audit Reviewer |
| Under Review | Mark Review Complete | Review Complete | Audit Reviewer |
| Review Complete | Reopen for Revision | Revision Required | Audit Manager |

1. The preparer fills the paper and chooses **Submit for Review** from the **Actions** menu.
2. The Audit Reviewer chooses **Request Revision**, or **Mark Review Complete**. Record comments in **Review Comments** and set **Reviewed By** and **Review Date**.
3. After a revision request, the preparer edits and chooses **Resubmit for Review**.
4. An Audit Manager can reopen a completed paper with **Reopen for Revision**.

Self-approval is off. The user who created the paper is not offered the buttons, so a second user must hold the Auditor role to submit it. Papers that the system created at Fieldwork are owned by whoever moved the engagement, so the auditor can submit them.

> **Unverified:** the Audit Reviewer role has read-only access to Working Paper in the shipped permissions, and applying a workflow action saves the document. The **Request Revision** and **Mark Review Complete** actions may therefore be refused with a permission error for a user who holds only the Audit Reviewer role. Check the Working Paper permissions in Role Permissions Manager.

## Part 4: Audit Archive

Deleting an Audit Finding, Audit Report, Audit Engagement, Working Paper or Corrective Action Plan writes a snapshot to Audit Archive first. Each archive record holds:

| Field | Value |
|---|---|
| **Original DocType**, **Original Document Name** | What was deleted |
| **Archived Data** | JSON copy of the record |
| **Archived By**, **Archived On** | User and time |
| **Archive Reason** | The system writes `Deleted` |

![Audit Archive record showing the original DocType, name and archived data](../images/audit-archive-02-form.png)

Archive records cannot be changed or removed. The messages are `Audit Archive records cannot be edited.` and `Audit Archive records cannot be deleted.` See [Audit trail and integrity](audit-trail-and-integrity.md).

## How to verify

1. Save the program. **Total Procedures** and **Completion Percent** show on the **Risk & Completion** tab.
2. Open the engagement. **Audit Program Reference** shows the program.
3. Move a paper through **Submit for Review**. **Review Status** shows `Under Review`.
4. Delete a test Working Paper as a user with delete permission. A new record appears in the **Audit Archive** list.

## Related pages

- [Engagement lifecycle](engagement-lifecycle.md)
- [Testing and sampling](testing-and-sampling.md)
- [Time tracking and utilization](time-tracking-and-utilization.md)
- [Findings and corrective actions](findings-and-corrective-actions.md)
- [Audit trail and integrity](audit-trail-and-integrity.md)
- [Roles and permissions](../getting-started/roles-and-permissions.md)
