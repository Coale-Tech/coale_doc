---
title: Logs
order: 63
---

Coale Fleet records what it does in several places. Use this page to decide where to look first.

| Question | Where to look | Notes |
|---|---|---|
| Who changed Fleet Settings, which tank warehouses were created, who logged in to the mobile API? | [Fleet Audit Log](../reference/fleet-audit-log.md) | Controlled by the audit switches in [Fleet Settings](../getting-started/fleet-settings.md) |
| Did a scheduled job run, and did it raise an error? | **Scheduled Job Log** (Desk) and **Error Log** | Jobs are listed in [Scheduled Jobs](scheduled-jobs.md) |
| Why did a document action or sync step stop? | **Error Log** | The app writes an Error Log entry for failures inside background jobs and sync routines |
| Which mobile sync batches ran and what did each contain? | **Mobile Sync Log**, **Mobile Sync Queue**, **Mobile Session** | See [Mobile Offline Sync](../workflows/mobile-offline-sync.md) |
| Which reminders were sent? | **Notification Log** (bell icon of each recipient) | Created by the expiry, maintenance, tyre and alert jobs |
| What did a Ruptela call return? | The **Error Log** entry created by the sync routine, and a Fleet Audit Log `API Error` entry when it is written | See [Ruptela Telematics](../workflows/ruptela-telematics.md) |
| Weekly report generation | `logs/coale_fleet.log` in the bench `logs` folder | Written with the `coale_fleet` logger |

## Error Log

Open **Error Log** from the awesome bar. Entries created by Coale Fleet carry the failure text, for example `Mobile login failed for <user>: ...` or `Audit log cleanup failed: ...`. Search the list for the routine's wording to find fleet entries.

## Audit Log

Security events (`Security: login_success`, `login_failed`, `login_blocked`) are always written. Warehouse creation, configuration change and API error entries depend on the switches in Fleet Settings. Sensitive keys in request data (passwords, tokens, API keys) are replaced by `***REDACTED***` before they are stored.

## Notification Log

Reminder jobs create a Notification Log row for every user who holds the Fleet Manager role, linked to the Vehicle, Driver, Tyre or other document. Fleet alerts also notify System Managers, and the driver of the vehicle when the alert is vehicle-specific.

## Housekeeping

| Data | Removed by |
|---|---|
| Telematics Track Point | Daily job `cleanup_old_track_points`, using Track History Retention (Days) |
| Mobile Session | Daily job `cleanup_mobile_sessions` |
| Fleet Audit Log | `coale_fleet.utils.audit.cleanup_old_audit_logs`, run on demand |
| Error Log, Scheduled Job Log | Frappe's own log-clearing settings |
