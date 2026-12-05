---
title: Compliance Checklist
order: 300
---

A Compliance Checklist is one filing period's to-do list of statutory and regulatory obligations. When you save a new checklist with no rows it copies every active [Compliance Requirement](compliance-requirement.md) into the item table, works out each due date, and from then on keeps a completion summary and a list of overdue and due-soon alerts. Compliance officers use it for recurring monthly returns, with review and approval recorded at the bottom.

**Module:** Compliance. **Kind:** tracks changes.

![Compliance Checklist list view with a sample record](../images/compliance-checklist-01-list.png)

![Compliance Checklist form, Details tab with sample data](../images/compliance-checklist-02-form.png)

## Naming

Naming rule `By "Naming Series" field`.

Title field: `checklist_id`.

Search fields: `compliance_period,period_type`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select |  |  | `IIA-CC-.YYYY.-.####` | Set once. |
| **Checklist ID** | `checklist_id` | Data |  |  |  | Read-only identifier generated as CC-year-month-sequence when empty. Read-only. Not copied. List view. |
| **Compliance Period** | `compliance_period` | Link |  |  | -> [Data Period](data-period.md) | Link to a Data Period record; Reference information; no automatic action depends on it. List view. |
| **Period Type** | `period_type` | Select | v |  | `Monthly`, `Quarterly`, `Annual` | Monthly, Quarterly or Annual; only Monthly checklists get calculated due dates. List view. List filter. |
| **Period Month** | `period_month` | Data |  |  |  | Text in YYYY-MM format; the due date calculation depends on this exact format. |
| **Fiscal Year** | `fiscal_year` | Link |  |  | -> `Fiscal Year` | Optional link to a Fiscal Year; stored for reference. List filter. |
| **Checklist Items** | `checklist_items` | Table | v |  | -> `Checklist Item` (child table) |  |

### Summary - Summary

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Total Requirements** | `total_requirements` | Int |  |  |  | Row count of Checklist Items, recalculated on save. Read-only. List view. |
| **Completed Requirements** | `completed_requirements` | Int |  |  |  | Rows with status Completed or Filed. Read-only. List view. |
| **Overdue Requirements** | `overdue_requirements` | Int |  |  |  | Rows whose status is literally Overdue; the status is not set automatically. Read-only. |
| **Completion Percent** | `completion_percent` | Percent |  |  |  | completed_requirements / total_requirements x 100. Read-only. List view. |

### Alerts - Alerts

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Alerts** | `alerts` | Table |  |  | -> `Compliance Alert` (child table) | Fully regenerated on every save; do not edit by hand. |

### Approval - Approval

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Prepared By** | `prepared_by` | Link |  |  | -> `User` | Set to the creating user when empty. Read-only. |
| **Reviewed By** | `reviewed_by` | Link |  |  | -> `User` | Manual field; no controller acts on it. |
| **Approved By** | `approved_by` | Link |  |  | -> `User` | Manual field; no controller acts on it. |

## Child tables

### Checklist Item

Child table in field `checklist_items` (**Checklist Items**).

One row in the Checklist Items table of a [Compliance Checklist](compliance-checklist.md): one [Compliance Requirement](compliance-requirement.md) for the period, with due date, status, filing and payment references, supporting documents and verification details.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Requirement** | `requirement` | Link | v |  | -> [Compliance Requirement](compliance-requirement.md) | List view. |
| **Regulatory Body** | `regulatory_body` | Data |  |  |  | Read-only copy of the requirement's Regulatory Body, filled when the row is generated. Read-only. List view. |
| **Description** | `description` | Data |  |  |  | Read-only; filled with the requirement name when the row is generated. Read-only. |
| **Due Date** | `due_date` | Date |  |  |  | List view. |
| **Status** | `status` | Select | v |  | `Not Started`, `In Progress`, `Completed`, `Filed`, `Overdue`, `Not Applicable` | Not Started, In Progress, Completed, Filed, Overdue or Not Applicable; Overdue must be set manually. List view. |
| **Completion Date** | `completion_date` | Date |  |  |  | Filled with today's date on save when the status is Completed or Filed and the field is empty. |
| **Completed By** | `completed_by` | Link |  |  | -> `User` | Filled with the saving user when the status is Completed or Filed and the field is empty. |
| **Reference No** | `reference_no` | Data |  |  |  |  |
| **Amount Paid** | `amount_paid` | Currency |  |  |  |  |
| **Payment Date** | `payment_date` | Date |  |  |  |  |
| **Payment Reference** | `payment_reference` | Data |  |  |  |  |
| **Supporting Documents** | `supporting_documents` | Attach |  |  |  |  |
| **Notes** | `notes` | Text |  |  |  |  |
| **Verification Status** | `verification_status` | Select |  |  | `Not Verified`, `Verified`, `Issues Found` | Not Verified, Verified or Issues Found; manual review marker. |
| **Verified By** | `verified_by` | Link |  |  | -> `User` |  |
| **Verification Date** | `verification_date` | Date |  |  |  |  |
| **Verification Notes** | `verification_notes` | Text |  |  |  |  |

