---
title: Regulatory Framework Manager
order: 320
---

A Regulatory Framework Manager record describes one regulatory or standards framework the organisation tracks (for example a data-protection law or an international standard): its version, effective date, status, requirements, responsible parties, milestones and review cycle. It calculates a compliance score from its requirement table, keeps a short version history, can raise configured alerts, and can produce a gap analysis, trend and export. Compliance officers and audit managers use it as the framework-level view above individual [Compliance Requirement](compliance-requirement.md) records.

**Module:** Compliance. **Kind:** tracks changes.

![Regulatory Framework Manager list view with a sample record](../images/regulatory-framework-manager-01-list.png)

![Regulatory Framework Manager form, Details tab with sample data](../images/regulatory-framework-manager-02-form.png)

## Naming

Naming series (`naming_series` field), default `IIA-RFM-.####`.

Title field: `framework_name`.

Search fields: `framework_name,framework_type,status`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select |  |  | `IIA-RFM-.####` | Set once. |
| **Framework ID** | `framework_id` | Data |  |  |  | Read-only; generated as RFM-TYPE-random when empty. Read-only. Not copied. List view. |
| **Framework Name** | `framework_name` | Data | v |  |  | List view. |
| **Regulatory Body** | `regulatory_body` | Link |  |  | -> [Regulatory Body](regulatory-body.md) | Link to the Regulatory Body master (name, website, description); informational on this form. List view. |
| **Framework Type** | `framework_type` | Select | v |  | `Financial Regulation`, `Data Protection`, `Industry Specific`, `International Standard`, `Corporate Governance`, `Risk Management`, `Environmental`, `Health & Safety`, `Custom` | Mandatory; the first three letters feed the generated Framework ID. List view. |
| **Description** | `description` | Text |  |  |  |  |
| **Version** | `version` | Data |  | `1.0` |  | Defaults to 1.0; changing it makes the next save add a Version History entry. |
| **Effective Date** | `effective_date` | Date | v |  |  | Mandatory; compared with today when Status is Active. |
| **Status** | `status` | Select |  | `Draft` | `Draft`, `Active`, `Under Review`, `Deprecated`, `Archived` | Draft, Active, Under Review, Deprecated or Archived; alert rules run only while Active. List view. |
| **Priority Level** | `priority_level` | Select |  | `Medium` | `Critical`, `High`, `Medium`, `Low` | Critical, High, Medium or Low; informational. |

### Details - Framework Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Scope and Applicability** | `scope_and_applicability` | Text Editor |  |  |  |  |
| **Key Requirements** | `key_requirements` | Text Editor |  |  |  |  |
| **Compliance Obligations** | `compliance_obligations` | Text Editor |  |  |  |  |
| **Reporting Requirements** | `reporting_requirements` | Text Editor |  |  |  |  |
| **Documentation Requirements** | `documentation_requirements` | Text Editor |  |  |  |  |
| **Audit Requirements** | `audit_requirements` | Text Editor |  |  |  |  |

### Requirements - Requirements

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Requirements Table** | `requirements_table` | Table |  |  | -> `Regulatory Requirement` (child table) | Source of the compliance score and the gap analysis. |

### Requirements - Implementation

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Implementation Status** | `implementation_status` | Select |  | `Not Started` | `Not Started`, `Planning`, `In Progress`, `Partially Implemented`, `Fully Implemented`, `Under Review` | Set manually or in bulk with bulk_update_compliance_status. List view. |
| **Compliance Score** | `compliance_score` | Percent |  |  |  | Percentage of requirement rows marked Compliant; read-only. Read-only. |
| **Gap Analysis** | `gap_analysis` | Text Editor |  |  |  | Filled by generate_gap_analysis_report with a JSON document. |
| **Implementation Plan** | `implementation_plan` | Text Editor |  |  |  |  |
| **Responsible Parties** | `responsible_parties` | Table |  |  | -> `Framework Responsible Party` (child table) |  |
| **Timeline** | `timeline` | Table |  |  | -> `Framework Timeline` (child table) |  |

