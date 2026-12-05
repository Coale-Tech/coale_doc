---
title: Continuous monitoring
order: 20
---

Continuous monitoring checks the data in your ERPNext site automatically, against rules that you define, and raises an exception for every record that breaks a rule. Each [Continuous Monitoring Rule](../reference/continuous-monitoring-rule.md) names a DocType and a test (duplicates, a missing value, a threshold and so on). An hourly job runs the rules that are due, creates a [Monitoring Exception](../reference/monitoring-exception.md) per offending record and, optionally, an [Anomaly Alert](../reference/anomaly-alert.md) that the audit team triages. This page explains how to set rules up, how to run and review them, and exactly what the engine does and does not do.

## Goal

- Enable or create rules for the checks your audit function wants to run continuously.
- Review and close the exceptions they produce.
- Triage the anomaly alerts that high-severity exceptions raise.

## Prerequisites

| Task | Roles |
|---|---|
| Create, edit and delete rules | Chief Audit Executive, Audit Manager, Risk Manager, Compliance Officer, System Manager |
| Read rules | Auditor |
| Review and edit exceptions | Chief Audit Executive, Audit Manager, Risk Manager, Compliance Officer, System Manager (full); Auditor (read, write, create) |
| Triage Anomaly Alerts | Chief Audit Executive, Audit Manager, Risk Manager, Auditor, System Manager; Audit Committee Member reads |

- The target DocType holds data to test, and you know its fieldnames. Open **Customize Form** or the DocType's field list to confirm the fieldnames for **Filter JSON**, **Threshold Field** and **Duplicate Fields**.
- The Frappe scheduler is running on the site (see [Scheduled jobs](../administration/scheduled-jobs.md)). Rules only run from the hourly job or through the API.
- Outgoing email is configured if you want the emails described in step 6 to be delivered.

## 1. Review the seeded rules

Open **Internal Audit** > **Risk** > **Continuous Monitoring Rule**. Three rules are installed with the app (by the installer and by an update step; a rule is skipped if its code already exists):

| Rule Code | Rule Name | Target DocType | Rule Type | Test | Severity | Risk Category | Enabled |
|---|---|---|---|---|---|---|---|
| `PI-DUP-BILL` | Duplicate supplier bill | Purchase Invoice | Duplicate | Duplicate on `supplier, bill_no`, Filter JSON `{"docstatus": 1}` | High | Fraud | Yes |
| `PE-DUP-REF` | Duplicate payment reference | Payment Entry | Duplicate | Duplicate on `party, reference_no, paid_amount`, Filter JSON `{"docstatus": 1}` | High | Fraud | Yes |
| `JE-NO-REMARK` | Journal entry without remark | Journal Entry | Missing Value | Missing Value on `user_remark`, Filter JSON `{"docstatus": 1}` | Medium | Financial | No |

All three run **Daily** with **Auto-Create Anomaly Alert** on. Tick **Enabled** on `JE-NO-REMARK` to use it.

![Continuous Monitoring Rule list](../images/continuous-monitoring-rule-01-list.png)

## 2. Create a rule

Choose **Add Continuous Monitoring Rule**. The header and the three tabs hold these fields.

| Field | Required | Notes |
|---|---|---|
| Series | Yes | `CMR-.YYYY.-.####`. |
| Rule Name | Yes | Used in the title of every exception the rule creates. |
| Rule Code | Yes | Unique short code, for example `PI-DUP-BILL`. |
| Enabled | No | Default on. Disabling a rule clears its **Next Run**. |
| Severity | Yes | Critical, High, Medium, Low. Default Medium. Copied onto every exception and alert the rule creates. |
| Risk Category | Yes | Financial, Operational, Compliance, IT, Fraud, Strategic. Decides the alert type (see step 5). |

![Continuous Monitoring Rule form](../images/continuous-monitoring-rule-02-form.png)

### Definition tab

| Field | Notes |
|---|---|
| Target DocType | Required. The DocType whose records are tested. |
| Rule Type | Required. Query Filter, Threshold, Duplicate, Missing Value, Date Range, Custom Method. |
| Filter JSON | A JSON object of field equality filters, for example `{"docstatus": 1}`. Not applied by the Threshold rule type. |
| Threshold Field | The field compared (Threshold), checked for emptiness (Missing Value) or used as the date column (Date Range). |
| Threshold Operator | `==`, `!=`, `>`, `>=`, `<`, `<=`, `between`, `in`. |
| Threshold Value | Text. For `between` a JSON pair `[low, high]`; for `in` a JSON list; for the other operators a value that is converted to a number. |
| Duplicate Fields | Comma-separated fieldnames combined into the duplicate key. Blank parts are ignored. |
| Custom Method | Dotted path to a function that starts with `mkaguzi.` |

