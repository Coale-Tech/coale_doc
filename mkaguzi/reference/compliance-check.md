---
title: Compliance Check
order: 310
---

A Compliance Check records one assessment of one [Compliance Requirement](compliance-requirement.md): whether the organisation is Compliant, Non-Compliant, Partially Compliant or the requirement is Not Applicable, how severe any gap is, the evidence and findings behind the result, and the remediation that follows. Compliance officers and auditors create it each time a requirement is tested; it is submittable, so a submitted check is the signed-off result. Number cards, the Compliance Status chart, the Board Report compliance score and the Compliance Agent all read their figures from this DocType.

**Module:** Audit. **Kind:** submittable, tracks changes, import allowed.

![Compliance Check list view with a sample record](../images/compliance-check-01-list.png)

![Compliance Check form, Details tab with sample data](../images/compliance-check-02-form.png)

## Naming

Naming series (`naming_series` field), default `COMP-CHK-.YYYY.-`.

Title field: `compliance_requirement`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Naming Series** | `naming_series` | Select | v |  | `COMP-CHK-.YYYY.-` | Series `COMP-CHK-.YYYY.-` produces the document name. |
| **Compliance Requirement** | `compliance_requirement` | Link | v |  | -> [Compliance Requirement](compliance-requirement.md) | Mandatory link; the requirement name is also used as the title of the check in lists. List view. |
| **Check Date** | `check_date` | Date | v | `Today` |  | List view. |
| **Status** | `status` | Select | v | `Not Applicable` | `Compliant`, `Non-Compliant`, `Partially Compliant`, `Not Applicable` | Defaults to Not Applicable; the Non-Compliant Checks and Overdue Compliance Checks number cards, the Compliance Status chart and the API summaries all group on this field. List view. |
| **Severity** | `severity` | Select |  | `Medium` | `High`, `Medium`, `Low` | Defaults to Medium and is reset to Low for Compliant or Not Applicable checks that have no findings or gap description. |
| **Verified By (Agent)** | `verified_by` | Link | v |  | -> [Agent Configuration](agent-configuration.md) | Mandatory link to an Agent Configuration record; the API methods that create checks put the agent_config argument here. |
| **Due Date** | `due_date` | Date | v |  |  | Mandatory; drives the overdue warnings, the Overdue Compliance Checks card and the default Remediation Due Date. |
| **Completed Date** | `completed_date` | Date |  |  |  | Set by the Mark Compliant button, by the form script when Status becomes Compliant, and by the update_compliance_status method for Compliant and Partially Compliant; also used to suppress the overdue indicator. |

### Findings - Findings and Evidence

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Findings** | `findings` | Text |  |  |  |  |
| **Evidence** | `evidence` | Text |  |  |  |  |
| **Gap Description** | `gap_description` | Text |  |  |  | Together with Findings, decides whether severity is cleared for Compliant and Not Applicable checks. |

### Remediation - Remediation Plan

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Remediation Plan** | `remediation_plan` | Text |  |  |  |  |
| **Remediation Owner** | `remediation_owner` | Link |  |  | -> `User` | Defaults to the user who saves the check when status is Non-Compliant or Partially Compliant. |
| **Remediation Due Date** | `remediation_due_date` | Date |  |  |  | Defaults to Check Date + 30 days when empty and Due Date is set. |
| **Actual Completion Date** | `actual_completion_date` | Date |  |  |  | Free date for the real remediation completion; no controller reads or sets it. |

### Requirement - Requirement Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Requirement Description** | `requirement_description` | Text |  |  |  | Read-only copy of the requirement's Description, fetched from the linked requirement. Read-only. Fetched from `compliance_requirement.description`. |
| **Control Reference** | `control_reference` | Data |  |  |  | Read-only copy of the requirement's Regulation Reference. Read-only. Fetched from `compliance_requirement.regulation_reference`. |
| **Compliance Framework** | `compliance_framework` | Data |  |  |  | Read-only copy of the requirement's Regulatory Body; get_compliance_summary_by_framework groups on it and reports `Unassigned` when it is empty. Read-only. Fetched from `compliance_requirement.regulatory_body`. |
| **Amended From** | `amended_from` | Link |  |  | -> [Compliance Check](compliance-check.md) | Set by Frappe when a cancelled check is amended. Read-only. Not copied. |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v |  |  | v | v | v |
| Audit Manager | v | v | v |  | v |  |  | v | v | v |
| Auditor | v |  |  |  |  |  |  | v | v | v |
| Compliance Officer | v | v |  |  |  |  |  | v | v | v |

