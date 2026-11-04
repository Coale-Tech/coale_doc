---
title: K9 System Settings
order: 310
---

Single DocType with site-wide thresholds: certification warning windows, weight monitoring, vaccination reminders, training compliance and report delivery.

**Module:** K9 Management. **Kind:** single DocType, tracks changes.

## Naming

Single DocType: one document, named after the DocType.

Title field: `training_hours_required_per_period`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### Training Compliance

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Required Training Hours Per Period** | `training_hours_required_per_period` | Float | v | 20 |  | Minimum training hours required for each K9 per compliance period |
| **Compliance Period (Days)** | `training_compliance_period_days` | Int | v | 30 |  | Number of days to look back for training compliance calculation |
| **Report Delivery Method** | `training_report_delivery_method` | Select | v | Notification Log | `Notification Log`, `Email`, `Create Report Document`, `Notification Log and Email`, `All Methods` |  |
| **Report Recipients** | `training_report_recipients` | Text |  |  |  | Comma-separated email addresses for report delivery. If empty, sends to K9 Unit Commanders. Depends on: `eval:['Email','Notification Log and Email','All Methods'].includes(doc.training_report_delivery_method)`. |

### Certification Settings

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Certification Warning Days** | `certification_expiry_warning_days` | Int | v | 30 |  | Days before expiry to show warning |
| **Certification Critical Days** | `certification_expiry_critical_days` | Int | v | 7 |  | Days before expiry to show critical alert |
| **Auto-Expire Certifications** | `auto_expire_certifications` | Check |  | 1 |  | Automatically update certification status when expired |

### Health & Wellness

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Weight Alert Threshold (kg)** | `weight_alert_threshold_kg` | Float | v | 2 |  | Weight variation in kg that triggers an alert |
| **Weight Trend Minimum Logs** | `weight_trend_min_logs` | Int | v | 3 |  | Minimum number of weight logs required for trend analysis |
| **Weight Trend Analysis Period (Days)** | `weight_trend_analysis_days` | Int | v | 7 |  | Number of days to analyze for weight trends |
| **Vaccination Reminder Days** | `vaccination_reminder_days` | Int | v | 7 |  | Days before vaccination due date to send reminder |

### Reporting Options

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Include Non-Active K9s in Reports** | `include_non_active_k9s_in_reports` | Check |  | 0 |  | Include K9s with status other than Active or Light Duty in compliance reports |
| **Generate Unit-Level Reports** | `generate_unit_level_reports` | Check |  | 1 |  | Generate separate compliance reports for each department/unit |
| **Report Comparison Periods** | `report_comparison_periods` | Int | v | 2 |  | Number of previous periods to compare in trends analysis |
| **Archive Reports After (Months)** | `archive_reports_months` | Int | v | 12 |  | Automatically archive reports older than this many months |

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |
| K9 System Manager | v | v | v |  | v | v | v |
| K9 Unit Commander | v |  |  |  | v | v | v |
| K9 Auditor | v |  |  |  | v | v | v |

## Behaviour

- `validate()` requires these fields to be zero or greater: `training_hours_required_per_period`, `training_compliance_period_days`, `certification_expiry_warning_days`, `certification_expiry_critical_days`, `weight_alert_threshold_kg`, `weight_trend_min_logs`, `weight_trend_analysis_days`, `vaccination_reminder_days`, `report_comparison_periods`, `archive_reports_months`.
- `training_report_recipients` is a comma-separated email list; each entry is checked against a simple email pattern.
- `on_update()` calls `frappe.clear_cache()`.
- Two custom fields are added to the stock `System Settings` DocType by the migration script `k9_logistics/doctype/k9_feeding_log/migrate_stock_entry_improvements.py` (`k9_stock_entry_max_retries`, `k9_stock_entry_retry_delay`); see [Custom fields](custom-fields.md).

## Validations and messages

| Message | Raised when |
|---|---|
| {0} must be a positive number | A listed numeric field is negative. |
| Invalid email address: {0} | Bad entry in `training_report_recipients`. |

## Related pages

- [Scheduled jobs](../administration/scheduled-jobs.md)
- [Reference index](README.md)
