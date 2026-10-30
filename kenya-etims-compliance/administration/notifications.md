---
title: Notifications
order: 50
---

# Notifications

The app has one email notification that actually runs: the VAT filing deadline reminder. Two more email helpers exist in code but nothing calls them. The app also uses in-app messages and realtime events. None of this uses Frappe's Notification DocType. The emails are sent with `frappe.sendmail` from `custom_methods/notifications.py`.

## What is active

| Notification | Channel | Trigger | Recipients |
|---|---|---|---|
| VAT filing deadline reminder | Email | Daily job `send_deadline_reminders`, sends on the 15th and 19th | Enabled users with the `eTIMS Administrator` role |
| "Sales invoice queued for eTIMS submission" | Blue `msgprint` | Sales Invoice `on_submit`, when the invoice was queued | The user who submitted |
| "Purchase invoice queued for eTIMS submission" | Blue `msgprint` | Purchase Invoice submit, when the invoice was queued | The user who submitted |
| `etims_invoice_signed` | Realtime event, site-wide | Queue worker after KRA accepts a Sales Invoice | Any listening client. The payload is `invoice`, `status` (`Sent`) and `qr_url` |
| `etims_bulk_progress` | Realtime event | Each step of a bulk operation in `bulk_operations.py` | Any listening client. The payload is `current`, `total` and the item or invoice |

## What exists but never runs

| Function | Would send | Status |
|---|---|---|
| `send_queue_failure_alert(queue_entry_name)` | Subject `eTIMS Submission Failed: <reference_name>`. Body: doctype, name, `retry_count` attempts, `last_error` | **Not called anywhere in the app.** A queue entry that reaches `max_retries` stays `Failed` silently. |
| `send_kra_notice_alert(notice_name)` | Subject `New KRA Notice: <title>`. Body: the notice title and `contents` | **Not called anywhere in the app.** `fetch_kra_notices` inserts notices without alerting. |

The **Error Notification Email** field (`error_notification_email`) in [eTIMS Settings](../getting-started/etims-settings.md) is described as "Send error notifications to this email address (optional)", but no code reads it. Setting it has no effect.

Monitor failed submissions yourself:

- The [eTIMS Invoice Queue](../reference/etims-invoice-queue.md) list, filtered on **Status** = `Failed`.
- The workspace queue cards.
- The source document's **Retry eTIMS** button, which appears when `custom_etims_queue_status` is `Failed`.

## VAT filing deadline reminder

**Function:** `notifications.send_filing_deadline_reminder()`, called by the daily job `tasks.send_deadline_reminders` (see [Scheduled jobs](scheduled-jobs.md)).

**Logic:** `days_remaining = 20 - today.day`. The reminder is sent only when `days_remaining` is 5 (the 15th) or 1 (the 19th). On any other day the function returns.

**Subject:** `VAT Filing Deadline: {days_remaining} days remaining`

**Body:** "Your VAT return is due on the 20th of this month. {days_remaining} days remaining. Please review the eTIMS VAT Return Preview report before filing on iTax." See [eTIMS VAT Return Preview](../reports/etims-vat-return-preview.md).

The 20th is hard-coded (`filing_day = 20`). There is no setting to change it.

## Recipient logic: `_send_to_etims_admins`

All three email functions use `_send_to_etims_admins(subject, message)`:

1. Reads every `Has Role` row with `role = eTIMS Administrator` and `parenttype = User`.
2. Skips `Administrator` and users whose `enabled` is 0.
3. Calls `frappe.sendmail(recipients=[user], subject=subject, message=message, now=True)` once per user. `now=True` asks Frappe to send immediately instead of waiting for the email queue job.
4. Catches any exception for a user, logs it to the Error Log as `eTIMS: Notification error`, and continues with the next user.

To receive reminders, a user must:

- be enabled,
- have the `eTIMS Administrator` role (see [Roles and permissions](../getting-started/roles-and-permissions.md)), and
- have a valid email as their user ID.

## Email set-up

The emails use Frappe's outgoing email. Configure a default outgoing account at `/app/email-account`. If the reminders do not arrive:

- check the Email Queue at `/app/email-queue`, and
- look in `/app/error-log` for `eTIMS: Notification error` entries.

> **Unverified:** No outgoing email account was configured on the documentation site, so delivery could not be observed.

## Related pages

- [eTIMS Notice](../reference/etims-notice.md): the DocType that stores KRA notices
- [Scheduled jobs](scheduled-jobs.md): when reminders fire
- [Invoice queue and retry](../workflows/invoice-queue-and-retry.md): what to watch instead of failure alerts
- [Troubleshooting](troubleshooting.md)
