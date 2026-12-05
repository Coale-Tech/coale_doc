---
title: Audit Program
order: 150
---

An Audit Program is the list of audit procedures to be performed in an engagement, with the objectives and risk areas they address. A program flagged Is Template is a reusable master (for example Inventory or IT General Controls); a non-template program belongs to one Audit Engagement and tracks completion procedure by procedure. Audit Managers prepare programs; auditors work through the procedures and link working papers to them.

**Module:** Audit. **Kind:** tracks changes.

## Naming

Naming series (`naming_series` field), default `IIA-PRG-.YYYY.-.####`.

Title field: `program_name`.

Search fields: `program_name,audit_type`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select | v | `IIA-PRG-.YYYY.-.####` | `IIA-PRG-.YYYY.-.####` |  |
| **Program ID** | `program_id` | Data |  |  |  | Read-only; set by the controller as AP-nnnn. Read-only. Not copied. Fetched from `name`. List view. |
| **Program Name** | `program_name` | Data | v |  |  | List view. |
| **Audit Type** | `audit_type` | Select | v |  | `Financial`, `Operational`, `Compliance`, `IT`, `Inventory`, `Cash`, `Sales`, `Procurement` | List view. List filter. |
| **Is Template** | `is_template` | Check |  |  |  | Tick for reusable master programs; hides Engagement Reference. |
| **Engagement Reference** | `engagement_reference` | Link |  |  | -> [Audit Engagement](audit-engagement.md) | Required for non-templates; blocked for templates. Shown when `!doc.is_template`. List filter. |

### Objectives & Procedures - Program Objectives

![Audit Program form, Objectives & Procedures tab with program objectives and the procedures table](../images/audit-program-03-tab-objectives-and-procedures.png)

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Program Objectives** | `program_objectives` | Text Editor | v |  |  |  |

### Objectives & Procedures - Audit Procedures

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Program Procedures** | `program_procedures` | Table | v |  | -> `Audit Procedure` (child table) | At least one row is required. |

### Risk & Completion - Risk Areas

![Audit Program form, Risk & Completion tab with risk areas and completion summary](../images/audit-program-04-tab-risk-and-completion.png)

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Risk Areas** | `risk_areas` | Table |  |  | -> `Risk Area` (child table) |  |

### Risk & Completion - Completion Summary

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Completion Summary** | `completion_summary` | Check |  | `1` |  | Check box that groups the completion statistics; the statistics are always calculated. |
| **Total Procedures** | `total_procedures` | Int |  |  |  | Read-only; count of procedure rows. Read-only. List view. |
| **Completed Procedures** | `completed_procedures` | Int |  |  |  | Read-only; rows with status Completed. Read-only. |
| **Completion Percent** | `completion_percent` | Percent |  |  |  | Read-only; Completed divided by procedures that are not Not Applicable. Read-only. List view. |
| **Not Applicable Procedures** | `not_applicable_procedures` | Int |  |  |  | Read-only; rows with status Not Applicable. Read-only. |

### Audit Information - Audit Information

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Created By** | `created_by` | Link |  |  | -> `User` | Read-only; set on first save. Read-only. List view. |
| **Created On** | `created_on` | Datetime |  |  |  | Read-only. |
| **Approved By** | `approved_by` | Link |  |  | -> `User` | Read-only; no code sets it. Read-only. |
| **Approval Date** | `approval_date` | Date |  |  |  | Read-only; no code sets it. Read-only. |

## Child tables

### Audit Procedure

Child table in field `program_procedures` (**Program Procedures**).

One audit procedure in an Audit Program: description, type, assertion tested, sample size and method, assignee, hours, status and conclusion. Procedures are the unit of progress for a program and can be linked to Working Papers and findings.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Procedure No** | `procedure_no` | Data | v |  |  | List view. |
| **Procedure Section** | `procedure_section` | Data |  |  |  | List view. |
| **Procedure Description** | `procedure_description` | Text Editor | v |  |  |  |
| **Procedure Type** | `procedure_type` | Select | v |  | `Inquiry`, `Observation`, `Inspection`, `Re-performance`, `Analytical`, `Confirmation`, `Computation` | List view. |
| **Control Objective** | `control_objective` | Text |  |  |  |  |
| **Assertion** | `assertion` | Select |  |  | `Existence`, `Completeness`, `Accuracy`, `Valuation`, `Rights`, `Presentation`, `Occurrence`, `Cutoff` |  |
| **Sample Size** | `sample_size` | Int |  |  |  | Planned sample size; informational for the auditor. |
| **Sampling Method** | `sampling_method` | Select |  |  | `Random`, `Systematic`, `Judgmental`, `100%`, `Other` | Random, Systematic, Judgmental, 100% or Other. |
| **Assigned To** | `assigned_to` | Link |  |  | -> `User` |  |
| **Budgeted Hours** | `budgeted_hours` | Float |  |  |  |  |
| **Actual Hours** | `actual_hours` | Float |  |  |  |  |
| **Status** | `status` | Select |  | `Not Started` | `Not Started`, `In Progress`, `Completed`, `Not Applicable` | Not Started, In Progress, Completed or Not Applicable; drives the program's completion percentage. List view. |
| **Completion Date** | `completion_date` | Date |  |  |  |  |
| **Working Paper Reference** | `working_paper_reference` | Link |  |  | -> [Working Paper](working-paper.md) | Link to the Working Paper that documents the procedure. |
| **Findings Count** | `findings_count` | Int |  |  |  | Read-only; intended to count linked Audit Findings. Read-only. |
| **Conclusion** | `conclusion` | Text |  |  |  |  |
| **Notes** | `notes` | Text |  |  |  |  |

