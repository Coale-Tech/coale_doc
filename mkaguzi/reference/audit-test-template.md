---
title: Audit Test Template
order: 90
---

An Audit Test Template is a reusable set of test procedures for a type of audit work (for example vouching, inventory count observation or user access review). Auditors maintain the library; engagements and Working Papers are created from it. Templates for ISA 500 to 530 audit procedures and a further set of workpaper templates are installed with the app.

**Module:** Mkaguzi. **Kind:** tracks changes.

![Audit Test Template list](../images/audit-test-template-01-list.png)

![Audit Test Template form](../images/audit-test-template-02-form.png)

## Naming

Naming rule `default`.

Title field: `template_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Template Name** | `template_name` | Data | v |  |  | Title of the template; seeded templates are matched by this name so re-seeding does not duplicate them. List view. |
| **Template Type** | `template_type` | Select | v |  | `Compliance Test`, `Substantive Test`, `Controls Test`, `Risk Assessment`, `Full Audit Program` | Maps to the Working Paper type on instantiation: Substantive Test to Substantive Test, Compliance Test and Controls Test to Test of Controls, Risk Assessment to Risk Assessment, otherwise Other. |
| **Audit Category** | `audit_category` | Select | v |  | `Financial`, `HR`, `Inventory`, `Procurement`, `Access`, `General` | Decides which engagements the template is copied to when fieldwork starts. |
| **Description** | `description` | Text |  |  |  |  |
| **Is Active** | `is_active` | Check |  | `1` |  | Required for instantiate_workpaper; not checked by the automatic creation at fieldwork. |
| **Created By** | `created_by` | Link |  |  | -> `User` | Set to the current user on first save. Read-only. |

### Details - Test Objectives

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Test Objectives** | `test_objectives` | Text Editor |  |  |  | Copied to the Objective field of Working Papers created from the template. |

### Details - Test Procedures

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Test Procedures** | `test_procedures` | Table |  |  | -> `Test Procedure` (child table) |  |

### Expected Results - Expected Results

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Expected Results** | `expected_results` | Text Editor |  |  |  | Copied to the Methodology field of Working Papers created from the template. |

### Expected Results - Risk & Controls

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Risk Assessment** | `risk_assessment` | Text Editor |  |  |  |  |
| **Control Objectives** | `control_objectives` | Text Editor |  |  |  | Copied to the Scope field of Working Papers created from the template. |
| **Test Frequency** | `test_frequency` | Select |  | `Annual` | `One-time`, `Quarterly`, `Semi-annual`, `Annual`, `As needed` |  |
| **Automated Testing** | `automated_testing` | Check |  |  |  | Stored for reference; no engine reads it. |
| **Approval Required** | `approval_required` | Check |  | `1` |  | Reference information; no automatic action depends on it. |

### Sampling & References - Sampling

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Sample Size Calculation** | `sample_size_calculation` | Text Editor |  |  |  |  |

### Sampling & References - Attachments & References

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Attachments** | `attachments` | Attach |  |  |  |  |
| **Change Log** | `change_log` | Text |  |  |  | Appended on every save with the time and user. Read-only. |

## Child tables

### Test Procedure

Child table in field `test_procedures` (**Test Procedures**).

A row on [Audit Test Template](audit-test-template.md) describing one test step: its name, description, expected result, method, sample size and estimated time.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Procedure Name** | `procedure_name` | Data | v |  |  |  |
| **Procedure Description** | `procedure_description` | Text | v |  |  |  |
| **Expected Result** | `expected_result` | Text |  |  |  |  |
| **Test Method** | `test_method` | Select |  |  | `Inspection`, `Observation`, `Inquiry`, `Re-performance`, `Analytical Review`, `Other` |  |
| **Sample Size** | `sample_size` | Data |  |  |  | Text; stored for reference, not used in a calculation. |
| **Risk Weight** | `risk_weight` | Int |  | `1` |  | Whole number, default 1; stored with the procedure and not used in a calculation. |
| **Automated** | `automated` | Check |  |  |  | Stored for reference; no engine runs the procedure. |
| **Estimated Time (minutes)** | `estimated_time` | Data |  |  |  | Text, in minutes; stored for reference. |

- The parent rejects a save when a row lacks a name or description.

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |
| Auditor | v | v | v | v | v | v | v |
| Accounts User | v |  |  |  |  |  |  |
| HR User | v |  |  |  |  |  |  |

## Linked DocTypes

- `User` (stock Frappe/ERPNext DocType): via `created_by`

## Behaviour

- Saving with no rows in the Test Procedures table is rejected with `At least one test procedure must be defined`.
- A procedure row missing its name or description is rejected with `All test procedures must have a name and description`.
- Every save appends a line `<timestamp>: Updated by <user>` to `change_log`.
- After save, `created_by` is set to the current user when blank.
- When an Audit Engagement moves to status Fieldwork and has no Working Papers yet, one draft Working Paper is created for each template whose category matches the engagement's audit type (Financial: Financial and General; IT: Access and General; Operational: General, Inventory and Procurement; Integrated: Financial, Access, General, Inventory, Procurement and HR; other types: General). The Working Paper lists the procedures as a numbered list, and the message `{0} draft Working Papers created from Audit Test Templates.` is shown. Inactive templates are not excluded.
- Whitelisted `mkaguzi.api.workpaper_templates.instantiate_workpaper(template_name, engagement_reference, title_suffix=None, assigned_to=None)` creates one Working Paper from an active template for a given engagement.
- Whitelisted `create_template_from_category(audit_category, template_type='Full Audit Program')` creates a template named `<category> <type> Template` from built-in definitions for Financial, HR, Inventory, Procurement and Access (three procedures each) or a generic definition for other categories. It requires create permission (`Not permitted` otherwise).
- Whitelisted `get_template_library()` returns active templates grouped by category. `duplicate_template(template_name, new_name)` copies a template under a new name.
- The fields Automated Testing, Sample Size Calculation and the per-procedure Automated flag are stored for reference; no engine runs a template automatically.
- The form has no custom buttons.

## Related pages

- [Reference index](README.md)
