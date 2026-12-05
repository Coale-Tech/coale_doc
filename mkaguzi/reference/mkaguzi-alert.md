---
title: Mkaguzi Alert
order: 80
---

A Mkaguzi Alert is a general notification record for an audit-office event such as an item coming due, an overdue item, missing data, a risk alert, a schema change or an anomaly. Staff acknowledge it, escalate it and resolve it. It appears under Logs and Monitoring in the Internal Audit workspace.

**Module:** Mkaguzi. **Kind:** import allowed.

![Mkaguzi Alert list](../images/mkaguzi-alert-01-list.png)

![Mkaguzi Alert form](../images/mkaguzi-alert-02-form.png)

## Naming

Naming series (`naming_series` field), default `MKAG-ALERT-.YYYY.-`.

Search fields: `alert_title,alert_type,severity`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Naming Series** | `naming_series` | Select | v |  | `MKAG-ALERT-.YYYY.-` |  |
| **Alert Title** | `alert_title` | Data | v |  |  | List view. List filter. |
| **Alert Type** | `alert_type` | Select | v |  | `Due Soon`, `Overdue`, `Missing Data`, `Risk Alert`, `Schema Change`, `Anomaly` | Due Soon, Overdue, Missing Data, Risk Alert, Schema Change or Anomaly. List view. |
| **Alert Message** | `alert_message` | Text | v |  |  |  |
| **Severity** | `severity` | Select | v |  | `Low`, `Medium`, `High`, `Critical` | List view. List filter. |
| **Status** | `status` | Select | v | `Open` | `Open`, `Acknowledged`, `Resolved`, `Escalated` | Acknowledged and Resolved stamp the acknowledgement and resolution fields when blank. List view. List filter. |
| **Source Agent** | `source_agent` | Select |  |  | `Financial`, `Risk`, `Compliance` | Free choice of Financial, Risk or Compliance; stored for reference. |
| **Source Module** | `source_module` | Data |  |  |  |  |
| **Compliance Requirement** | `requirement` | Link |  |  | -> [Compliance Requirement](compliance-requirement.md) | Optional link to a Compliance Requirement. |
| **Escalation Level** | `escalation_level` | Select |  |  | `None`, `Manager`, `CAE`, `Audit Committee` | None, Manager, CAE or Audit Committee; stored for reference and not acted on automatically. |
| **Acknowledged By** | `acknowledged_by` | Link |  |  | -> `User` |  |
| **Acknowledged On** | `acknowledged_on` | Datetime |  |  |  |  |
| **Related Audit Finding** | `related_finding` | Link |  |  | -> [Audit Finding](audit-finding.md) | Optional link to an Audit Finding. |
| **Resolved On** | `resolved_on` | Datetime |  |  |  |  |
| **Notes** | `notes` | Text |  |  |  |  |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |
| Auditor | v | v | v |  | v | v | v |

## Linked DocTypes

- [Compliance Requirement](compliance-requirement.md): via `requirement`
- `User` (stock Frappe/ERPNext DocType): via `acknowledged_by`
- [Audit Finding](audit-finding.md): via `related_finding`

## Behaviour

- On insert the name is generated from the series `MKAG-ALERT-.YYYY.-` and the creation is written to the application log.
- When status is Acknowledged and `acknowledged_by` is blank, `acknowledged_by` is set to the current user and `acknowledged_on` to now. When status is Resolved and `resolved_on` is blank, `resolved_on` is set to now.
- No code in the app creates Mkaguzi Alert records; they are created by users or by your own integrations.
- There is no form script and no custom buttons.

## Related pages

- [Reference index](README.md)