### Configuration - Configuration

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Monitoring Configuration** | `monitoring_config` | JSON |  |  |  | JSON text; validated on save, not otherwise read by the controller. |
| **Alerts Configuration** | `alerts_config` | JSON |  |  |  | JSON text with an alerts list evaluated after save while Status is Active. |
| **Integration Configuration** | `integration_config` | JSON |  |  |  | JSON text; validated on save, not otherwise read. |
| **Change Management** | `change_management` | JSON |  |  |  | JSON text; validated on save, not otherwise read. |
| **Version History** | `version_history` | JSON |  |  |  | JSON list maintained by the controller (last 10 entries). |
| **Attachments** | `attachments` | Attach |  |  |  |  |

### Audit - Audit Information

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Created By** | `created_by` | Link |  |  | -> `User` | Set once to the first saving user. Read-only. |
| **Created On** | `created_on` | Datetime |  |  |  | Set once to the first save time. Read-only. |
| **Modified By** | `modified_by` | Link |  |  | -> `User` | Overwritten with the saving user on every save. Read-only. |
| **Modified On** | `modified_on` | Datetime |  |  |  | Overwritten with the save time on every save. Read-only. |
| **Last Reviewed** | `last_reviewed` | Date |  |  |  | Read-only date; used only in the review date comparison. Read-only. |
| **Next Review Date** | `next_review_date` | Date |  |  |  | Must be after Last Reviewed when both are set; feeds the days_to_expiry alert metric. |
| **Performance Metrics** | `performance_metrics` | JSON |  |  |  | JSON text; validated on save, not otherwise read. |

## Child tables

### Regulatory Requirement

Child table in field `requirements_table` (**Requirements Table**).

One row in the Requirements Table of a [Regulatory Framework Manager](regulatory-framework-manager.md) record: a requirement of the framework with its type, priority, compliance status and evidence. These rows drive the framework's compliance score and gap analysis.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Requirement** | `requirement_name` | Data | v |  |  | List view. |
| **Type** | `requirement_type` | Data |  |  |  | List view. |
| **Compliance Status** | `compliance_status` | Select |  | `Not Assessed` | `Not Assessed`, `Compliant`, `Partially Compliant`, `Non-Compliant` | Not Assessed, Compliant, Partially Compliant or Non-Compliant; defaults to Not Assessed. List view. |
| **Priority** | `priority` | Select |  | `Medium` | `Critical`, `High`, `Medium`, `Low` | Critical, High, Medium or Low; included in the gap analysis. List view. |
| **Description** | `description` | Small Text |  |  |  |  |
| **Compliance Evidence** | `compliance_evidence` | Small Text |  |  |  |  |

- Rows with Compliance Status `Compliant` count towards the parent's Compliance Score; Not Assessed, Partially Compliant and Non-Compliant rows are listed as gaps.

### Framework Responsible Party

Child table in field `responsible_parties` (**Responsible Parties**).

One row in the Responsible Parties table of a [Regulatory Framework Manager](regulatory-framework-manager.md) record: a person or team responsible for the framework, with role and contact details.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Responsible Party** | `responsible_party` | Data | v |  |  | List view. |
| **Role** | `role` | Data |  |  |  | List view. |
| **Contact Info** | `contact_info` | Data |  |  |  | Free text contact detail included in the framework export. List view. |

### Framework Timeline

Child table in field `timeline` (**Timeline**).

One row in the Timeline table of a [Regulatory Framework Manager](regulatory-framework-manager.md) record: an implementation milestone with due date and status (Pending, In Progress or Completed).

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Milestone** | `milestone` | Data | v |  |  | List view. |
| **Due Date** | `due_date` | Date |  |  |  | List view. |
| **Status** | `status` | Select |  | `Pending` | `Pending`, `In Progress`, `Completed` | Pending, In Progress or Completed; defaults to Pending. List view. |
| **Description** | `description` | Small Text |  |  |  |  |

- Rows with a Due Date before today and a status other than Completed are counted by the `overdue_milestones` alert metric when the framework's alert rules are evaluated.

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

- [Regulatory Body](regulatory-body.md): via `regulatory_body`
- `User` (stock Frappe/ERPNext DocType): via `created_by`, `modified_by`

