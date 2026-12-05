---
title: Monitoring Exception
order: 70
---

A Monitoring Exception is one record flagged by a [Continuous Monitoring Rule](continuous-monitoring-rule.md), for example a duplicate payment or a missing remark. Auditors and Compliance Officers review each exception and move it from New through Under Review to Confirmed, False Positive or Resolved.

**Module:** Mkaguzi. **Kind:** tracks changes.

![Monitoring Exception list](../images/monitoring-exception-01-list.png)

![Monitoring Exception form](../images/monitoring-exception-02-form.png)

## Naming

Naming series (`naming_series` field), default `EXC-.YYYY.-.######`.

Title field: `exception_title`.

Search fields: `rule,severity,status`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select | v | `EXC-.YYYY.-.######` | `EXC-.YYYY.-.######` | Set once. |
| **Exception Title** | `exception_title` | Data | v |  |  | Generated as the rule name, a long dash and the record name (or `data check`), cut to 140 characters. List view. |
| **Rule** | `rule` | Link | v |  | -> [Continuous Monitoring Rule](continuous-monitoring-rule.md) | The rule that produced the exception. List view. List filter. |
| **Detected On** | `detected_on` | Datetime | v | `Now` |  | List view. List filter. |
| **Severity** | `severity` | Select | v |  | `Critical`, `High`, `Medium`, `Low` | Fetched from `rule.severity`. List view. List filter. |
| **Status** | `status` | Select | v | `New` | `New`, `Under Review`, `Confirmed`, `False Positive`, `Resolved` | List view. List filter. |
| **Source DocType** | `source_doctype` | Data |  |  |  |  |
| **Source Record** | `source_record` | Dynamic Link |  |  | DocType named in `source_doctype` | Dynamic link to the flagged record, using Source DocType. |

### Details - Exception Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Exception Details (JSON)** | `exception_details` | Code |  |  | JSON | JSON written by the engine; contents depend on the rule type (for example matched filters, field and actual value, or duplicate group). |

### Linked Records - Linked Records

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Linked Anomaly Alert** | `linked_anomaly_alert` | Link |  |  | -> [Anomaly Alert](anomaly-alert.md) | Set when the rule raised an Anomaly Alert for the exception. |
| **Linked Audit Finding** | `linked_audit_finding` | Link |  |  | -> [Audit Finding](audit-finding.md) | Reference link that you fill by hand. |

### Assignment - Assignment

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Assigned To** | `assigned_to` | Link |  |  | -> `User` |  |

### Resolution - Resolution

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Resolution Notes** | `resolution_notes` | Text Editor |  |  |  |  |
| **Resolved On** | `resolved_on` | Datetime |  |  |  | Set automatically when status is Resolved and the field is blank. |
| **Resolved By** | `resolved_by` | Link |  |  | -> `User` | Set automatically to the current user at the same moment. |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| Chief Audit Executive | v | v | v | v | v | v | v |
| Audit Manager | v | v | v | v | v | v | v |
| Risk Manager | v | v | v | v | v | v | v |
| Compliance Officer | v | v | v | v | v | v | v |
| Auditor | v | v | v |  | v | v | v |
| System Manager | v | v | v | v | v | v | v |

## Linked DocTypes

- [Continuous Monitoring Rule](continuous-monitoring-rule.md): via `rule`
- [Anomaly Alert](anomaly-alert.md): via `linked_anomaly_alert`
- [Audit Finding](audit-finding.md): via `linked_audit_finding`
- `User` (stock Frappe/ERPNext DocType): via `assigned_to`, `resolved_by`

## Behaviour

- Saving with status Resolved and no Resolution Notes is rejected with `Resolution Notes are required when status is 'Resolved'`.
- `detected_on` defaults to the current time.
- When the status is Resolved and `resolved_on` is blank, `resolved_on` is set to now and `resolved_by` to the current user.
- `severity` is fetched from the rule.
- The monitoring engine creates exceptions automatically and skips a record that already has an exception from the same rule with status New, Under Review or Confirmed. Resolving or marking an exception False Positive allows a new exception to be raised for the same record on a later run.
- There is no form script and no custom buttons.

## Related pages

- [Reference index](README.md)