## Linked DocTypes

- [Compliance Requirement](compliance-requirement.md): via `compliance_requirement`
- [Agent Configuration](agent-configuration.md): via `verified_by`
- `User` (stock Frappe/ERPNext DocType): via `remediation_owner`
- [Compliance Check](compliance-check.md): via `amended_from`

## Behaviour

- On every save the controller runs these checks in order: the linked requirement must exist (`Compliance Requirement {0} does not exist`), date warnings, status/severity warnings, default of Check Date, and auto-filled remediation details.
- If Due Date is earlier than today, Completed Date is empty and Status is neither Compliant nor Partially Compliant, a transient orange alert `Warning: Due date is in the past` is shown. The save is not blocked.
- If Completed Date is later than Due Date, an orange alert `Warning: Completion date is after due date` is shown. The save is not blocked.
- If Status is Non-Compliant and Severity is Low, an orange alert `Warning: Non-Compliant status typically requires High or Medium severity` is shown. The same text is shown when you change Severity to Low on the form while Status is Non-Compliant.
- If Status is Compliant or Not Applicable and both Findings and Gap Description are empty, Severity is reset to Low.
- Check Date defaults to today when empty.
- When Status is Non-Compliant or Partially Compliant, empty remediation fields are filled automatically: Remediation Plan becomes `Develop and implement corrective actions to address compliance gaps.`, Remediation Owner becomes the user saving the record, and Remediation Due Date becomes Check Date plus 30 days (only when Due Date is set). Existing values are never overwritten.
- The form script does the same fill as soon as you change Status to Non-Compliant or Partially Compliant, and sets Completed Date to today when you change Status to Compliant and Completed Date is empty.
- On submit the controller calls `update_compliance_status` and `create_notifications`. Both methods exist as placeholders: they do not change the requirement and do not send any notification or email.
- Form buttons: on a submitted check whose Status is not Compliant, `Mark Compliant` (under the Status group) sets Status to Compliant and Completed Date to today and saves the document. `View Requirement` (under the Actions group) opens the linked Compliance Requirement.
- The form colours the Severity text (High red, Medium orange, Low green), shows a status indicator (Compliant green, Non-Compliant red, Partially Compliant orange, Not Applicable grey) and, when Due Date has passed and Completed Date is empty, turns the primary action into a red `Overdue` button.
- When you pick a requirement the form script calls `mkaguzi.doctype.compliance_check.compliance_check.get_compliance_requirement_details` and refreshes the fields. Requirement Description, Control Reference and Compliance Framework are filled by the DocType's own fetch rules (read-only mirrors of the requirement's Description, Regulation Reference and Regulatory Body).
- Whitelisted methods in the controller module `mkaguzi.audit.doctype.compliance_check.compliance_check`: `get_compliance_requirement_details`, `create_compliance_check`, `get_pending_compliance_checks`, `get_overdue_compliance_checks`, `get_compliance_summary_by_framework`, `update_compliance_status` and `schedule_compliance_checks`. Each checks DocType permission with `frappe.has_permission(..., throw=True)`; see the API reference for arguments and return values.
- Status and Completed Date are not marked Allow on Submit, so Frappe's standard rule for changing fields after submission applies to them on a submitted check. Make the status change before submitting, or cancel and amend.
- A check created by `create_compliance_check` or `schedule_compliance_checks` starts with Status `Not Applicable` and Severity `Medium`, Check Date today and Due Date 30 days ahead unless another due date or number of days is passed.
- Permissions: System Manager (full including delete), Audit Manager (create, write, submit, no delete), Auditor (read-only with export/print/email), Compliance Officer (read and write; cannot create or submit).

## Related pages

- [Reference index](README.md)
