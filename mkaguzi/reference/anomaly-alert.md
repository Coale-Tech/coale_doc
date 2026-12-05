---
title: Anomaly Alert
order: 50
---

An Anomaly Alert records a detected irregularity: a financial, timing, access, volume or pattern anomaly, or a predictive warning. Alerts are raised automatically by the Continuous Monitoring engine, the security engines and the anomaly detection helpers, or entered manually, and are triaged by the audit team through Open, Investigating, Resolved, Closed or False Positive. Alerts feed the Risk Assessment real-time score, the control environment rating and the audit candidate ranking.

**Module:** Risk. **Kind:** tracks changes.

![Anomaly Alert list](../images/anomaly-alert-01-list.png)

![Anomaly Alert form](../images/anomaly-alert-02-form.png)

## Naming

Naming series (`naming_series` field), default `IIA-ANM-.YYYY.-.#####`.

Title field: `alert_id`.

Search fields: `alert_type,severity,status`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select |  |  | `IIA-ANM-.YYYY.-.#####` | Set once. |
| **Alert ID** | `alert_id` | Data |  |  |  | Read-only style identifier generated on save (ALERT- plus 8 characters). Read-only. Not copied. List view. |
| **Alert Type** | `alert_type` | Select | v |  | `Financial Anomaly`, `Timing Anomaly`, `Access Anomaly`, `Volume Anomaly`, `Pattern Anomaly`, `Predictive Alert` | Set by the creating engine; continuous monitoring maps the rule's risk category to this type. List view. List filter. |
| **Severity** | `severity` | Select | v |  | `Low`, `Medium`, `High`, `Critical` | Must be Low, Medium, High or Critical; High and Critical alerts can be escalated and trigger the notification. List view. List filter. |
| **Status** | `status` | Select | v | `Open` | `Open`, `Investigating`, `Resolved`, `Closed`, `False Positive` | Moving to Resolved stamps the resolution date; moving to False Positive sets the false positive flag. List view. List filter. |
| **Detected Date** | `detected_date` | Datetime | v |  |  | List view. List filter. |
| **Source DocType** | `source_doctype` | Data |  |  |  | Name of the DocType that caused the alert; plain text, not a link. |
| **Source Document** | `source_document` | Data |  |  |  | Name of the record that caused the alert; plain text, not a link. |

### Alert Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Alert Description** | `alert_description` | Text | v |  |  |  |
| **Anomaly Details (JSON)** | `anomaly_details` | Long Text |  |  |  | JSON detail written by the detecting engine. |
| **Threshold Breached** | `threshold_breached` | Data |  |  |  | Shown in the notification email when filled; no engine fills it. |

### Assignment & Resolution

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Assigned To** | `assigned_to` | Data |  |  |  | Plain text; the Assignment Rule uses the standard assignment mechanism instead. |
| **Escalated To** | `escalated_to` | Data |  |  |  | Set by escalate_alert to the chief auditor from Mkaguzi Settings, or Administrator. |
| **Resolution Date** | `resolution_date` | Datetime |  |  |  |  |

### Related Information

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Related Findings** | `related_findings` | Long Text |  |  |  | Reference information; no automatic action depends on it. |
| **Audit Trail Reference** | `audit_trail_reference` | Data |  |  |  |  |
| **Preventive Actions** | `preventive_actions` | Text |  |  |  |  |

### Analytics

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **False Positive** | `false_positive` | Check |  |  |  | Set to 1 automatically when the status becomes False Positive; the control environment rating and candidate report ignore alerts flagged this way. |
| **Confidence Score (%)** | `confidence_score` | Float |  |  |  | Defaults from severity when blank; engines pass their own value. |
| **Detection Method** | `detection_method` | Select |  |  | `Rule-based`, `Statistical`, `Machine Learning`, `Pattern Recognition`, `Manual` | Rule-based, Statistical, Machine Learning, Pattern Recognition or Manual; set by the creating engine. |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| Chief Audit Executive | v | v | v | v | v | v | v |
| Audit Manager | v | v | v |  | v | v | v |
| Risk Manager | v | v | v |  | v | v | v |
| Auditor | v | v | v |  | v | v | v |
| Audit Committee Member | v |  |  |  | v |  | v |
| System Manager | v | v | v | v | v | v | v |

## Behaviour

- A blank description is rejected with `Alert Description is required`.
- A severity other than Low, Medium, High or Critical is rejected with `Invalid severity level`.
- Defaults on save: `detected_date` is the current time; `alert_id` is `ALERT-` followed by 8 uppercase characters.
- `confidence_score` defaults from severity when blank: Low 60, Medium 75, High 90, Critical 95, otherwise 70. A detection-method default (Machine Learning 85, Statistical 75, Rule-based 95, Pattern Recognition 80) applies only when the score is still blank afterwards, which normally does not happen.
- When the status changes to Resolved, `resolution_date` is stamped with the current time. When the status changes to False Positive, the `false_positive` flag is set to 1. A Resolved alert saved with no `resolution_date` also gets the date.
- `escalate_alert(reason)` applies to High and Critical alerts only: it sets `escalated_to` to the chief auditor configured in Mkaguzi Settings, or Administrator when none is configured, adds the comment `Alert escalated: <reason>` (default reason `High severity alert`) and saves.
- `raise_alert(...)` is the single entry point used by the engines. It does nothing and returns None when an Open or Investigating alert with the same type, source document and description already exists. Otherwise it inserts the alert (ignoring permissions) with `anomaly_details` stored as JSON and, when asked to escalate, escalates High and Critical alerts.
- Whitelisted `create_anomaly_alert(alert_data)` needs create permission on Anomaly Alert, takes a JSON object (`alert_type`, `severity`, `description`, `source_doctype`, `source_document`, `detection_method`, `confidence_score`, `anomaly_details`, `audit_trail_reference`; severity defaults to Medium) and always escalates. It returns `success`, `name` and `alert_id`, or `success` false with an `error`.
- Whitelisted `get_alerts_summary(filters=None)` returns counts (total, open, investigating, resolved, critical, high, false positives), the average confidence, a count by type and the 10 most recent alerts.
- Whitelisted `bulk_resolve_alerts(alert_ids, resolution_notes=None)` sets each alert to Resolved, stamps `resolution_date` and writes the notes to `preventive_actions`. A failure shows `Failed to resolve alerts`.
- Whitelisted `get_alert_effectiveness()` returns the false-positive percentage, the resolution percentage and the average resolution time in hours; with no data all values are 0.
- A standard Notification emails the Internal Auditor role and sends a system notification when a new alert is created with severity High or Critical (see the workflow notes).
- When Audit Managers exist at install time, an Assignment Rule `Anomaly Alert to Audit Managers` assigns each Open alert to an Audit Manager in turn and closes the assignment when the status becomes Resolved, Closed or False Positive.
- There is no form script and no custom buttons.

## Related pages

- [Reference index](README.md)
