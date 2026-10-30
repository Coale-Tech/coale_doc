---
title: Troubleshooting
order: 80
---

# Troubleshooting

Each entry below gives the symptom, the cause and the fix. Messages in quotes are the exact strings in the app's code. Start with the [quick checklist](#quick-checklist) if you do not know where to look.

## Quick checklist

1. **Is the scheduler on?** Run `bench --site <site> scheduler status`. It should print `Scheduler is enabled for site <site>`.
2. **Does the branch have an active device?** Open `/app/tis-device-initialization`. There must be a record with **Active** checked for your branch. `KRAClient` loads `pin`, `branch_id`, `communication_key` and `api_mode` only from records with `active = 1`.
3. **Can the site reach KRA?** Click **eTIMS Actions > Test Connection** in [eTIMS Settings](../getting-started/etims-settings.md). See [Device status](device-status.md).
4. **Are submissions stuck?** Open `/app/etims-invoice-queue` and filter **Status** = `Failed`, `Queued` or `Processing`.
5. **What did KRA say?** Open `/app/error-log` and filter **Title** like `%KRA API%` or `%eTIMS%`. See [Error logging](error-logging.md).

## Invoice submitted but not signed by KRA

**Symptom.** The Sales Invoice is submitted, but **Registered In TIMs** (`custom_update_sales_to_etims`) is unchecked and there is no QR code. The eTIMS invoice number (`custom_invoice_number`) is assigned locally on save, so its presence does not mean KRA accepted the invoice.

**Cause.** With the queue enabled (the default), submitting only creates an [eTIMS Invoice Queue](../reference/etims-invoice-queue.md) entry. The KRA call happens in a background worker.

**Check.** Look at the invoice's `custom_etims_queue_status`, or open the queue entry linked in `custom_etims_queue_entry`.

| Queue status | Meaning | What to do |
|---|---|---|
| `Queued` | Waiting for a worker. Either the job has not run yet, or the pre-flight check failed and `next_retry_at` is set | Make sure the RQ workers are running. Entries are picked up again by the 5-minute job, and orphans after 15 minutes. **Process Now** on the queue entry runs it immediately |
| `Processing` | A worker is calling KRA | Wait. After 30 minutes the 5-minute job resets it to `Queued` |
| `Failed` | KRA rejected the submission, or the call failed. See `last_error` | Fix the cause, then click **Retry Now** (queue entry) or **Retry eTIMS** (invoice). Automatic retries stop once `retry_count` reaches `max_retries` (default 3) |
| `Sent` | KRA accepted it | If the invoice still has no QR code, check the Error Log for `eTIMS post-success ...` entries. These entries are deliberately not retried, to avoid a duplicate fiscal receipt |

**Retry Now** and **Retry eTIMS** call `retry_single_entry`. It works only on `Failed` entries ("Only failed entries can be retried"). It resets the status to `Queued` and enqueues the worker; it does not reset `retry_count`. See [Invoice queue and retry](../workflows/invoice-queue-and-retry.md).

## "No active TIS Device Initialization for branch '...'"

**Full messages:**

- From `KRAClient.post`: "No active TIS Device Initialization for branch '<id>'. Cannot call KRA API without authentication headers (tin, bhfId, cmcKey)."
- From the queue worker: "No active TIS Device Initialization found for branch '<id>'. Cannot send to KRA without authentication headers (tin, bhfId, cmcKey)."

**Cause.** `KRAClient` could not find an active `TIS Device Initialization` for the branch. The client resolves the branch from the current user, and the queue worker uses the `branch_id` stored on the queue entry. When the branch is `None`, the user has no resolvable eTIMS branch.

**Fix.** Create or activate the device record for the branch, and make sure the user is set up as a branch user. See [Branches](../getting-started/branches.md) and [Roles and permissions](../getting-started/roles-and-permissions.md).

## "eTIMS circuit breaker is open. Too many recent failures. Will auto-reset in 5 minutes."

**Cause.** The cache key `etims_circuit_breaker` has reached 5. Each `ConnectionError` attempt and each `Timeout` adds 1 and resets the key's expiry to 300 seconds. Any successful KRA response (`000` or `001`) deletes the key.

**Fix.**

- Wait 5 minutes with no further failures.
- Check outbound connectivity with **Test Connection** in eTIMS Settings.
- Queued invoices are not lost. A pre-flight failure leaves them `Queued` with a backoff, and the 5-minute job retries them.

## Error 040 "Authentication failed" or 042 "Communication key expired"

**Cause.** The `tin`, `bhfId` and `cmcKey` headers come from the active TIS Device Initialization's `pin`, `branch_id` and `communication_key`. KRA rejected them. For 042, `error_codes.py` recommends: "Re-initialize the device to obtain a new communication key."