What each Rule Type does:

| Rule Type | Records selected | Fields you must fill | What is stored in the exception details |
|---|---|---|---|
| Query Filter | Records matching Filter JSON, at most 500 per run | Filter JSON (optional) | `matched_filters` |
| Threshold | Records where the Threshold Field compares true to the Threshold Value with the operator, at most 500 per run | Threshold Field, Threshold Operator, Threshold Value | `field`, `operator`, `threshold`, `actual_value` |
| Duplicate | The newest 2000 records that pass Filter JSON are grouped by the combined Duplicate Fields; every record in a group of more than one is flagged | Duplicate Fields | `duplicate_fields`, `duplicate_key`, `duplicate_group` |
| Missing Value | Records where the Threshold Field is null or empty, Filter JSON applied, at most 500 per run | Threshold Field | `missing_field` |
| Date Range | The Threshold Field is the date column. With the default operator `between` and a JSON Threshold Value `[start, end]`, or with `<`, `<=`, `>`, `>=` against one date; at most 500 per run | Threshold Field, Threshold Value | `date_field`, `operator`, `range`, `actual_value` |
| Custom Method | The function is called with the rule and must return a list of dictionaries with `source_doctype` (default the target DocType), `source_record` and `details` | Custom Method | As returned |

### Schedule & Response tab

| Field | Notes |
|---|---|
| Run Frequency | Required. Hourly, Daily, Weekly, Monthly, On Demand. Default Daily. Sets how far **Next Run** moves after each run. |
| Last Run, Next Run, Last Exception Count | Read-only. **Last Exception Count** is the number of exceptions created by the most recent run, not a running total. |
| Auto-Create Anomaly Alert | Default on. Each new exception also raises an Anomaly Alert. |
| Auto-Create Audit Finding, Notify Role, Notify User | See the limit below. |

### Description tab

**Description**, **Control Objective** and **Regulatory Reference** document why the rule exists; they are reference information.

**Notes.** **Auto-Create Audit Finding**, **Notify Role** and **Notify User** are reference settings on the rule that no automatic action depends on. The exception's **Linked Audit Finding** field is for you to fill. Use the standard notification for High and Critical alerts (step 6) or link a finding by hand (see [Findings and corrective actions](findings-and-corrective-actions.md)).

### Messages you can get when saving

| Message | Cause |
|---|---|
| `Threshold Field is required for rule type 'Threshold'` | Rule Type Threshold and the Threshold Field is blank. `Threshold Operator is required for rule type 'Threshold'` and `Threshold Value is required for rule type 'Threshold'` appear the same way. |
| `Duplicate Fields is required for rule type 'Duplicate'` | Rule Type Duplicate and no Duplicate Fields. |
| `Custom Method is required for rule type 'Custom Method'` | Rule Type Custom Method and no method. |
| `Custom Method must start with 'mkaguzi.' for security reasons` | The path does not start with `mkaguzi.`. |
| `Filter JSON is not valid JSON: {0}` | The text does not parse; `{0}` is the parser message. |
| `Filter JSON must be a JSON object (dict)` | Filter JSON parses but is a list or a single value, for example `[1]`. |

On save, an enabled rule with an empty **Next Run** gets **Next Run** set to the current time, so it runs at the next hourly tick.

## 3. Run the rules

### On the schedule

The scheduler runs `mkaguzi.api.continuous_monitoring.run_all_due_rules` every hour. It selects enabled rules whose **Next Run** is due or blank and runs each one independently: a rule that fails is written to the Error Log as `CMR run failed: {0}` and the other rules still run. After a run the rule's **Last Run**, **Last Exception Count** and **Next Run** are updated. **Next Run** moves forward by:

| Run Frequency | Next Run |
|---|---|
| Hourly | + 1 hour |
| Daily | + 1 day |
| Weekly | + 7 days |
| Monthly | + 1 month |
| On Demand | cleared |

Because **Next Run** is cleared after an On Demand rule runs, the next hourly tick treats it as due again and runs it, so an On Demand rule also runs on the hourly tick.

### On request

To run one rule immediately, call `mkaguzi.api.continuous_monitoring.run_rule` with `rule_name` set to the record name of the rule (for example from the browser console on any Desk page):

```js
frappe.call({
  method: "mkaguzi.api.continuous_monitoring.run_rule",
  args: { rule_name: "CMR-2026-0001" },
  callback: (r) => console.log(r.message)  // { rule, exceptions_created }
});
```

The caller needs write permission on Continuous Monitoring Rule. A disabled rule returns `Rule {0} is disabled`; an empty name returns `rule_name must be a non-empty string`. `mkaguzi.api.continuous_monitoring.get_rule_status` returns `name`, `rule_name`, `enabled`, `last_run`, `next_run` and `last_exception_count` for a rule. The form has no **Run Now** button. See the [API reference](../developer/api-reference.md).

