---
title: Scheduled Jobs
order: 10
---

# Scheduled Jobs

The app registers nine scheduler jobs in `hooks.py` under `scheduler_events`. Frappe's scheduler runs them on background (RQ) workers. They only run when the scheduler is enabled for the site and the bench's `schedule` and `worker` processes are running. Eight job functions are in `kenya_etims_compliance/tasks.py`. The queue retry job is in `custom_methods/queue_processor.py`.

## Summary

| Schedule | Function | What it does |
|---|---|---|
| Cron `*/5 * * * *` | `custom_methods.queue_processor.retry_failed_invoices` | Re-enqueues stuck or failed [eTIMS Invoice Queue](../reference/etims-invoice-queue.md) entries |
| Cron `*/15 * * * *` | `tasks.fetch_purchase_transactions` | Pulls KRA purchase records into [eTIMS Purchase Register Entry](../reference/etims-purchase-register-entry.md) |
| Daily | `tasks.fetch_kra_notices` | Downloads KRA notices into [eTIMS Notice](../reference/etims-notice.md) |
| Daily | `tasks.run_reconciliation_task` | Reconciles the previous month's KRA purchase register against Purchase Invoices |
| Daily | `tasks.fetch_import_items` | Fetches KRA import items into eTIMS Import Item and creates Stock Entries |
| Daily | `tasks.send_deadline_reminders` | Emails VAT filing reminders 5 days and 1 day before the 20th |
| Weekly | `tasks.verify_supplier_pins` | Re-verifies up to 100 supplier KRA PINs |
| Weekly | `tasks.calculate_supplier_scores` | Recalculates supplier compliance scores (up to 200 suppliers) |
| Monthly | `tasks.generate_compliance_score` | Creates or updates the previous month's [eTIMS Compliance Score](../reference/etims-compliance-score.md) |

All module paths start with `kenya_etims_compliance.`. You can run any job by hand from the bench directory:

```bash
bench --site <site> execute kenya_etims_compliance.tasks.fetch_kra_notices
```

To check that the scheduler is enabled for the site, run `bench --site <site> scheduler status`. In Desk, open `/app/scheduled-job-type` and search for `kenya_etims_compliance` to see each job's last run. Open `/app/scheduled-job-log` to see each run's status.

## Every 5 minutes: `retry_failed_invoices`

**Path:** `kenya_etims_compliance.custom_methods.queue_processor.retry_failed_invoices`

The job does not call KRA itself. It finds queue entries that need another attempt and enqueues `process_queue_entry` for each one on the `short` RQ queue. The worker then makes the KRA call. See [Invoice queue and retry](../workflows/invoice-queue-and-retry.md) for the full lifecycle.

Each run:

1. **Resets dead workers.** Entries in `Processing` whose `processing_at` is older than 30 minutes (`PROCESSING_STALE_MINUTES`) are set back to `Queued` with `next_retry_at = now`. For each one it writes an Error Log entry titled `eTIMS: reset stale Processing -> Queued: <entry>`. The code comment explains this is safe because KRA rejects a duplicate invoice number.
2. **Collects up to 50 entries from each of three buckets**, oldest `queued_at` first:
   - `Failed` entries whose `next_retry_at` has passed.
   - `Queued` entries whose `next_retry_at` has passed. These were deferred because the pre-flight connection check failed, or were reset in step 1.
   - `Queued` entries with no `next_retry_at` that were queued more than 15 minutes ago (`ORPHAN_QUEUED_MINUTES`). Their original background job was lost, for example after a worker crash or a Redis flush.
3. **Skips** an entry whose `retry_count` has reached its `max_retries`. `max_retries` is a field on each queue entry with default 3; it is not read from eTIMS Settings.
4. **Enqueues** `process_queue_entry(queue_entry_name)` for each remaining entry, once per entry.

Picking up the same entry twice is harmless. `process_queue_entry` locks the row with `SELECT ... FOR UPDATE` and returns immediately unless the status is `Queued` or `Failed`.

**Backoff.** When an attempt fails, `process_queue_entry` sets `next_retry_at` to now plus `min(2^(retry_count-1), 30)` minutes, i.e. 1, 2, 4, 8, 16, then capped at 30 minutes. Because the job runs every 5 minutes, the effective delay is rounded up to the next run.

**After max retries.** An entry that reaches `max_retries` stays `Failed` and is never picked up again automatically. To retry it, click **Retry Now** on the queue entry or **Retry eTIMS** on the source invoice; both call `retry_single_entry`. Alternatively, raise `max_retries` on the entry. **Bulk Retry Failed** in eTIMS Settings (`bulk_retry_failed`) also skips entries at their limit. `notifications.send_queue_failure_alert` would email eTIMS Administrators about such entries, but no code calls it (see [Notifications](notifications.md)).

## Every 15 minutes: `fetch_purchase_transactions`

**Path:** `kenya_etims_compliance.tasks.fetch_purchase_transactions`

