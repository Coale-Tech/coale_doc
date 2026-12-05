---
title: Continuous Monitoring Rule
order: 60
---

A Continuous Monitoring Rule defines an automated data check on another DocType, such as duplicate supplier bills or records with a missing value. An hourly scheduler job runs the rules that are due and raises a Monitoring Exception, and optionally an Anomaly Alert, for each offending record. Audit Managers, Risk Managers and Compliance Officers maintain the rules.

**Module:** Mkaguzi. **Kind:** tracks changes.

![Continuous Monitoring Rule list](../images/continuous-monitoring-rule-01-list.png)

![Continuous Monitoring Rule form](../images/continuous-monitoring-rule-02-form.png)

## Naming

Naming series (`naming_series` field), default `CMR-.YYYY.-.####`.

Title field: `rule_name`.

Search fields: `rule_name,rule_code,risk_category`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select | v | `CMR-.YYYY.-.####` | `CMR-.YYYY.-.####` | Set once. |
| **Rule Name** | `rule_name` | Data | v |  |  | List view. |
| **Rule Code** | `rule_code` | Data | v |  |  | Short slug identifier, e.g. AP_DUPLICATE_INVOICES Unique; the seeded rules use PI-DUP-BILL, PE-DUP-REF and JE-NO-REMARK. Unique. |
| **Enabled** | `enabled` | Check |  | `1` |  | List view. List filter. |
| **Severity** | `severity` | Select | v | `Medium` | `Critical`, `High`, `Medium`, `Low` | Copied onto every Monitoring Exception the rule creates, and onto the alert. List view. List filter. |
| **Risk Category** | `risk_category` | Select | v |  | `Financial`, `Operational`, `Compliance`, `IT`, `Fraud`, `Strategic` | Chooses the Anomaly Alert type when an alert is created. List filter. |

### Definition - Rule Definition

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Target DocType** | `target_doctype` | Link | v |  | -> `DocType` | DocType the rule scans |
| **Rule Type** | `rule_type` | Select | v |  | `Query Filter`, `Threshold`, `Duplicate`, `Missing Value`, `Date Range`, `Custom Method` |  |
| **Filter JSON** | `filter_json` | Code |  |  | JSON | Filter dict applied to target DocType — e.g. {"docstatus":1,"posting_date":[">","-30d"]} JSON object of field equality filters applied to the target DocType; not applied by the Threshold rule type. |
| **Threshold Field** | `threshold_field` | Data |  |  |  | Field name to threshold-check (for Threshold type) Field compared for Threshold, field checked for emptiness for Missing Value, and date column for Date Range. |
| **Threshold Operator** | `threshold_operator` | Select |  |  | `==`, `!=`, `>`, `>=`, `<`, `<=`, `between`, `in` |  |
| **Threshold Value** | `threshold_value` | Data |  |  |  | Comparison value (or JSON list for between/in) |
| **Duplicate Fields** | `duplicate_fields` | Small Text |  |  |  | Comma-separated fieldnames for duplicate detection Comma-separated fieldnames combined into the duplicate key; blank parts are ignored. |
| **Custom Method** | `custom_method` | Data |  |  |  | Full dotted path to whitelisted function returning list[dict] (must start with mkaguzi.) Dotted path under mkaguzi. called with the rule; must return a list of dictionaries. |

### Schedule & Response - Schedule

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Run Frequency** | `run_frequency` | Select | v | `Daily` | `Hourly`, `Daily`, `Weekly`, `Monthly`, `On Demand` | Sets how far next_run advances after each run; On Demand rules clear next_run. |
| **Last Run** | `last_run` | Datetime |  |  |  | Read-only. |
| **Next Run** | `next_run` | Datetime |  |  |  | The hourly scheduler runs enabled rules whose next_run is due or blank. Read-only. |
| **Last Exception Count** | `last_exception_count` | Int |  |  |  | Number of exceptions created by the most recent run, not the total. Read-only. |