### Minimal data to see an exception

1. Create a rule on Purchase Invoice with Rule Type Duplicate, **Duplicate Fields** `supplier, bill_no`, **Filter JSON** `{"docstatus": 1}`, Severity High.
2. Submit two Purchase Invoices for the same supplier with the same supplier bill number.
3. Wait for the next hourly run, or call `run_rule` as above.

Both invoices are flagged (every record in a duplicate group is flagged) and each gets its own exception.

## 4. Review exceptions

Open **Internal Audit** > **Risk** > **Monitoring Exception**.

![Monitoring Exception list](../images/monitoring-exception-01-list.png)

Each exception holds:

| Field | Notes |
|---|---|
| Exception Title | `<rule name> — <record name>`, cut to 140 characters. |
| Rule | Link to the rule. |
| Detected On | Defaults to now. |
| Severity | Copied from the rule. |
| Status | New, Under Review, Confirmed, False Positive, Resolved. Default New. |
| Source DocType, Source Record | The flagged record (the record is a dynamic link, so you can open it). |
| Exception Details (JSON) | Written by the engine; contents depend on the rule type (table above). |
| Linked Anomaly Alert | Set when the rule raised an alert. |
| Assigned To | Link to User. |
| Resolution Notes, Resolved On, Resolved By | Resolution tab. |

![Monitoring Exception form](../images/monitoring-exception-02-form.png)

To work an exception:

1. Open it and set **Assigned To**.
2. Set **Status** to **Under Review** while you investigate.
3. Set **Status** to **Confirmed** when the issue is real, or **False Positive** when it is not.
4. When the matter is closed, set **Status** to **Resolved**, write the **Resolution Notes** and save. **Resolved On** is stamped with the current time and **Resolved By** with your user when they are blank.

Saving with Status Resolved and empty notes shows `Resolution Notes are required when status is 'Resolved'`.

**Duplicate suppression.** The engine does not flag a record again while an exception for the same rule and the same record is New, Under Review or Confirmed. After you set it to Resolved or False Positive, a later run can raise a new exception for the same record if it still breaks the rule.

## 5. Anomaly alerts

When **Auto-Create Anomaly Alert** is on, each new exception raises an Anomaly Alert and stores it in **Linked Anomaly Alert**. The alert has:

- Alert Type from the rule's Risk Category: Financial gives Financial Anomaly, Operational gives Volume Anomaly, Compliance gives Pattern Anomaly, IT gives Access Anomaly, Fraud gives Pattern Anomaly, Strategic gives Predictive Alert.
- Severity from the rule and Detection Method **Rule-based**.
- Alert Description `Auto-generated by Continuous Monitoring Rule {0}. Exception: {1}` (cut to 500 characters).
- Source DocType and Source Document of the flagged record.

No second alert is raised for the same type, source document and description while an earlier one is Open or Investigating. If the alert cannot be created, the error `Auto anomaly alert creation failed for exception {0}` is written to the Error Log and the exception is kept.

Open **Internal Audit** > **Risk** > **Anomaly Alert** to triage.

![Anomaly Alert form](../images/anomaly-alert-02-form.png)

| Field | Notes |
|---|---|
| Alert ID | Read-only; `ALERT-` followed by 8 uppercase characters. |
| Alert Type | Financial Anomaly, Timing Anomaly, Access Anomaly, Volume Anomaly, Pattern Anomaly, Predictive Alert. |
| Severity | Low, Medium, High, Critical. Any other value is rejected with `Invalid severity level`. |
| Status | Open, Investigating, Resolved, Closed, False Positive. Resolved stamps **Resolution Date**; False Positive ticks **False Positive**. |
| Detected Date | Defaults to now. |
| Alert Description | Required. A blank value shows `Alert Description is required`. |
| Confidence Score (%) | When blank, taken from severity: Low 60, Medium 75, High 90, Critical 95. |
| Detection Method | Rule-based, Statistical, Machine Learning, Pattern Recognition, Manual. |
| Assigned To, Escalated To | Text fields. |
| Threshold Breached, Anomaly Details (JSON), Preventive Actions, Related Findings, Audit Trail Reference | Optional detail fields. |

Alerts marked **False Positive** are ignored by the control environment rating and the audit candidate ranking.

## 6. Notifications and assignment

