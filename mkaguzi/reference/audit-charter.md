---
title: Audit Charter
order: 100
---

The Audit Charter is the formal document that sets out the internal audit function's purpose, authority, responsibility, reporting line, scope and independence, as required by the internal audit standards. The Chief Audit Executive maintains it and the Audit Committee approves it. Only one charter is Active at a time; earlier versions are kept as Superseded.

**Module:** Audit. **Kind:** tracks changes.

![Audit Charter list](../images/audit-charter-01-list.png)

![Audit Charter form](../images/audit-charter-02-form.png)

## Naming

Naming series (`naming_series` field), default `IIA-CHR-.YYYY.-`.

Title field: `charter_name`.

Search fields: `charter_name,status`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select | v | `IIA-CHR-.YYYY.-` | `IIA-CHR-.YYYY.-` |  |
| **Charter Name** | `charter_name` | Data |  |  |  | Read-only; fetched from the document name, and copied from the source charter by amend_charter. Read-only. Not copied. Fetched from `name`. List view. |
| **Version** | `version` | Data |  | `1.0` |  | Default 1.0; must be X.Y. |
| **Effective Date** | `effective_date` | Date | v |  |  | List view. |
| **Status** | `status` | Select |  | `Draft` | `Draft`, `Active`, `Expired`, `Superseded` | Draft, Active, Expired, Superseded; set to Active automatically on approval and to Superseded when another charter becomes Active or is amended. List view. List filter. |
| **Approval Status** | `approval_status` | Select |  |  | `Pending`, `Approved`, `Rejected` | Setting this to Approved on a Draft charter activates it on save. List filter. |
| **Approved By** | `approved_by` | Link |  |  | -> `User` | List filter. |
| **Approval Date** | `approval_date` | Date |  |  |  | Set to today on approval if empty. List view. |

### Charter Content - Charter Content

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Purpose Statement** | `purpose_statement` | Text Editor | v |  |  | Define the purpose of the internal audit function |
| **Authority Definition** | `authority_definition` | Text Editor | v |  |  | Define the authority granted to the internal audit function |
| **Responsibility Definition** | `responsibility_definition` | Text Editor | v |  |  | Define the responsibilities of the internal audit function |
| **Reporting Structure** | `reporting_structure` | Text Editor | v |  |  | Define reporting lines (e.g., to Audit Committee) |

### Scope & Standards - Scope and Standards

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Audit Scope** | `audit_scope` | Text Editor |  |  |  | Define the scope of audit activities |
| **Audit Objectives** | `audit_objectives` | Text |  |  |  | Key objectives of the internal audit function |
| **Independence Clause** | `independence_clause` | Text Editor |  |  |  | Statement of auditor independence and objectivity |

### Key Personnel - Key Personnel

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Chief Audit Executive** | `cae_name` | Link | v |  | -> `User` | List view. |
| **CAE Title** | `cae_title` | Data |  | `Chief Audit Executive` |  |  |
| **Audit Committee Chair** | `audit_committee_chair` | Link |  |  | -> `User` |  |
| **Review Schedule** | `review_schedule` | Data |  |  |  | e.g., Annually, Biennially Free text; defaults to Annually when empty and an Effective Date exists. |

### Compliance & History - Compliance and Standards

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Standard Compliance** | `standard_compliance` | Text Editor |  |  |  | Reference to IIA standards and other frameworks |
| **IIA Compliant** | `iiacompliant` | Check |  | `1` |  | Check box recording that the charter conforms to IIA standards; informational. |
| **Governance Framework** | `governance_framework` | Select |  |  | `IIA Standards`, `COSO`, `ISO 27001`, `SOC 2`, `Custom`, `Other` |  |
| **Additional Notes** | `additional_notes` | Text Editor |  |  |  |  |
| **Supporting Documents** | `attachments` | Attach |  |  |  |  |
| **Amended From** | `amended_from` | Link |  |  | -> [Audit Charter](audit-charter.md) | Read-only; set by amend_charter to the superseded charter. Read-only. |
| **Amendment Date** | `amendment_date` | Date |  |  |  | Read-only; set by amend_charter. Read-only. |
| **Amendment Reason** | `amendment_reason` | Text |  |  |  | Read-only; no code sets it. Read-only. |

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

- `User` (stock Frappe/ERPNext DocType): via `approved_by`, `cae_name`, `audit_committee_chair`
- [Audit Charter](audit-charter.md): via `amended_from`

## Behaviour

- Version must be two whole numbers separated by a dot: `Version must be in format X.Y (e.g., 1.0, 2.0)`.
- A saved Effective Date earlier than today shows the message `Warning: Effective Date is in the past`; the charter still saves.
- If Effective Date is set and Review Schedule is empty, Review Schedule is set to `Annually`.
- Before save, when Approval Status is Approved and Status is still Draft, Status becomes Active and Approval Date is set to today if empty.
- After save, when Status is Active and another charter is already Active, the message `Warning: There is already an active Audit Charter. Previous charter will be marked as Superseded.` is shown and the other charter's Status is set to Superseded.
- Whitelisted `get_active_charter()` returns name, charter name, version, effective date, purpose statement, authority definition, responsibility definition and CAE of the Active charter.
- Whitelisted `amend_charter(source_name)` creates the next version: it raises the minor number by one (1.0 becomes 1.1; 2.0 if the version cannot be read), sets Effective Date and Amendment Date to today, copies charter name, purpose, authority, responsibility, reporting structure, scope, objectives, independence clause, CAE and committee chair details, review schedule, standard compliance and governance framework, sets the source charter to Superseded, saves the new charter as a Draft and records the source in Amended From. It is available through the API only; the form has no button for it.
- Amendment Reason is a read-only field that this function does not fill. Audit Charter is not submittable, so Amended From is written directly after the new charter is saved.

## Related pages

- [Reference index](README.md)