- The parent copies Requirement, Regulatory Body, Description, Due Date and status Not Started into new rows, and fills Completion Date and Completed By when a row is Completed or Filed.
- Status values are Not Started, In Progress, Completed, Filed, Overdue and Not Applicable. Completed and Filed count towards the checklist's completion percentage; Overdue counts towards the overdue total.

### Compliance Alert

Child table in field `alerts` (**Alerts**).

One row in the Alerts table of a [Compliance Checklist](compliance-checklist.md): a generated warning that a requirement is overdue or due soon, with its message and severity. Rows are rebuilt on every save of the checklist.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Requirement** | `requirement` | Link | v |  | -> [Compliance Requirement](compliance-requirement.md) |  |
| **Alert Type** | `alert_type` | Select | v |  | `Due Soon`, `Overdue`, `Missing Data` | Due Soon, Overdue or Missing Data; the checklist generates only Due Soon and Overdue. |
| **Alert Message** | `alert_message` | Text | v |  |  |  |
| **Severity** | `severity` | Select | v |  | `Critical`, `High`, `Medium`, `Low` | Critical, High, Medium or Low; generated alerts are Critical for Overdue and High for Due Soon. |

- The checklist deletes and recreates all alert rows when it is saved: Overdue alerts are Critical, Due Soon alerts (item due within 7 days and Not Started) are High.

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| Chief Audit Executive | v | v | v | v | v | v | v |
| Compliance Officer | v | v | v |  | v | v | v |
| Audit Manager | v | v | v |  | v | v | v |
| Auditor | v |  |  |  | v | v | v |
| Audit Committee Member | v |  |  |  | v |  | v |
| System Manager | v | v | v | v | v | v | v |

## Linked DocTypes

- [Data Period](data-period.md): via `compliance_period`
- `Fiscal Year` (stock Frappe/ERPNext DocType): via `fiscal_year`
- `User` (stock Frappe/ERPNext DocType): via `prepared_by`, `reviewed_by`, `approved_by`, `Checklist Item.completed_by`, `Checklist Item.verified_by`
- [Compliance Requirement](compliance-requirement.md): via `Checklist Item.requirement`, `Compliance Alert.requirement`

## Behaviour

- Naming: the controller `autoname` method builds the read-only Checklist ID as `CC-<year>-<month>-<4-digit sequence>` using today's date (for example `CC-2026-03-0001`), taking the highest existing number for the same year and month plus one. The document name itself follows the DocType's naming series `IIA-CC-.YYYY.-.####`.
- On save, if Checklist Items is empty it is filled with one row per Compliance Requirement where Is Active is ticked. Each row gets the requirement, its Regulatory Body, the requirement name as Description, status `Not Started` and a calculated due date. Because this happens before mandatory checks run, you can leave the table empty on a new checklist.
- Due date calculation: a due date is produced only when the requirement's Due Date Calculation is `Fixed Date` with a Fixed Due Day, the checklist's Period Type is `Monthly` and Period Month is in `YYYY-MM` form. The due date is then the Fixed Due Day of the month after Period Month (December rolls to January of the next year). In every other case the due date is left empty, including a Period Month that cannot be parsed.
- Summary fields are recalculated on every save: Total Requirements is the row count, Completed Requirements counts rows with status Completed or Filed, Overdue Requirements counts rows whose status is Overdue, and Completion Percent is completed divided by total times 100. Status Overdue is not set automatically; you or an integration set it on the row.
- Alerts are rebuilt from scratch on every save (existing alert rows are discarded). For each item with a Due Date: if the due date is before today and status is not Completed or Filed, an alert of type `Overdue`, severity `Critical` and message `Requirement '<description>' is overdue by <n> days` is added; if the item is Not Started and due within 0 to 7 days, an alert of type `Due Soon`, severity `High` and message `Requirement '<description>' is due in <n> days` is added.
- Prepared By is set to the saving user when empty.
- After each save, any row with status Completed or Filed and no Completion Date gets today's date and the saving user as Completed By.
- Whitelisted methods in `mkaguzi.compliance.doctype.compliance_checklist.compliance_checklist`: `create_monthly_checklist(period_month, fiscal_year=None)`, `get_checklist_summary(checklist_name)` and `update_item_status(checklist_name, item_name, status, notes=None)`. See the API reference.
- The DocType has no form script, workflow or notification; alerts are rows on the document and nobody is emailed.
- Permissions: Chief Audit Executive and System Manager (full including delete), Compliance Officer and Audit Manager (create and write, no delete), Auditor (read, export, print, email), Audit Committee Member (read and print).

## Related pages

- [Reference index](README.md)
