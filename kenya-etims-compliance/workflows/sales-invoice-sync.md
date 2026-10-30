---
title: Sales Invoice Sync
order: 10
---

# Sales Invoice Sync

This page explains how a standard ERPNext Sales Invoice is picked up by the eTIMS app, assigned a KRA fiscal invoice number, transmitted to the Kenya Revenue Authority, and updated with the resulting receipt data. The mechanism is identical whether the company is VAT-registered or not.

## Goal

Submit a Sales Invoice to KRA eTIMS so that it receives:
- a sequential eTIMS invoice number (`custom_invoice_number`)
- fiscal receipt metadata (receipt number, internal data, receipt signature, control unit date/time)
- a QR code PNG attachment linking to the KRA receipt-verification portal

## Prerequisites

Before any Sales Invoice can be synced:

- [eTIMS Settings](../getting-started/etims-settings.md) must be saved and an active **TIS Device Initialization** record must exist for the user's branch.
- The selling item must be registered with KRA (see [Item Registration](item-registration.md)).
- The user must have the **eTIMS Sales Clerk** role (or higher) to create and submit Sales Invoices; write permission on **eTIMS Invoice Queue** is not required for normal sales staff.

## Step-by-step procedure

### 1. Create a Sales Invoice

Navigate to **Home > Sales > Sales Invoice > New**. Fill in the customer, items, taxes, and other standard ERPNext fields.

The app adds the following eTIMS-specific fields that are visible in the **Details** tab once the invoice is saved at least once:

| Field label | What to do |
|---|---|
| **Update Invoice In TIMS** | Tick this checkbox to enrol the invoice in eTIMS. Leave it unticked for invoices that must not be reported (e.g. internal adjustments). |
| **Sales Type Code** | Auto-set by the form script: `N` (Normal) for regular invoices, `C` (Copy) when printing a copy, `P` (Proforma) when the invoice is still a draft. You can override for Training (`T`) when eTIMS Settings → Training Mode is enabled. |
| **Payment Type Code** | Select the payment method: `01` Cash, `02` Credit, `03` Cash/Credit, `04` Bank Cheque, `05` Debit/Credit Card, `06` Mobile Money, `07` Other. |
| **Receipt Type Code** | Auto-set: `S` for a normal sale, `R` for a credit note. |
| **Invoice Status Code** | Use `02` (Approved) for a normal sale. The field auto-populates when `is_return` is checked. |

> **Note:** The **Credit Note Reason Code** field only appears when **Is Return (Credit Note)** is ticked. See [Credit Notes and Returns](credit-notes-and-returns.md) for the full flow.

![Sales Invoice eTIMS codes section (ACC-SINV-2026-00001)](../images/sales-invoice-sync-04-etims-codes.png)

*eTIMS Information section on a submitted Sales Invoice, showing the four type/status code dropdowns, Receipt Type Code `S` (Sale), Invoice Status Code `02` (Approved), and the item line with its KRA VAT band (`B-16.00%`). The **eTIMS Actions** button in the top toolbar is only shown on submitted invoices.*

### 2. Save the invoice (first save)

On the first save after **Update Invoice In TIMS** is ticked, the `on_update` hook (`insert_invoice_number`) runs and:

1. Looks up the user's branch ID from **TIS Device Initialization**.
2. Allocates the next eTIMS invoice number (from `get_last_inv_number`; the sequence is per-branch).
3. Writes the invoice number, SCU ID, branch, tax amounts, discount totals, and item count to the document without bumping `modified`.
4. Warns if `update_stock` is enabled but the invoice already links to a Delivery Note (auto-disables it to avoid double stock-out), or warns if `update_stock` is off for a stock item without a DN link.

### 3. VAT obligation check (before_validate)

The `enforce_vat_obligation` hook fires before every save. If **eTIMS Settings → VAT Obligation** is `Not Registered`, the hook silently removes any VAT-bearing Sales Taxes and Charges rows so that the KRA payload is forced into band D (non-VAT) and no VAT is collected or reported.

### 4. Submit the invoice

Click **Submit**. The `before_submit` hook (`trnsSalesSaveWrReq`) runs:

1. Builds the full KRA `save_sales` payload (via `build_sales_payload`).
2. If the queue is enabled (eTIMS Settings → **Enable Queue** — default on):
   - Creates an **eTIMS Invoice Queue** entry with status `Queued`.
   - Sets `custom_etims_queue_status = Queued` on the Sales Invoice.
   - Enqueues `process_queue_entry` on the Frappe `short` queue with `enqueue_after_commit=True` (so it only runs after the submit transaction commits successfully).
   - After the transaction commits, the `on_submit` hook shows the toast message: *"Invoice queued for eTIMS submission"*.