**Fix.** Check the three values on the device record against what KRA issued for this branch, and check **API Mode** (Sandbox or Production) on the same record. A sandbox key does not work against the production URL. To re-initialise, see [Branches](../getting-started/branches.md) and [Sandbox and production](../getting-started/sandbox-and-production.md).

## Error 032 "Invalid field value", 052 "Invalid tax type code", 053/054 unit codes

**Cause.** A value in the payload is not in KRA's code lists.

**Fix.** Read the full message in the Error Log. It has the form `<endpoint> error (<code>): <message> — <action> [KRA: <original message>]`. Then check the source:

| Payload field | Where it comes from |
|---|---|
| `taxTyCd` on sales lines | The line's Item Tax Template, field **Code** (`custom_code`). The line stores it in `custom_tax_code` |
| Item tax type at registration | Item field **Taxation Type Code** (`custom_taxation_type_code`) |
| `itemClsCd` | The Item's **Item Classification Code** (`custom_item_classification_code`, a link to eTIMS Item Classification). See [Item registration](../workflows/item-registration.md) |
| `pkgUnitCd`, `qtyUnitCd` | Item **Packaging Unit Code** (`custom_packaging_unit_code`) and **Quantity Unit Code** (`custom_quantity_unit_code`), looked up from `eTIMS Packing Unit` and `eTIMS Quantity Unit` |

After fixing, retry the queue entry.

## Error 020 "Duplicate data" / invoice already at KRA

**Cause.** KRA already holds this invoice number. This is expected when a worker crashed after KRA accepted the invoice and the entry was reset to `Queued`. The code comment in `_reset_stuck_processing` says such an entry "lands Failed/incomplete and can be recovered via 'Search Sales Transaction'".

**Fix.** On the Sales Invoice, use **Search Sales Transaction** to confirm that KRA has the invoice. Do not resubmit under a new number. See [Sales invoice sync](../workflows/sales-invoice-sync.md).

> **Unverified:** The exact steps to copy KRA's receipt data back onto the invoice after a 020 could not be exercised without KRA access.

## Error 050 "Item not registered"

**Fix.** Open the Item and click **Register Item**. The Item is registered once **Registered In eTIMS** (`custom_registered_in_tims`) is checked. If the button reports "Item cannot be registered in eTIMS", fix the listed problems first. See [Item registration](../workflows/item-registration.md).

## "Creator '...' is not a registered eTIMS Branch User."

**Cause.** `Item.before_save` (`autofill_tims_info`) runs when **Update Item To TIMS** (`custom_update_item_to_tims`) is checked and the item is not registered yet. It requires both the item's creator and its last modifier to be eTIMS Branch Users.

**Fix.** Register the users as branch users, or clear the flag. See [Branches](../getting-started/branches.md).

## Reports are empty

**Cause.** Most reports only include documents flagged for eTIMS:

- Sales: `custom_update_invoice_in_tims = 1`
- Purchases: `custom_update_purchase_in_tims = 1`

Some reports also require the document to be signed: `custom_update_sales_to_etims = 1`. Each report page lists its exact filter. See [Reports](../reports/README.md).

**Fix.** Widen the date range, clear the **Branch** filter, and check the flags on one of the invoices you expect to see.

## Reconciliation leaves many entries "Missing Locally"

**Cause.** Matching uses the Purchase Invoice **Tax ID**, which ERPNext fetches from the Supplier's Tax ID. It does not use `custom_supplier_pin`. The posting date must also be within 2 days of KRA's invoice date.

**Fix.** Put the KRA PIN in each Supplier's **Tax ID**, check the posting dates, and run the reconciliation again. See [Reconciliation](reconciliation.md).

## The X report always says "No previous Z Report"

**Cause.** The X Daily Report reads `custom_last_z_report_date` from TIS Device Initialization. No code in the app writes that field. See [eTIMS X Daily Report](../reports/etims-x-daily-report.md).

## Failed-submission or KRA-notice emails never arrive

**Cause.** The functions that would send them, `send_queue_failure_alert` and `send_kra_notice_alert`, are never called. The **Error Notification Email** setting is not read by any code. Only the VAT deadline reminder is sent. See [Notifications](notifications.md).

## VAT deadline reminder not received

**Check:**

- It is the 15th or the 19th.
- The user is enabled, has the `eTIMS Administrator` role and is not `Administrator`.
- An outgoing account exists at `/app/email-account`.
- `/app/email-queue` and `/app/error-log` (`eTIMS: Notification error`) show no failures.

## Scheduled jobs not running

**Fix.**

- Check `bench --site <site> scheduler status`.
- In production, check that the supervisor or systemd `schedule` and `worker` processes are running. In development, check `bench start`.
- Open `/app/scheduled-job-log` and filter on `kenya_etims_compliance` to see recent runs and failures.

## Related pages

- [Error codes](error-codes.md)
- [Error logging](error-logging.md)
- [Scheduled jobs](scheduled-jobs.md)
- [Device status](device-status.md)
- [KRA client](../developer/kra-client.md)
