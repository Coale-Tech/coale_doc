---
title: Scheduled jobs
order: 10
---

`hooks.py` registers six tasks in `scheduler_events` (daily x4, weekly x1, monthly x1). The app also ships a `Scheduled Job Type` fixture (`fixtures/scheduled_job_type.json`) with explicit cron expressions; on the sandbox the six Scheduled Job Type records exist, none stopped, with randomly generated names and the methods below.

| Method | Frequency | Cron in fixture | Purpose |
|---|---|---|---|
| `k9sms.tasks.update_medical_leave_status` | Daily | `0 1 * * *` | Close ended medical leaves, return the K9 to Active. |
| `k9sms.tasks.check_certification_expiry` | Daily | `0 6 * * *` | Set certification status to Expiring Soon / Expired. |
| `k9sms.tasks.send_vaccination_reminders` | Daily | `0 7 * * *` | Create a Notification Log per K9 with a vaccination due within 7 days. |
| `k9sms.tasks.check_stock_levels` | Daily | `0 8 * * *` | Low-stock check on K9 items; Material Requests and notifications. |
| `k9sms.tasks.analyze_weight_trends` | Weekly | `0 6 * * 1` (Monday) | Alert on large weight swings. |
| `k9sms.tasks.generate_training_compliance_report` | Monthly | `0 6 1 * *` | Create and deliver K9 Training Compliance Report documents. |

Every task wraps its body in `try/except` and writes failures with `frappe.log_error(...)`, so a failing job never stops the scheduler: look in **Error Log** (see [Logs](./logs.md)). Run a task manually for testing from the bench root:

```
bench --site <site> execute k9sms.tasks.check_certification_expiry
```

## check_certification_expiry

Selects submitted `K9 Certification` rows with status `Valid` or `Expiring Soon` and `expiry_date` within `CERTIFICATION_EXPIRY_WARNING_DAYS` (30) days from today. For each: `days_until_expiry <= 0` -> status `Expired`; `<= 30` -> `Expiring Soon` (written with `frappe.db.set_value`, so no document events fire). It uses the **constant**, not the `certification_expiry_warning_days` setting in K9 System Settings.

## send_vaccination_reminders

Selects `K9 Profile` rows with status `Active` and `next_vaccination_due` between today and today + 7 (`VACCINATION_REMINDER_DAYS` constant). Inserts one `Notification Log` per K9 (`type` Alert, subject `Vaccination Due for <call name>`, message `Vaccination is due on <date>`, empty `for_user`). A Notification Log with an empty `for_user` is not shown to any user. Delivery to people is done by the `K9 Vaccination Due` Notification rule (see [Workflows, notifications and fixtures](./workflows-and-fixtures.md)).

## check_stock_levels

1. Skips (logs an info line) unless a Company and a Fiscal Year exist.
2. Default company comes from ERPNext's `get_default_company()`, else the first Company.
3. Finds Items that have **Item Reorder** rows and whose item group matches `%K9%`, `%K-9%`, `%Canine%` or `%Dog%` (`STOCK_CHECK_ITEM_GROUP_PATTERNS`), not disabled and not fixed assets.
4. Reads quantities from `Bin`, compares against the reorder level.
5. For items below the level, `categorize_k9_item` buckets them as food, medical, equipment or other by keywords in group, name, code and description.
6. `STOCK_CHECK_AUTO_MATERIAL_REQUEST` (True): groups by material request type and warehouse and creates Material Requests. `STOCK_CHECK_NOTIFICATION_ENABLED` (True): creates alert notifications named `K9 Food Stock Alert`, `K9 Medical Supplies Stock Alert`, `K9 Equipment Stock Alert` or `K9 Supplies Stock Alert`. Errors are logged under the titles `Material Request Creation Error` and `Stock Notification Error`.
7. Logs a summary notification `K9 Stock Level Check Completed` when more than 5 items are below threshold or any Material Request was created.

Both switches are code constants (no UI setting).

## update_medical_leave_status

Intended to complete ended leaves and return K9s to Active.

> **Defect:** the query selects `status` and `end_date` from `tabK9 Medical Leave`. The DocType has `from_date`, `to_date` and `workflow_state` and no `status` or `end_date`, so the SQL raises error 1054 and the task only writes an Error Log entry (`K9 Medical Leave Status Update Error: ...`). K9s stay on Medical Leave until their profile status is changed by hand. Until fixed, close leaves manually (see [K9 Medical Leave](../reference/k9-medical-leave.md)).

## analyze_weight_trends

Intended weekly check: K9s with at least `WEIGHT_TREND_MIN_LOGS` (3) weight logs in the last `WEIGHT_TREND_DAYS` (7) days whose max-min exceeds `WEIGHT_ALERT_KG` (2 kg) get a Notification Log `Weight Variation Alert for <K9>`.

> **Defect:** the query filters on `date` and `docstatus` of `tabK9 Weight Log`; the date field is `log_date`, so the SQL raises error 1054 (`Unknown column 'date'`), logged as `K9 Weight Trend Analysis Error`. No weekly alert is created. The per-document `K9 Weight Alert` notification rule (on creation of a Weight Log) is separate and not affected.

## generate_training_compliance_report

Reads [K9 System Settings](../reference/k9-system-settings.md); without a settings record it logs `K9 System Settings not found. Using default values.` and uses 20 hours / 30 days / Notification Log. Period = today minus `training_compliance_period_days` .. today. With `generate_unit_level_reports` on it creates one report per non-group Department; otherwise one organisation-wide report. Each is a [K9 Training Compliance Report](../reference/k9-training-compliance-report.md) document, then delivered by `training_report_delivery_method`:

| Method | Result |
|---|---|
| Notification Log | Notification Log to recipients. |
| Email | `frappe.sendmail` to recipients. |
| Notification Log and Email | both. |
| Create Report Document | document only, listed as delivered to `Report Document`. |
| All Methods | all three. |

Recipients are `training_report_recipients` (comma separated) or, when empty, the users with the K9 Unit Commander role (`get_unit_commanders`, optionally per department). `delivery_status` becomes `Sent` or `Failed`, with `delivery_date`, `delivered_to` and `delivery_reference` set.

## Controlling jobs

- Pause one job: **Scheduled Job Type** list -> open the record -> tick **Stopped**.
- Check last run: the **Scheduled Job Log** list.
- The Frappe scheduler must be enabled for the site (`bench --site <site> scheduler enable`) and a worker running (`bench start` or a supervisor process).

## Related pages

- [K9 System Settings](../reference/k9-system-settings.md)
- [Logs](./logs.md)
- [Administration index](./README.md)