1. Returns at once if the `eTIMS Purchase Register Entry` DocType does not exist.
2. Reads `last_search_date_and_time` from the single DocType `eTIMS Purchase Information`. If it is empty, uses `20260101000000`.
3. Calls `KRAClient().post("selectTrnsPurchaseSalesList", {"lastReqDt": ...})` and returns quietly if the response has no `Success` data. API errors are logged by the client with the title prefix `KRA API:`.
4. For each invoice in `saleList`, skips it if an entry with the same `supplier_pin` and `kra_invoice_number` exists. Otherwise it inserts an entry with `supplier_pin` (`spplrTin`), `supplier_name` (`spplrNm`), `kra_invoice_number` (`spplrInvcNo`), `invoice_date` (`salesDt`), `total_amount` (`totAmt`), `tax_amount` (`totTaxAmt`), `item_count` (`totItemCnt`), `fetch_date` (now) and `match_status = Pending`.
5. Commits once at the end.

The function's docstring says "Daily", but `hooks.py` schedules it every 15 minutes. The job does not update `last_search_date_and_time`, so every run requests the same window from KRA. The existence check prevents duplicate entries.

## Daily: `fetch_kra_notices`

**Path:** `kenya_etims_compliance.tasks.fetch_kra_notices`

1. Returns if `eTIMS.get_headers()` is empty, i.e. there is no usable device initialisation for the current context.
2. Calls `KRAClient().post("selectNoticeList", {})`. If the result is a dict, reads its `noticeList`.
3. For each notice with an `ntcNo` that no existing eTIMS Notice has as `notice_number`, inserts an eTIMS Notice with `notice_number`, `title`, `contents` and `detail_url` from `ntcNo`, `title`, `cont` and `dtlUrl`.
4. Commits.

It does not send any alert for new notices.

> **Unverified:** The exact KRA field names `cont` and `dtlUrl` come from the code. They could not be checked against a live KRA response on this site, which has no KRA credentials.

## Daily: `run_reconciliation_task`

**Path:** `kenya_etims_compliance.tasks.run_reconciliation_task`

Returns if the eTIMS Purchase Register Entry DocType does not exist. Otherwise calls `custom_methods.reconciliation.run_reconciliation()` with no arguments, so the period defaults to the previous calendar month. It writes the result to the Frappe logger (`eTIMS Reconciliation: ...`). See [Reconciliation](reconciliation.md).

## Daily: `fetch_import_items`

**Path:** `kenya_etims_compliance.tasks.fetch_import_items`

Calls `custom_methods.import_workflow.fetch_and_process_imports()`:

1. Posts to `selectImportItemList` with a fixed `lastReqDt` of `20260101000000`.
2. For each item whose `task_code` is not yet an `eTIMS Import Item`, inserts one.
3. Tries to match it to a local Item, by HS code first and then by name.
4. When a match is found and no Stock Entry was created yet, creates a `Material Receipt` Stock Entry (`custom_is_import_stock = 1`) and sets `stock_entry_created`.

See [Import items](../workflows/import-items.md).

## Daily: `send_deadline_reminders`

**Path:** `kenya_etims_compliance.tasks.send_deadline_reminders`

Calls `notifications.send_filing_deadline_reminder()`. It sends only when `20 - today.day` is 5 or 1, i.e. on the 15th and the 19th of the month. The email goes to every enabled user, except `Administrator`, who has the `eTIMS Administrator` role. See [Notifications](notifications.md).

## Weekly: `verify_supplier_pins`

**Path:** `kenya_etims_compliance.tasks.verify_supplier_pins`

Selects up to 100 enabled Suppliers that have `custom_supplier_pin` set, ordered by `custom_kra_pin_verified_date` ascending. For each, calls `eTIMS.verify_supplier_pin(pin)`. It sets `custom_kra_pin_verified` to 1 if the result contains `Success`, otherwise 0, and sets `custom_kra_pin_verified_date` to now. It commits once at the end. See [Supplier PIN verification](../workflows/supplier-pin-verification.md).

## Weekly: `calculate_supplier_scores`

**Path:** `kenya_etims_compliance.tasks.calculate_supplier_scores`

Calls `supplier_scoring.calculate_supplier_scores()`, which processes at most 200 enabled Suppliers that have `custom_supplier_pin` set. The score adds up these components:

- **PIN verification:** 30 points if verified within 30 days, 15 within 90 days or when verified with no date.
- **eTIMS registration:** 25 points.
- **Transmission rate:** 25% weight.
- **Credit-note ratio:** 10% weight.
- **Payment history:** 10% weight.

Scores are capped at 100. The job writes `custom_etims_compliance_score` and `custom_etims_compliance_status`. See [Supplier scoring](../workflows/supplier-scoring.md) and the [eTIMS Supplier Compliance](../reports/etims-supplier-compliance.md) report.

## Monthly: `generate_compliance_score`

**Path:** `kenya_etims_compliance.tasks.generate_compliance_score`

Returns if the eTIMS Compliance Score DocType does not exist. Otherwise it calls `compliance_scoring.generate_monthly_score()` with no arguments: previous month, no branch. That creates or updates the record named `<YYYY-MM>-`. See [Compliance score](compliance-score.md).

## Related pages

- [Invoice queue and retry](../workflows/invoice-queue-and-retry.md)
- [Error logging](error-logging.md)
- [Hooks](../developer/hooks.md)
- [Troubleshooting](troubleshooting.md)