- Rows are saved as you enter them. Fill **Completion Date** yourself when you mark a procedure Completed and clear it when you reopen one; the program's completion figures come from the row statuses.
- Working Paper sets this row's Status directly to Issues Found or Completed from its inline findings.
- Whitelisted `get_procedure_findings(procedure_id)` returns the Audit Findings linked to the procedure (name, finding id, title, severity and status).
- Whitelisted `update_procedure_status(procedure_id, status, notes)` changes a procedure's status with these allowed moves: Not Started to In Progress or Not Applicable; In Progress to Completed or Not Applicable; Completed to In Progress; Not Applicable to Not Started or In Progress. Other moves raise `Invalid status transition from {0} to {1}`. Notes are appended to Notes with a timestamp. The function saves the row on its own; the row belongs to an Audit Program, so change statuses on the program form when possible.

### Risk Area

Child table in field `risk_areas` (**Risk Areas**).

A risk addressed by an Audit Program, with a rating and the procedures that respond to it.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Risk Description** | `risk_description` | Text | v |  |  | List view. |
| **Risk Rating** | `risk_rating` | Select | v |  | `High`, `Medium`, `Low` | List view. List filter. |
| **Procedures Addressing Risk** | `procedures_addressing_risk` | Text |  |  |  |  |

- Choose a Risk Rating of High, Medium or Low and write **Procedures Addressing Risk** for each risk area yourself (for example `Assess risk controls`, `Test operating effectiveness`, `Evaluate residual risk`).

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| Chief Audit Executive | v | v | v | v | v | v | v |
| Audit Manager | v | v | v |  | v | v | v |
| Auditor | v |  |  |  | v | v | v |
| Audit Reviewer | v |  |  |  | v | v | v |
| Audit Committee Member | v |  |  |  | v | v | v |
| System Manager | v | v | v | v | v | v | v |

## Linked DocTypes

- [Audit Engagement](audit-engagement.md): via `engagement_reference`
- `User` (stock Frappe/ERPNext DocType): via `created_by`, `approved_by`, `Audit Procedure.assigned_to`
- [Working Paper](working-paper.md): via `Audit Procedure.working_paper_reference`

## Behaviour

- The controller assigns Program ID as `AP-<nnnn>` (the next number after the highest existing AP- program ID, zero padded to four digits) when the field is empty.
- Template rules: a template cannot have an engagement (`Template programs cannot have an engagement reference`) and a non-template must have one (`Non-template programs must have an engagement reference`).
- Every procedure row must have a description and a type (`Row {0}: Procedure description is required`, `Row {0}: Procedure type is required`).
- Completion summary on save: Total Procedures = number of rows, Completed Procedures = rows with status Completed, Not Applicable Procedures = rows with status Not Applicable, and Completion Percent = Completed / (Total - Not Applicable) x 100, rounded to a whole number (0 when nothing applies).
- Created By and Created On are set to the current user and time on first save.
- After save of a non-template program the controller loads the linked Audit Engagement and saves it again (it assigns a program status of Completed at 100 percent, In Progress above 0 and Not Started otherwise, but Audit Engagement has no program status field, so only the engagement validation runs again).
- Whitelisted `create_program_from_template(template_name, engagement_name)` copies a template into a new program for the engagement: name `<template name> - <engagement title>`, same audit type and objectives, procedures with status Not Started, and the risk areas; it then writes the new program into the engagement's Audit Program Reference. It raises `Selected program is not a template` for a non-template source. > **Unverified:** the function also reads a `bc_data_source` value from each template procedure and Audit Procedure has no field with that name; confirm on your site before relying on it for templates that contain procedures.
- Whitelisted `create_default_program_templates()` creates ten templates by name when they do not exist: Inventory, Cash & Bank, Sales & Receivables, Purchases & Payables, Payroll, Fixed Assets, Revenue, Procurement, IT General Controls and Compliance (Kenya Regulations). Starter procedures (number, section, description, type, assertion) are defined for audit types Inventory, Cash, Sales, Procurement, IT and Compliance only; Program Procedures is a required table.
- Whitelisted `duplicate_program(source_program_id, new_name)` copies a program (default name `<name> (Copy)`) as a non-template with all procedures reset to Not Started and the risk areas. The copy is not given an Engagement Reference, so the non-template rule `Non-template programs must have an engagement reference` applies when it is saved.
- Whitelisted `get_program_progress(program_id)` is meant to return total, completed, in progress, not started, not applicable and completion rate. Read the same figures from the form's progress fields.

> **Unverified:** `get_program_progress` was read from the source and not run on a site.

## Related pages

- [Reference index](README.md)