- **Notification** `Mkaguzi - Anomaly Alert High Severity`: when a new Anomaly Alert is created with Severity High or Critical, the Internal Auditor role receives an email and a system notification with the subject `[<severity>] Anomaly Alert: <alert type> — Immediate Review Required`. The message lists the alert reference, type, severity, description, source, detection time and a button that opens the alert, and states that high-severity anomalies require review within 24 hours. See [Notifications and emails](../administration/notifications-and-emails.md).
- **Assignment Rule** `Anomaly Alert to Audit Managers`: created at install only when at least one enabled Audit Manager existed. It assigns each Open alert to an Audit Manager in turn and closes the assignment when the status becomes Resolved, Closed or False Positive.
- **Email Template** `Mkaguzi - Anomaly Alert`: use it from the **Email** dialog when you send an email by hand.
- **Escalation.** The escalation step applies to High and Critical alerts: it sets **Escalated To** to the chief auditor in [Mkaguzi Settings](../getting-started/mkaguzi-settings.md), or to Administrator when none is configured, and adds the comment `Alert escalated: <reason>`. Mkaguzi Settings carries no chief auditor field, so **Escalated To** is Administrator. Alerts raised by continuous monitoring rules are not escalated automatically; alerts created through the `create_anomaly_alert` API are.

## What the rule engine actually does

| Question | Answer |
|---|---|
| When does it run? | Hourly, for enabled rules with a due or blank **Next Run**. Nothing runs in real time as documents are saved. |
| How many records per run? | Up to 500 per rule (the newest 2000 for Duplicate). |
| Does it change the tested records? | No. It only reads them, and creates exceptions and alerts. |
| Does it create findings, tasks or emails by itself? | No. It creates exceptions and, optionally, alerts. Emails come from the High or Critical alert notification. |
| Can one failing rule stop the rest? | No. Each rule runs on its own; errors are logged. |
| Can a rule run arbitrary code? | Only a function under the `mkaguzi.` package, called with the rule. |

### Other detection tools

The app also contains detection helpers that work on a set of numbers rather than on a DocType, and that run only when called: statistical (z-score and modified z-score on 5 or more values), pattern recognition (moving window on 10 or more points), a simplified machine-learning score (10 or more values) and rule-based checks. They back the Financial Agent's duplicate payment, Benford's law and journal entry analyses and the audit trail analysis, and are described in the [API reference](../developer/api-reference.md) and [Agents and Ollama](agents-and-ollama.md).

**Notes.** The real-time synchronisation manager reacts to DocTypes registered with it; your own extension registers them (see [Extending Mkaguzi](../developer/extending-mkaguzi.md)). The **Mkaguzi Alert** log (types Due Soon, Overdue, Missing Data, Risk Alert, Schema Change, Anomaly) is a general-purpose alert record that you enter by hand.

## How to verify

1. Open the rule: **Last Run** is the time of the last run, **Next Run** is in the future and **Last Exception Count** matches the number of new exceptions.
2. Open the **Monitoring Exception** list filtered by **Rule**: one exception per flagged record, Status New.
3. Open the exception's **Linked Anomaly Alert**: its description starts `Auto-generated by Continuous Monitoring Rule`.
4. Set an exception to **Resolved** without notes to confirm the validation message, then add notes and save to see **Resolved On** and **Resolved By** filled.
5. Check the **Error Log** for `CMR run failed` entries if a rule you expect to run shows no change.

## Common errors

| Symptom | Cause and fix |
|---|---|
| A new rule has not run | It runs at the next hourly tick. Confirm the scheduler is running and the rule is Enabled. |
| `Rule {0} is disabled` | `run_rule` was called for a disabled rule. Enable it first. |
| `CMR run failed: {0}` in the Error Log | The rule's definition raised an error when it ran; the message shows the cause. Other rules were not affected. |
| `threshold_value for 'between' must be JSON array [low, high] on rule {0}` in the Error Log | A Threshold rule with operator `between` has a Threshold Value that is not a JSON pair. |
| `Missing Value rule {0} requires 'threshold_field' to specify which field to check` in the Error Log | A Missing Value rule has no Threshold Field. |
| `Custom Method '{0}' must start with '{1}' for security reasons` | The method path is outside `mkaguzi.`. |
| A rule produced no exceptions although matching records exist | Each flagged record already has an open exception (New, Under Review or Confirmed) for the rule, or the filter excludes the record, or the match is beyond the first 500 records. |
| Exceptions have no alert | **Auto-Create Anomaly Alert** is off, or an Open or Investigating alert with the same type, source and description already exists. |

## Related pages

- [Continuous Monitoring Rule](../reference/continuous-monitoring-rule.md), [Monitoring Exception](../reference/monitoring-exception.md), [Anomaly Alert](../reference/anomaly-alert.md)
- [Audit universe and risk assessment](audit-universe-and-risk-assessment.md)
- [Risk appetite and indicators](risk-appetite-and-indicators.md)
- [Findings and corrective actions](findings-and-corrective-actions.md)
- [Audit trail and integrity](audit-trail-and-integrity.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
- [API reference](../developer/api-reference.md)
