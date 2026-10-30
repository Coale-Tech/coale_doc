---
title: Error Logging
order: 20
---

# Error Logging

The app has two places where errors land:

- **Frappe's built-in Error Log** (`/app/error-log`). All current eTIMS API and queue errors are written here with `frappe.log_error`. Start here.
- **The app's [Error Logging](../reference/error-logging.md) DocType** (`/app/error-logging`, names `ETIMS-ERR-{####}`). Older versions of the app wrote API errors here. Today only one code path writes to it: the permission audit in `utils/permissions.py`.

![Error Logging list view](../images/error-logging-01-list.png)

## Why API errors moved to the Error Log

The docstrings of `KRAClient._log_error` and `eTIMS.log_errors` record why the change was made. Inserting an `Error Logging` document with `frappe.new_doc('Error Logging').insert()` "is unsafe inside before_submit hooks (can cascade transaction failures)". `frappe.log_error` "writes to the Error Log doctype which is committed independently of the current transaction". Both helpers swallow their own exceptions so that logging can never break the operation being logged.

## What still writes to Error Logging

`utils/permissions.py` `log_permission_check(doctype, action, result)` inserts an `Error Logging` document titled `Permission Check: <action> on <doctype>`. The description lists User, Doctype, Action, Result (`Granted`/`Denied`) and the user's default **Tax Branch Office** User Permission. It does nothing when **Enable Error Logging** (`enable_error_logging`) is off in [eTIMS Settings](../getting-started/etims-settings.md).

The only caller is the `eTIMS Stock Release Number` controller, which logs a `sync` check before syncing a stock release number. As a result, most sites have few or no `Error Logging` records.

The workspace number card **Errors This Month** and the dashboard data method (`custom_methods/dashboard.py`) count `Error Logging` documents created this month. Because API errors now go to the Error Log, this card does not reflect API failures.

## The Error Logging DocType

It has two fields: **Title** (`title`, Data, required) and **Description** (`description`, Code). Names follow `ETIMS-ERR-{####}`. System Manager and eTIMS Administrator have full access. eTIMS Manager can do everything except delete. Sales User and eTIMS Auditor can only read and export. The full field and permission tables are in the [Error Logging reference](../reference/error-logging.md).

## How errors are logged (current behaviour)

Every API-level error from the client goes through `KRAClient._log_error(title, description)`:

```python
frappe.log_error(title=f"KRA API: {title}"[:140], message=str(description)[:2000])
```

The title is capped at 140 characters and the message at 2,000. If `frappe.log_error` itself fails, the client writes a fallback entry titled `eTIMS: KRA client logging fallback failed`.

Other code writes these titles to the Error Log:

| Title (prefix) | Written by |
|---|---|
| `KRA API: ...` | `KRAClient._log_error` |
| `eTIMS Queue Error: <document>` | `queue_processor.process_queue_entry` when a queued submission fails |
| `eTIMS post-success FAILED — kept Sent, NOT retried: <document>` | `process_queue_entry` when KRA accepted the submission but a later step failed |
| `eTIMS post-success processing failed: <document>` | `_handle_success` when QR, attachment or receipt creation fails |
| `eTIMS: reset stale Processing -> Queued: <queue entry>` | `retry_failed_invoices` when a worker died mid-run |
| `eTIMS Stock IO Error (post-queue): <document>` | stock I/O after a queued sale or purchase |
| `eTIMS Sales Invoice Error` | the synchronous (queue disabled) sales path on a connection, timeout or HTTP error |
| `eTIMS: API audit logging failed` | `KRAClient._log_api_call` when the Integration Request insert fails |
| `eTIMS: Permission check logging failed` | `log_permission_check` when the Error Logging insert fails |
| Free-form titles such as `Item Registration`, `API Error (400)` | `eTIMS.log_errors(title, description)` in `utils/etims_utils.py` |

## How to find errors

1. Open `/app/error-log` in Desk.
2. Filter **Title** with `like` and one of the prefixes above, e.g. `%KRA API%` or `%eTIMS%`.
3. Open an entry to read the full traceback or KRA message.
4. For the queue, also open the [eTIMS Invoice Queue](../reference/etims-invoice-queue.md) entry. Its `last_error` field holds the last failure message (up to 2,000 characters), and the source document's `custom_etims_last_error` holds the same text.

Open `/app/error-logging` for permission audit records and records from older app versions.

## Related pages

- [Error Codes](error-codes.md) — meaning of each KRA result code
- [KRA Client](../developer/kra-client.md) — how the client logs errors
- [Troubleshooting](troubleshooting.md) — reading errors to diagnose failures