3. If the queue is disabled (legacy synchronous mode):
   - Calls `KRAClient().save_sales(payload)` directly.
   - On success, writes all fiscal fields immediately and creates the receipt and QR code.
   - On network failure, raises a `frappe.throw` and the submit is aborted.

> **Important:** In queue mode, submission always succeeds even without KRA connectivity. The fiscal fields are populated once the background worker processes the queue entry (typically within a few seconds). If the worker fails, the invoice stays submitted and the queue entry shows status `Failed` — see [Invoice Queue and Retry](invoice-queue-and-retry.md).

### 5. Background processing

After the submit commits, the `process_queue_entry` function:

1. Acquires a database-level `FOR UPDATE` lock on the queue row (prevents duplicates).
2. Changes status to `Processing`.
3. Optionally runs a pre-flight connection check (`selectOrgUsrInfo`). If the OSCU/VSCU is unreachable, resets to `Queued` with `next_retry_at` set by the backoff formula.
4. Calls `KRAClient().save_sales(payload)`.
5. On KRA acceptance:
   - Sets queue status to `Sent`.
   - Calls `_handle_sales_invoice_success`, which writes all fiscal response fields to the Sales Invoice:
     - `custom_current_receipt_number`, `custom_total_receipt_number`
     - `custom_internal_data`, `custom_receipt_signature`
     - `custom_control_unit_date_time`, `custom_control_unit_date`, `custom_control_unit_time`
   - Generates the QR code PNG (via `segno`) and attaches it to the Sales Invoice (`custom_receipt_qr_code`, `custom_receipt_qr_url`).
   - Creates an **eTIMS Sales Receipt** record linked to the invoice.
   - Triggers a concurrent `stockIOSaveReq` for stock movement if `update_stock` is enabled.
   - Sets `custom_update_sales_to_etims = 1` and `custom_etims_queue_status = Sent`.
6. On any error: sets status to `Failed`, records the error in `last_error`, and schedules the next retry.

### 6. Verify it worked

After submission, refresh the Sales Invoice. You should see:

- **eTIMS Queue Status** indicator in the form headline: green `Sent`.
- **Registered In TIMs** checkbox ticked.
- The **eTIMS Receipt Details** section populated with receipt number, signature, and control unit timestamps.
- A QR code attachment in the sidebar Attachments.
- An **eTIMS Actions > Show QR Code** button.

### 7. eTIMS Actions button group

The **eTIMS Actions** dropdown (top right of any saved/submitted Sales Invoice) contains:

| Action | When visible | What it does |
|---|---|---|
| **Search Sales Transaction** | Always (if invoice has a number) | Calls KRA `selectTrnsSalesInfo` for this invoice number and displays the raw response in a dialog. |
| **Print Copy** | Submitted + Registered In TIMs | Increments `custom_receipt_copy_count`, updates the receipt label to `CS`/`CC`, and triggers `frm.print_doc()` with COPY watermark. |
| **Show QR Code** | QR code exists | Opens a dialog showing the QR image and the KRA verification URL. |
| **Send to eTIMS** | Submitted + not yet sent + no queue entry | Manual sign for invoices submitted when signing was disabled. Calls `sign_submitted_invoice`. |
| **Retry eTIMS** | Queue status = Failed | Calls `retry_single_entry` to re-enqueue the queue entry. |

## What the system does in the background

```
Sales Invoice submit
    └─► before_submit: build payload → create eTIMS Invoice Queue (Queued)
    └─► Frappe short queue: process_queue_entry
            ├─ pre-flight check (OSCU/VSCU reachable?)
            ├─ KRAClient.save_sales(payload)  ← only call if connected
            ├─ on success → write fiscal fields, generate QR, create eTIMS Sales Receipt
            └─ on failure → status=Failed, schedule backoff retry
```

## Common errors

| Symptom | Likely cause | Fix |
|---|---|---|
| Queue status stays `Queued` for more than 5 minutes | Background worker not running | Run `bench worker` or check Frappe scheduler. |
| `No active TIS Device Initialization found` | No active device for this branch | Create and activate a TIS Device Initialization for the branch. |
| `Sales Invoice must have at least one item` | Blank items table | Add at least one item before submitting. |
| `Invalid, return amount is greater than original amount!` | Credit note amount exceeds original | Adjust the credit note amount. |
| Queue status `Sent` but no QR code | Post-success processing failed (very rare) | Check Error Log for *"eTIMS post-success FAILED"* entry; the QR can be regenerated by opening the queue entry. |

## Related pages

- [Invoice Queue and Retry](invoice-queue-and-retry.md)
- [Receipts and QR Codes](receipts-and-qr-codes.md)
- [Credit Notes and Returns](credit-notes-and-returns.md)
- [Sales Invoice Custom Fields](../reference/sales-invoice-custom-fields.md)
- [eTIMS Invoice Queue](../reference/etims-invoice-queue.md)
- [eTIMS Sales Receipt](../reference/etims-sales-receipt.md)
