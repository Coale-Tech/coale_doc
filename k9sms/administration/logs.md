---
title: Logs
order: 40
---

## Error Log

All background failures and API exceptions go to **Error Log**. Filter by the title or method text:

| Title / prefix | Source |
|---|---|
| `K9SMS Security Audit` | Every `log_security_event` call. |
| `K9 Stock Level Check` | Exception in `check_stock_levels`. |
| `Material Request Creation Error`, `Stock Notification Error` | Failures while processing low-stock items. |
| untitled; text starts `K9 Certification Expiry Check Error`, `K9 Vaccination Reminder Error`, `K9 Medical Leave Status Update Error`, `K9 Weight Trend Analysis Error`, `K9 Training Compliance Report Error` | Scheduled tasks. |
| untitled; `K9 Feeding Log API Error`, `K9 Unit Readiness API Error`, ... | API handlers that catch their own exception and return `{"error": ...}`. |

## K9 Security Audit Log

A DocType (autoincrement id) written by `log_security_event`: event type, user, IP address, timestamp, status (Success, Failed, Warning) and a JSON details field. K9 Auditor and System Manager can read it; no role has write or create permission. See [K9 Security Audit Log](../reference/k9-security-audit-log.md).

Event types written by the code: `rate_limit_exceeded`, `authentication_failed`, `guest_access_denied`, `mobile_auth_failed`, `validation_failed`, `permission_denied`, `k9_access_denied`, `dashboard_access`, `feeding_log_created`, `deployment_started`, `deployment_ended`, `emergency_card_access`, `emergency_card_medical_access`, `unit_readiness_access`.

## Version history

K9 Profile, K9 Handler Assignment, K9 Certification and most documents have **Track Changes** on; use the form's **Timeline** or the **Version** list. Status changes of a K9 Profile are also stored as [K9 Status History](../reference/k9-status-history.md) rows.

## Bench logs

- `logs/scheduler.log`, `logs/worker.log`: job execution.
- `frappe.logger()` info lines from the tasks, for example `Updated N K9 certifications with expiry status`, `Sent vaccination reminders for N K9s`, `Report Period: ...`, `K9 Stock Level Check - All N K9 items are within stock levels`.
- `frappe.logger('k9sms')` receives `Failed to log security event: ...` when the audit write itself fails.

## Related pages

- [Scheduled jobs](./scheduled-jobs.md)
- [K9 Security Audit Log](../reference/k9-security-audit-log.md)
- [Administration index](./README.md)