## Behaviour

- On every save the controller runs: ID generation, default values, JSON validation, date validation and the compliance score calculation.
- If Framework ID is empty it becomes `RFM-<first three letters of Framework Type in capitals>-<six random hex characters>`, for example `RFM-DAT-3fa91c` (`GEN` when no type is chosen).
- Created By is set to the saving user and Created On to the current time when empty. Modified By and Modified On are overwritten with the saving user and time on every save. Status defaults to `Draft` and Version to `1.0` when empty.
- The fields Monitoring Configuration, Alerts Configuration, Integration Configuration, Change Management, Version History and Performance Metrics must contain valid JSON when filled. An invalid value stops the save with `<Field Name> must be valid JSON`, where the name is the fieldname with underscores replaced by spaces and capitalised, for example `Monitoring Config must be valid JSON`, `Alerts Config must be valid JSON` or `Performance Metrics must be valid JSON`.
- If Next Review Date and Last Reviewed are both set and Next Review Date is not later than Last Reviewed, the save is blocked with `Next Review Date must be after Last Reviewed Date`. Last Reviewed is a read-only field.
- If Status is Active and Effective Date is before today, the message `Framework is active but effective date is in the past` is shown. The save is not blocked.
- Compliance Score is the percentage of Requirements Table rows whose Compliance Status is `Compliant`, recalculated on every save when the table has rows. Rows with `Not Assessed`, `Partially Compliant` and `Non-Compliant` count against the score. If the table is empty the score is not recalculated.
- After each save the version history is updated: when the history is empty, or its last entry has a different version number than the current Version, an entry `{version, changed_on, changed_by, status, effective_date, changes: "Framework updated"}` is appended, and only the last 10 entries are kept. Change the Version field to create a new entry; saving with the same version adds nothing.
- After each save, if Status is `Active`, the alert rules in Alerts Configuration are evaluated. The JSON must look like `{"alerts": [{"type": "email" or "notification", "message": "...", "recipients": ["user@example.com"], "condition": {"metric": "compliance_score", "operator": ">=", "value": 80}}]}`. Supported metrics are `compliance_score`, `days_to_expiry` (days from today to Next Review Date, 999 when it is empty), `non_compliant_requirements` (rows not Compliant) and `overdue_milestones` (timeline rows past their due date and not Completed). Supported operators are `>`, `<`, `>=`, `<=` and `==`; the default operator is `>` and the default value is 0. An unknown metric evaluates to 0.
- When a rule's condition is true, an alert of type `email` sends an email with the subject `Regulatory Framework Alert: <Framework Name>` to the listed recipients, and an alert of type `notification` (the default type) inserts a Notification Log for each listed user with the subject `Framework Alert: <Framework Name>`. Alerts fire on every save while the condition holds; there is no de-duplication. Errors in this step are written to the error log and do not block the save.
- `generate_gap_analysis_report` builds a JSON report of all requirement rows that are not Compliant (requirement, current status, gap description, priority, estimated effort), with totals, stores it in Gap Analysis and saves the document. Gap Description and Estimated Effort are read from the row when present; the Regulatory Requirement table itself has the columns Requirement, Type, Compliance Status, Priority, Description and Compliance Evidence.
- `get_compliance_trends(months=12)` returns, per calendar month, the average score and number of [Compliance Check](compliance-check.md) records whose requirement's Regulatory Body equals this framework's Framework Name. Scoring is Compliant 100, Partially Compliant 50, anything else 0; Not Applicable checks are excluded.
- `export_framework_data` returns framework info, requirements, implementation status, gap analysis, responsible parties and timeline as JSON text (or a dictionary when the format is not `json`).
- Whitelisted module functions: `create_framework_from_template`, `get_framework_templates`, `bulk_update_compliance_status` and `generate_compliance_report`. See the API reference.
- The DocType has no client script, workflow or scheduled job; the review dates are informational and no reminder is sent when they pass.
- Permissions: Chief Audit Executive and System Manager (full including delete), Compliance Officer and Audit Manager (create and write), Auditor (read, export, print, email), Audit Committee Member (read and print).

## Related pages

- [Reference index](README.md)