### Schedule & Response - Response

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Auto-Create Anomaly Alert** | `auto_create_anomaly_alert` | Check |  | `1` |  | When on, each new Monitoring Exception also raises an Anomaly Alert. |
| **Auto-Create Audit Finding** | `auto_create_finding` | Check |  | `0` |  | Reference information; no automatic action depends on it. |
| **Notify Role** | `notify_role` | Link |  |  | -> `Role` | Role to notify on new exceptions Reference information; no automatic action depends on it. |
| **Notify User** | `notify_user` | Link |  |  | -> `User` | Reference information; no automatic action depends on it. |

### Description - Description

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Description** | `description` | Text Editor |  |  |  |  |
| **Control Objective** | `control_objective` | Text |  |  |  | Documentation only; no automatic action depends on it. |
| **Regulatory Reference** | `regulatory_reference` | Data |  |  |  | e.g. SOX 404, COSO CC4.2, ISO 27001 A.9 Documentation only; no automatic action depends on it. |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| Chief Audit Executive | v | v | v | v | v | v | v |
| Audit Manager | v | v | v | v | v | v | v |
| Risk Manager | v | v | v | v | v | v | v |
| Compliance Officer | v | v | v | v | v | v | v |
| Auditor | v |  |  |  | v | v | v |
| System Manager | v | v | v | v | v | v | v |

## Linked DocTypes

- `DocType` (stock Frappe/ERPNext DocType): via `target_doctype`
- `Role` (stock Frappe/ERPNext DocType): via `notify_role`
- `User` (stock Frappe/ERPNext DocType): via `notify_user`

## Behaviour

- For rule type Threshold, `Threshold Field is required for rule type 'Threshold'`, `Threshold Operator is required for rule type 'Threshold'` and `Threshold Value is required for rule type 'Threshold'` are raised for any of the three left blank.
- For rule type Duplicate, a blank Duplicate Fields is rejected with `Duplicate Fields is required for rule type 'Duplicate'`.
- For rule type Custom Method, a blank method is rejected with `Custom Method is required for rule type 'Custom Method'`, and a path that does not start with `mkaguzi.` is rejected with `Custom Method must start with 'mkaguzi.' for security reasons`.
- When Filter JSON is filled it must parse as a JSON object: `Filter JSON is not valid JSON: {0}` for invalid JSON and `Filter JSON must be a JSON object (dict)` for a list or scalar.
- On save, an enabled rule with no `next_run` gets `next_run` set to now, so it runs at the next hourly scheduler tick. Disabling a rule clears `next_run`.
- Rule types: Query Filter (records matching Filter JSON), Threshold (records where the threshold field compares true against the value; operators ==, !=, >, >=, <, <=, between with a JSON pair, in with a JSON list), Duplicate (records sharing the same combined value of the Duplicate Fields), Missing Value (records where the threshold field is empty), Date Range (records whose date field falls inside or outside a range) and Custom Method (a function under `mkaguzi.` that returns a list of records).
- Each run examines up to 500 records (2000 for Duplicate), skips any record that already has an open Monitoring Exception from the same rule (status New, Under Review or Confirmed), and creates a [Monitoring Exception](monitoring-exception.md) for each remaining record.
- When `auto_create_anomaly_alert` is on, each new exception also raises an [Anomaly Alert](anomaly-alert.md) and links it to the exception. The alert type comes from `risk_category`: Financial gives Financial Anomaly, Operational gives Volume Anomaly, Compliance gives Pattern Anomaly, IT gives Access Anomaly, Fraud gives Pattern Anomaly, Strategic gives Predictive Alert.
- After a run, `last_run`, `last_exception_count` and `next_run` are updated. `next_run` moves forward by 1 hour (Hourly), 1 day (Daily), 7 days (Weekly) or 1 month (Monthly). On Demand rules have `next_run` cleared.
- Three default rules are seeded at install: Duplicate supplier bill (PI-DUP-BILL), Duplicate payment reference (PE-DUP-REF) and Journal entry without remark (JE-NO-REMARK, disabled by default).
- There is no form script and no custom buttons; use the whitelisted `run_rule` API to run a rule immediately.

## Related pages

- [Reference index](README.md)
