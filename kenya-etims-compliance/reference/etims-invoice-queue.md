---
title: eTIMS Invoice Queue
order: 170
---

# eTIMS Invoice Queue

The **eTIMS Invoice Queue** is the persistence layer for asynchronous KRA submissions. Every Sales Invoice, Purchase Invoice, and Stock Entry that is marked for eTIMS sync gets exactly one queue entry per submission attempt. The queue decouples the Frappe submit transaction from the KRA network call and provides retry, visibility, and audit trail.

## Screenshot

![eTIMS Invoice Queue list view](../images/invoice-queue-01-list.png)

*eTIMS Invoice Queue list. Entries appear immediately after a document is submitted with eTIMS enabled. Filter by Status to find failed or pending entries.*

## Field table

### Reference section

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Reference DocType | `reference_doctype` | Link → DocType | Yes | Source document type: `Sales Invoice`, `Purchase Invoice`, or `Stock Entry`. |
| Reference Name | `reference_name` | Dynamic Link | Yes | Name of the source document (e.g. `ACC-SINV-2026-00042`). |
| Status | `status` | Select | Yes | Lifecycle state. Options: `Queued`, `Processing`, `Sent`, `Failed`, `Cancelled`. Default: `Queued`. |
| API Endpoint | `api_endpoint` | Data | Yes | KRA client method to call: `save_sales`, `saveTrnsPurchase`, or `saveStockEntry`. |
| Branch ID | `branch_id` | Data | No | KRA branch identifier (from TIS Device Initialization) used to select the correct authentication headers. |

### Timing fields (right column)

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| Queued At | `queued_at` | Datetime | When the entry was created. |
| Processing At | `processing_at` | Datetime | When the background worker started processing. |
| Sent At | `sent_at` | Datetime | When KRA accepted the submission. |
| Next Retry At | `next_retry_at` | Datetime | Scheduled time for the next automatic retry attempt. Null for entries with no pending retry. |

### Retry Information section

| Field label | Fieldname | Type | Default | Description |
|---|---|---|---|---|
| Retry Count | `retry_count` | Int | 0 | Number of failed attempts so far. Incremented on each failure. |
| Max Retries | `max_retries` | Int | 3 | Maximum allowed failures before the entry is left in `Failed` permanently. Can be edited on the entry to allow more retries. |
| Last Error | `last_error` | Small Text | — | Truncated error message (up to 2 000 chars) from the most recent failure. Inspect to understand why the submission failed. |

### Payload section

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| Payload | `payload` | JSON | Full KRA API payload serialised as JSON. Inspect to verify field mapping. |

### Response section

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| Response Data | `response_data` | JSON | KRA API response serialised as JSON. Populated on `Sent`. |

## Naming

Auto-increment integer (naming rule: `Autoincrement`). The document name is a plain integer, ascending from 1. The list view sorts by `queued_at DESC` so the most recent entries appear first.

## Submittable and child-table status

- Not submittable.
- Not a child table.

## Permissions

| Role | Read | Write | Create | Delete | Export | Print |
|---|---|---|---|---|---|---|
| System Manager | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| eTIMS Administrator | ✓ | ✓ | ✓ | — | ✓ | ✓ |
| eTIMS Auditor | ✓ | — | — | — | ✓ | ✓ |

Note: Sales Clerks and other roles do not have direct access to this DocType. They interact with the queue indirectly through the Sales Invoice form's **eTIMS Status** indicator and **Retry eTIMS** button.

## Controller behaviour

`etims_invoice_queue.py` defines a `before_save` hook that calls `install_queue_fields.ensure_queue_fields()` during development/migration setup. The main processing logic lives in `custom_methods/queue_processor.py`.

Key functions that act on this DocType:

| Function | Trigger | What it does |
|---|---|---|
| `enqueue_invoice(doc, payload, api_endpoint)` | `before_submit` on Sales/Purchase Invoice | Creates the queue entry and enqueues `process_queue_entry`. |
| `process_queue_entry(queue_entry_name)` | Frappe short queue (background) | Acquires FOR UPDATE lock, calls KRA API, updates status and source document. |
| `retry_failed_invoices()` | Cron every 5 minutes | Rescues `Failed` entries past their backoff window and orphaned `Queued` entries. |
| `retry_single_entry(queue_entry_name)` | Manual (eTIMS Actions > Retry eTIMS button) | Resets one `Failed` entry to `Queued` and enqueues immediately. |
| `bulk_retry_failed()` | Scripted (whitelisted) | Enqueues all `Failed` entries under their `max_retries` ceiling. |

## Concurrent safety

`process_queue_entry` begins with:

```sql
SELECT status FROM `tabeTIMS Invoice Queue` WHERE name=%s FOR UPDATE
```

Only entries with `status IN ('Queued', 'Failed')` proceed. This prevents two workers from processing the same entry simultaneously, which is important in multi-worker Frappe deployments.

## What to do when an entry is stuck in Processing

If `processing_at` is more than 30 minutes ago and the entry is still `Processing`, the worker that held it crashed mid-run. The next run of `retry_failed_invoices` (within 5 minutes) will reset it to `Queued` automatically. If you need to force it immediately, set `status = Queued` and `next_retry_at = now` directly on the record (requires System Manager or eTIMS Administrator).

## What to do when max_retries is exceeded

1. Open the queue entry and read **Last Error** to identify the root cause.
2. Fix the underlying issue (e.g. wrong item classification, missing TIS Device record, network misconfiguration).
3. Increase **Max Retries** on the entry (e.g. set to 6) and save. The automatic cron will pick it up again.
4. Alternatively, use **Retry eTIMS** on the source Sales Invoice, which calls `retry_single_entry` and does not check `max_retries`.

## Related pages

- [Invoice Queue and Retry](../workflows/invoice-queue-and-retry.md)
- [Sales Invoice Sync](../workflows/sales-invoice-sync.md)
- [Scheduled Jobs](../administration/scheduled-jobs.md)
- [Error Logging](../administration/error-logging.md)
