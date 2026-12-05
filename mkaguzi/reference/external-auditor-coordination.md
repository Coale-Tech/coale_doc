---
title: External Auditor Coordination
order: 380
---

An External Auditor Coordination record tracks internal audit's liaison with an external audit firm or examining body: the engagement period and milestones, external contacts, scope, whether internal audit will rely on the external work, document requests, findings raised and the fee. The internal lead uses it to keep requests on time and to document the reliance decision before it is approved.

**Module:** Audit. **Kind:** submittable, tracks changes.

![External Auditor Coordination list view with a sample record](../images/external-auditor-coordination-01-list.png)

![External Auditor Coordination form, Details tab with sample data](../images/external-auditor-coordination-02-form.png)

## Naming

Naming series (`naming_series` field), default `IIA-EXT-.YYYY.-.####`.

Search fields: `coordination_title,external_firm,audit_type,status`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select | v | `IIA-EXT-.YYYY.-.####` | `IIA-EXT-.YYYY.-.####` | Series `IIA-EXT-.YYYY.-.####` (mandatory, defaulted). |
| **Coordination Title** | `coordination_title` | Data | v |  |  | List view. |
| **External Firm** | `external_firm` | Data | v |  |  | External audit firm or examining body Name of the audit firm or examining body. List view. List filter. |
| **Audit Type** | `audit_type` | Select | v |  | `Financial Statement Audit`, `Regulatory Examination`, `IT Audit`, `SOX Audit`, `Grant Audit`, `Tax Audit`, `ESG Assurance`, `Forensic Audit`, `Other` | Financial Statement Audit, Regulatory Examination, IT Audit, SOX Audit, Grant Audit, Tax Audit, ESG Assurance, Forensic Audit or Other. List view. List filter. |
| **Regulatory Body** | `regulatory_body` | Data |  |  |  | Regulatory body if applicable (e.g. Central Bank, SEC, Tax Authority) Free text (Data field), not linked to the Regulatory Body master. |
| **Fiscal Year** | `fiscal_year` | Link |  |  | -> `Fiscal Year` | List filter. |
| **Engagement Period Start** | `engagement_period_start` | Date | v |  |  |  |
| **Engagement Period End** | `engagement_period_end` | Date | v |  |  |  |
| **Status** | `status` | Select | v | `Planned` | `Planned`, `In Progress`, `Fieldwork`, `Reporting`, `Completed`, `Cancelled` | Planned, In Progress, Fieldwork, Reporting, Completed or Cancelled; set to Completed on submit. List view. List filter. |
| **Entry Meeting Date** | `entry_meeting_date` | Date |  |  |  |  |
| **Exit Meeting Date** | `exit_meeting_date` | Date |  |  |  |  |
| **Report Issued Date** | `report_issued_date` | Date |  |  |  |  |

### Details - Internal Coordination

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Internal Lead** | `internal_lead` | Link | v |  | -> `User` | Internal audit lead for this external coordination Mandatory user link; listed by get_active_coordinations. |
| **Internal Engagement Reference** | `internal_engagement_reference` | Link |  |  | -> [Audit Engagement](audit-engagement.md) | Linked internal audit engagement, if any Optional link to the related internal Audit Engagement. |
| **Coordination Notes** | `coordination_notes` | Text Editor |  |  |  |  |

### Details - External Contacts

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **External Contacts** | `external_contacts` | Table |  |  | -> `External Auditor Contact` (child table) |  |

### Scope & Approach - Scope & Approach

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Audit Scope** | `audit_scope` | Text Editor | v |  |  |  |
| **Key Areas Covered** | `key_areas_covered` | Text Editor |  |  |  |  |
| **Methodology Notes** | `methodology_notes` | Text Editor |  |  |  |  |
| **Materiality Threshold** | `materiality_threshold` | Currency |  |  |  | Currency value recorded for reference. |

### Reliance - Reliance Assessment

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Reliance Planned** | `reliance_planned` | Check |  | `0` |  | Internal audit plans to rely on external work Must be ticked before Reliance Approved can be ticked. |
| **Reliance Approved** | `reliance_approved` | Check |  | `0` |  | Blocked unless Reliance Planned is ticked. |
| **Reliance Evaluation** | `reliance_evaluation` | Select |  | `Not Assessed` | `Not Assessed`, `High Reliance`, `Moderate Reliance`, `Limited Reliance`, `No Reliance` | Not Assessed, High, Moderate, Limited or No Reliance; Not Assessed with Reliance Planned raises a message. |
| **Reliance Rationale** | `reliance_rationale` | Text Editor |  |  |  |  |
| **Independence Verified** | `independence_verified` | Check |  | `0` |  |  |
| **Competence Verified** | `competence_verified` | Check |  | `0` |  |  |

### Reliance - Document Requests

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Document Requests** | `document_requests` | Table |  |  | -> `External Audit Document Request` (child table) | Rows move to Overdue automatically on save when past their Required By date. |

