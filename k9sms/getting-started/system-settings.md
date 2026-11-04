---
title: System settings
order: 20
---

`K9 System Settings` is a single DocType (module K9 Management) that holds the thresholds used by the training compliance report. Open it from the K9 Management workspace under **Setup**, or at `/desk/k9-system-settings`. Saving clears the cache (`on_update` runs `frappe.clear_cache()`).

![K9 System Settings, training compliance and certification sections](../images/system-settings-01-training-certification.png)

## Fields

All fields are required unless the Required column says otherwise.

| Section | Label | Fieldname | Type | Default | Notes |
|---------|-------|-----------|------|---------|-------|
| Training Compliance | Required Training Hours Per Period | `training_hours_required_per_period` | Float | 20 | Minimum training hours each K9 needs per compliance period |
| Training Compliance | Compliance Period (Days) | `training_compliance_period_days` | Int | 30 | Number of days to look back for the compliance calculation |
| Training Compliance | Report Delivery Method | `training_report_delivery_method` | Select | Notification Log | Options: Notification Log, Email, Create Report Document, Notification Log and Email, All Methods |
| Training Compliance | Report Recipients (optional) | `training_report_recipients` | Text | | Visible only when the method includes email. Comma-separated addresses; empty means the K9 Unit Commanders. Each address is validated on save (`Invalid email address: <value>`) |
| Certification Settings | Certification Warning Days | `certification_expiry_warning_days` | Int | 30 | Days before expiry to show a warning |
| Certification Settings | Certification Critical Days | `certification_expiry_critical_days` | Int | 7 | Days before expiry to show a critical alert |
| Certification Settings | Auto-Expire Certifications | `auto_expire_certifications` | Check | 1 | Automatically update certification status when expired |
| Health & Wellness | Weight Alert Threshold (kg) | `weight_alert_threshold_kg` | Float | 2 | Weight variation that triggers an alert |
| Health & Wellness | Weight Trend Minimum Logs | `weight_trend_min_logs` | Int | 3 | Minimum weight logs required for trend analysis |
| Health & Wellness | Weight Trend Analysis Period (Days) | `weight_trend_analysis_days` | Int | 7 | Days analysed |
| Health & Wellness | Vaccination Reminder Days | `vaccination_reminder_days` | Int | 7 | Days before the due date to send a reminder |
| Reporting Options | Include Non-Active K9s in Reports | `include_non_active_k9s_in_reports` | Check | 0 | Includes K9s whose status is other than Active or Light Duty |
| Reporting Options | Generate Unit-Level Reports | `generate_unit_level_reports` | Check | 1 | One compliance report per department/unit |
| Reporting Options | Report Comparison Periods | `report_comparison_periods` | Int | 2 | Previous periods compared in trend analysis |
| Reporting Options | Archive Reports After (Months) | `archive_reports_months` | Int | 12 | Description says reports older than this are archived |

Validation on save: the ten numeric fields `training_hours_required_per_period`, `training_compliance_period_days`, `certification_expiry_warning_days`, `certification_expiry_critical_days`, `weight_alert_threshold_kg`, `weight_trend_min_logs`, `weight_trend_analysis_days`, `vaccination_reminder_days`, `report_comparison_periods` and `archive_reports_months` must not be negative (`<label> must be a positive number`).

Permissions: System Manager (read, write, create, delete), K9 System Manager (read, write, create), K9 Unit Commander and K9 Auditor (read).

## What reads the settings

Verified by searching the app source for each fieldname:

| Setting | Read by |
|---------|---------|
| `training_hours_required_per_period`, `training_compliance_period_days`, `training_report_delivery_method`, `training_report_recipients`, `generate_unit_level_reports`, `include_non_active_k9s_in_reports`, `report_comparison_periods` | `k9sms.tasks.generate_training_compliance_report` (monthly job) through `get_k9_system_settings()` |
| `certification_expiry_warning_days`, `certification_expiry_critical_days`, `auto_expire_certifications`, `weight_alert_threshold_kg`, `weight_trend_min_logs`, `weight_trend_analysis_days`, `vaccination_reminder_days`, `archive_reports_months` | Not referenced by any other Python code in the app. The scheduled jobs for certification expiry, vaccination reminders and weight trends use the constants in `k9sms/config/constants.py` instead (below). |

> **Unverified:** whether the Desk client scripts or the frontend read the eight settings in the second row. No server-side code does, so editing them does not change the jobs' behaviour.

Constants in `k9sms/config/constants.py` (changed by editing the file, not on screen):

| Constant | Value | Used for |
|----------|-------|----------|
| `WEIGHT_ALERT_KG` | 2 | Weekly weight-trend job: variation between min and max weight in the window that raises an alert |
| `WEIGHT_CHANGE_PERCENT_ALERT` | 10 | Imported by the Weight Log but not used in any comparison |
| `WEIGHT_CHANGE_PERCENT_MODERATE` | 5 | Weight Log on submit: when a body condition score is entered and the weight changed by more than 5 percent either way, the profile weight status becomes Alert |
| `CERTIFICATION_EXPIRY_WARNING_DAYS` | 30 | Daily certification job. The K9 Certification controller itself uses a literal 30 days for Expiring Soon |
| `CERTIFICATION_EXPIRY_CRITICAL_DAYS` | 7 | Imported by `tasks.py`; not used in any comparison |
| `VACCINATION_REMINDER_DAYS` | 7 | Daily vaccination reminder job |
| `WEIGHT_TREND_DAYS`, `WEIGHT_TREND_MIN_LOGS` | 7, 3 | Weight trend window and minimum number of logs |
| `TRAINING_COMPLIANCE_DAYS` | 30 | Look-back for compliance reporting |
| `BCS_UNDERWEIGHT_THRESHOLD`, `BCS_OVERWEIGHT_THRESHOLD` | 4, 6 | Body condition score below 4 means Underweight, above 6 means Overweight |
| `STOCK_CHECK_ITEM_GROUP_PATTERNS` | `K9`, `K-9`, `Canine`, `Dog` | Item groups treated as K9 stock by the daily stock check |
| `STOCK_CHECK_AUTO_MATERIAL_REQUEST`, `STOCK_CHECK_NOTIFICATION_ENABLED` | True, True | Stock check creates Material Requests and sends notifications |
| `STOCK_CHECK_DEFAULT_LEAD_TIME_DAYS` | 7 | Default lead time for the Material Request |

## Settings outside this DocType

Two further settings are stored on Frappe's own `System Settings` DocType as Custom Fields, created by the Feeding Log migration script (see [Installation](installation.md)):

| Fieldname | Label | Default | Used by |
|-----------|-------|---------|---------|
| `k9_stock_entry_max_retries` | K9 Stock Entry Max Retries | 3 | Feeding Log stock entry creation retry loop |
| `k9_stock_entry_retry_delay` | K9 Stock Entry Retry Delay (seconds) | 2 | Delay between those retries |

The handler capacity check reads `k9_max_per_handler` from `System Settings`; no code in the app creates that field, so unless an administrator adds a Custom Field with that fieldname the limit is the built-in default of **3** active Primary assignments per handler (see [Handler assignment and kennels](../workflows/handler-assignment-and-kennels.md)).

## Related

- Scheduled jobs and notifications: see the administration section.
- First configuration steps: [First-run checklist](first-run-checklist.md).
