---
title: Invoice Queue and Retry
order: 30
---

# Invoice Queue and Retry

The eTIMS app submits Sales Invoices, Purchase Invoices, and Stock Entries to KRA asynchronously through the **eTIMS Invoice Queue**. This page explains the queue lifecycle, the automatic 5-minute retry cron, exponential backoff, how failures surface to users, and how to retry a failed entry manually.

## Why a queue?

Submitting directly inside a Frappe `before_submit` hook is risky: if the KRA API is slow or down, the submit transaction blocks for the full timeout, or rolls back and prevents the invoice from being saved at all. The queue decouples the user action (submit) from the network call, so invoices always submit to ERPNext immediately and reach KRA as soon as connectivity is available.

## Queue lifecycle

```
submit → Queued → Processing → Sent
                  ↑         ↘ Failed → (backoff) → Queued → … (up to max_retries)
                  └─────── dead-worker reset (30 min threshold)
```

| Status | Meaning |
|---|---|
| `Queued` | Entry created; background job enqueued or waiting for retry window. |
| `Processing` | Background worker has the lock and is calling the KRA API. |
| `Sent` | KRA accepted the submission; fiscal data written to the source document. |
| `Failed` | KRA returned an error or the network was unavailable; next retry scheduled. |
| `Cancelled` | Entry manually cancelled (no retry). |

An entry moves from `Queued` to `Processing` inside `process_queue_entry`, which acquires a `SELECT ... FOR UPDATE` database lock to prevent two workers from processing the same entry concurrently.

## Queue entry fields

See [eTIMS Invoice Queue](../reference/etims-invoice-queue.md) for the full field reference. The most important fields for troubleshooting:

| Field | Description |
|---|---|
| `reference_doctype` / `reference_name` | The source document (e.g. Sales Invoice `ACC-SINV-2026-00001`). |
| `api_endpoint` | KRA API method name: `save_sales`, `saveTrnsPurchase`, or `saveStockEntry`. |
| `status` | Current lifecycle status (see table above). |
| `retry_count` | Number of failed attempts so far. |
| `max_retries` | Attempt ceiling (default 3; stored per entry at creation). |
| `next_retry_at` | Datetime when the retry cron will re-enqueue this entry. |
| `last_error` | Truncated error message (2 000 chars) from the most recent failure. |
| `payload` | JSON payload sent to KRA (useful for debugging field-mapping issues). |
| `response_data` | JSON response from KRA on success. |

![eTIMS Invoice Queue list view](../images/invoice-queue-01-list.png)

*eTIMS Invoice Queue list. Use the **Status** filter to view only `Failed` or `Queued` entries.*

## 5-minute retry cron

The scheduled job `retry_failed_invoices` runs every 5 minutes (cron expression `*/5 * * * *` in `hooks.py`). Each run:

1. **Resets dead-worker stalls**: any entry stuck in `Processing` for more than 30 minutes is reset to `Queued` immediately. This handles the case where a worker crashed mid-run. Re-submission to KRA of the same `invcNo` is rejected by KRA as a duplicate, so no duplicate receipt can be created.

2. **Picks up three classes of retryable entries** (up to 50 each, oldest first):
   - `Failed` entries whose `next_retry_at` ≤ now
   - `Queued` entries that have a `next_retry_at` (set by the pre-flight-down path) ≤ now
   - `Queued` entries with no `next_retry_at` that are older than 15 minutes (orphaned fresh enqueues — covers Redis flush or worker crash immediately after commit)

3. Skips entries where `retry_count >= max_retries`.

4. Calls `frappe.enqueue("process_queue_entry", queue="short", ...)` for each eligible entry.

Deduplication (`seen` set) prevents double-queueing an entry that appears in more than one of the three buckets.

## Exponential backoff

`_calculate_next_retry(retry_count)` computes the delay:

```
delay_minutes = min(2 ** (retry_count - 1), 30)
```

| Retry attempt | Delay before next try |
|---|---|
| 1st failure | 1 minute |
| 2nd failure | 2 minutes |
| 3rd failure | 4 minutes |
| 4th failure | 8 minutes |
| 5th failure | 16 minutes |
| 6th+ failure | 30 minutes (cap) |

With `max_retries = 3` (default), an entry will be attempted 4 times total (1 initial + 3 retries) before being left in `Failed` permanently.

## How a failed invoice surfaces to users

**On the Sales Invoice form**:

1. The form headline shows a red `eTIMS Status: Failed` dashboard indicator.
2. The **eTIMS Actions** group gains a **Retry eTIMS** button.
3. The `custom_etims_queue_entry` hidden field links to the queue entry (visible in the queue list).

**On the eTIMS Invoice Queue list**: filter by `Status = Failed` to see all failed entries across all document types.

**In Error Log**: every failure logs a `frappe.log_error` titled `eTIMS Queue Error: <document name>` containing the full Python traceback.

## Pre-flight connection check

Before calling the KRA API, `process_queue_entry` runs `KRAClient().check_status()` (calls `selectOrgUsrInfo`). If the OSCU/VSCU is unreachable (not merely returning a 404 — which some physical OSCU devices do for this endpoint), the entry is reset to `Queued` with `next_retry_at` set, without incrementing `retry_count`. This means connectivity outages do not consume retry attempts.

## Idempotency and duplicate-receipt safety

After the KRA call returns success, the code sets `kra_accepted = True`. Any exception in the post-success code (QR generation, attachment, writing fiscal fields to the source document) keeps the queue entry as `Sent` — it is never downgraded to `Failed` after KRA has accepted. A re-transmission would create a duplicate fiscal receipt at KRA, which is a compliance violation. The error is logged loudly as *"eTIMS post-success FAILED — kept Sent, NOT retried"*.

## Manually retrying a failed entry

### From the Sales Invoice form

1. Open the failed Sales Invoice.
2. The form headline shows `eTIMS Status: Failed` in red.
3. Click **eTIMS Actions > Retry eTIMS**.
4. The app calls `retry_single_entry` which resets the queue entry to `Queued` with `next_retry_at = null` and immediately enqueues `process_queue_entry`.

### From the eTIMS Invoice Queue list

1. Navigate to **eTIMS Compliance > eTIMS Invoice Queue** (or search for it).
2. Filter by `Status = Failed`.
3. Open the individual queue entry.
4. Read the **Last Error** field to understand the failure.
5. If the error is transient (network, OSCU down), wait for the automatic retry or click **Retry eTIMS** on the source Sales Invoice.
6. If the error is permanent (wrong payload, KRA validation error), investigate the **Payload** JSON and fix the underlying data before retrying.

### Bulk retry

A `bulk_retry_failed` whitelisted method is available for scripted use. It enqueues all `Failed` entries that have not exceeded `max_retries`. This is not exposed as a button in the standard UI.

## Queue settings

| Setting | Location | Default | Effect |
|---|---|---|---|
| Enable Queue | eTIMS Settings | On | When off, uses synchronous (blocking) submission inside `before_submit`. |
| Max Retries | Per queue entry (`max_retries` field) | 3 | Maximum number of retry attempts. Set at creation time; edit the field on the queue entry to change it for a specific entry. |

## Related pages

- [Sales Invoice Sync](sales-invoice-sync.md)
- [eTIMS Invoice Queue](../reference/etims-invoice-queue.md)
- [Scheduled Jobs](../administration/scheduled-jobs.md)
- [Error Logging](../administration/error-logging.md)