### Outcomes & Fees - Findings & Outcomes

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **External Findings Count** | `external_findings_count` | Int |  |  |  | Count of findings raised by external auditors Entered manually; not calculated. |
| **Material Findings Count** | `material_findings_count` | Int |  |  |  | Entered manually; not calculated. |
| **Management Letter Received** | `management_letter_received` | Check |  | `0` |  |  |
| **Findings Shared with Internal** | `findings_shared_with_internal` | Check |  | `0` |  | External findings reviewed/incorporated by internal audit |
| **Findings Summary** | `findings_summary` | Text Editor |  |  |  |  |

### Outcomes & Fees - Fees & Logistics

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Audit Fee** | `audit_fee` | Currency |  |  |  | Fee in the currency chosen in Currency. |
| **Currency** | `currency` | Link |  |  | -> `Currency` |  |
| **Engagement Letter Attached** | `engagement_letter_attached` | Check |  | `0` |  |  |
| **Amended From** | `amended_from` | Link |  |  | -> [External Auditor Coordination](external-auditor-coordination.md) | Set by Frappe when a cancelled record is amended. Read-only. Not copied. |

## Child tables

### External Auditor Contact

Child table in field `external_contacts` (**External Contacts**).

One row in the External Contacts table of an [External Auditor Coordination](external-auditor-coordination.md) record: a person at the external firm with role, email and phone. Is Primary marks the main contact.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Contact Name** | `contact_name` | Data | v |  |  | List view. |
| **Role** | `role` | Select |  |  | `Engagement Partner`, `Manager`, `Senior`, `Staff`, `Quality Reviewer`, `IT Specialist`, `Forensic Specialist`, `Other` | List view. |
| **Email** | `email` | Data |  |  | Email | List view. |
| **Phone** | `phone` | Data |  |  |  |  |
| **Is Primary** | `is_primary` | Check |  | `0` |  | Marks the main contact; nothing enforces that only one row is primary. |
| **Notes** | `notes` | Small Text |  |  |  |  |

### External Audit Document Request

Child table in field `document_requests` (**Document Requests**).

One row in the Document Requests table of an [External Auditor Coordination](external-auditor-coordination.md) record: a document the external auditors asked for, who must supply it, the dates and the status.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Document Description** | `document_description` | Small Text | v |  |  | List view. |
| **Requested Date** | `requested_date` | Date | v |  |  | List view. |
| **Required By** | `required_by` | Date |  |  |  | Deadline used to mark the row Overdue. List view. |
| **Requested By Role** | `requested_by_role` | Select |  |  | `Engagement Partner`, `Manager`, `Senior`, `Other` |  |
| **Internal Provider** | `internal_provider` | Link |  |  | -> `User` | User responsible for supplying the document. List view. |
| **Status** | `status` | Select |  | `Pending` | `Pending`, `In Progress`, `Provided`, `Declined`, `Overdue` | Pending, In Progress, Provided, Declined or Overdue; Overdue is set automatically on save of the parent. List view. |
| **Provided Date** | `provided_date` | Date |  |  |  |  |
| **Notes** | `notes` | Small Text |  |  |  |  |

- A row with status Pending or In Progress and a Required By date before today is changed to Overdue when the parent is saved.

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| Chief Audit Executive | v | v | v | v | v | v | v | v | v | v |
| Audit Manager | v | v | v |  | v | v | v | v | v | v |
| Audit Committee Member | v |  |  |  |  |  |  | v |  | v |
| Quality Reviewer | v | v |  |  |  |  |  | v | v | v |
| Auditor | v |  |  |  |  |  |  | v | v | v |
| System Manager | v | v | v | v | v | v | v | v | v | v |

## Linked DocTypes

- `Fiscal Year` (stock Frappe/ERPNext DocType): via `fiscal_year`
- `User` (stock Frappe/ERPNext DocType): via `internal_lead`, `External Audit Document Request.internal_provider`
- [Audit Engagement](audit-engagement.md): via `internal_engagement_reference`
- `Currency` (stock Frappe/ERPNext DocType): via `currency`
- [External Auditor Coordination](external-auditor-coordination.md): via `amended_from`

## Behaviour

- Validation: `Engagement Period End cannot be before Period Start` blocks the save.
- Validation: ticking Reliance Approved without Reliance Planned blocks the save with `Cannot approve reliance without first planning reliance`.
- If Reliance Planned is ticked and Reliance Evaluation is `Not Assessed`, the alert `Reliance planned but reliance evaluation is Not Assessed.` is shown and the save continues.
- On every save, each row in Document Requests whose Status is `Pending` or `In Progress` and whose Required By date is before today is changed to `Overdue`. The change is made when the document is saved; nothing runs on a schedule, so a row only becomes Overdue the next time someone saves the document.
- On submit, Status is set to `Completed` directly in the database.
- `get_active_coordinations(fiscal_year=None)` is a whitelisted function that lists coordinations whose status is not Completed or Cancelled, ordered by engagement period end. See the API reference.
- There is no form script, workflow or notification on this DocType, and the Management Letter Received, Findings Shared with Internal, Independence Verified, Competence Verified and Engagement Letter Attached ticks are records only.
- Permissions: Chief Audit Executive and System Manager (create, write, submit, cancel, amend, delete), Audit Manager (same without delete), Quality Reviewer (read and write), Auditor (read, report, export, print), Audit Committee Member (read, report, print).

## Related pages

- [Reference index](README.md)
