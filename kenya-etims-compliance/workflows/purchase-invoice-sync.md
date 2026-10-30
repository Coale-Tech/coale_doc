---
title: Purchase Invoice Sync
order: 10
---

# Purchase Invoice Sync

This page explains how an ERPNext Purchase Invoice is reported to KRA eTIMS when you submit it. The app adds fields to the Purchase Invoice (see [Purchase Invoice custom fields](../reference/purchase-invoice-custom-fields.md)) and attaches four document events to it. On submit, it sends the purchase to KRA (`insertTrnsPurchase`), followed by a stock-in movement (`insertStockIO`).

## Goal

KRA expects a buyer to confirm every purchase in eTIMS. Submitting a Purchase Invoice with **Update Purchase In eTIMS** ticked builds the KRA purchase payload. The payload then either goes to the [eTIMS Invoice Queue](../reference/etims-invoice-queue.md) or is posted to KRA straight away, depending on [eTIMS Settings](../getting-started/etims-settings.md).

## Prerequisites

- [eTIMS Settings](../getting-started/etims-settings.md) is configured, and the user who submits has an eTIMS branch. `eTIMS.get_user_branch_id()` supplies the branch that is written to **Tax Branch Office**. See [Branches](../getting-started/branches.md).
- A [TIS Device Initialization](../reference/tis-device-initialization.md) exists for that branch. Its `default_stores_warehouse` becomes the invoice warehouse when stock is updated.
- The supplier's **Supplier Pin** (`custom_supplier_pin`) is set. It is sent as `spplrTin`. The supplier's **Branch ID** (`custom_branch_id`) is sent as `spplrBhfId`. See [Supplier custom fields](../reference/supplier-custom-fields.md).
- Each item is registered with eTIMS and has a taxation type. The item row fetches its **Tax Code** from `item_code.custom_taxation_type_code`. See [Item Registration](./item-registration.md).
- You hold the **Purchase Invoice** submit permission. The app adds no role check of its own to this flow.

## Steps

### 1. Create the Purchase Invoice

Open `/desk/purchase-invoice/new`. The **Details** tab shows the app's fields: **Branch ID**, **Update Purchase In eTIMS**, **KRA Match Status**, **Purchase Updated In eTIMS**, **Tax Branch Office** and **Purchase Is From eTIMS**.

![Purchase Invoice Details tab with the eTIMS fields added by the app](../images/purchase-invoice-sync-02-form-etims-section.png)

| Field | Fieldname | What you do with it |
|---|---|---|
| **Branch ID** | `custom_branch_id` | Link to [Tax Branch Office](../reference/tax-branch-office.md). It is fetched from the supplier's `custom_branch_id`. The app's code never reads it on the Purchase Invoice: the payload takes the supplier's branch directly from the Supplier record. |
| **Update Purchase In eTIMS** | `custom_update_purchase_in_tims` | Tick it to send this invoice to KRA. If you leave it unticked, the payload is built on submit but nothing is sent. |
| **KRA Match Status** | `custom_kra_match_status` | Read-only. Options are `Pending`, `Matched`, `Mismatched` and `Not in KRA`, and it shows `Pending` until [reconciliation](./kra-purchase-pull.md#reconciliation) runs. |
| **Purchase Updated In eTIMS** | `custom_item_updated_in_tims` | Ticked by the app after KRA accepts the purchase. You do not tick it. |
| **Tax Branch Office** | `custom_tax_branch_office` | Overwritten on every save with the current user's branch id (`00` on the documentation site). |
| **Purchase Is From eTIMS** | `custom_purchase_is_from_etims` | Ticked when the invoice was created from an [eTIMS Purchase Invoice](../reference/etims-purchase-invoice.md) pulled from KRA. When ticked, it shows the **eTIMS Purchase Invoice** link. |

### 2. Check the eTIMS Information codes

Scroll to the **eTIMS Information** section. These codes go into the KRA payload as they are. The defaults suit an ordinary purchase.

![eTIMS Information section with default codes A, N, P, 01 and 02](../images/purchase-invoice-sync-04-etims-information.png)

| Field | Fieldname | Payload key | Options (default in bold) |
|---|---|---|---|
| **Invoice Number** | `custom_invoice_number` | `invcNo` | Int. Assigned once on the first save (see step 4). |
| **Original Invoice Number** | `custom_original_invoice_number` | `orgInvcNo` | Int. Fetched from `return_against.custom_invoice_number` on a return. |
| **Registration Type Code** | `custom_registration_type_code` | `regTyCd` | **A** Automatic, M Manual |
| **Purchase Type Code** | `custom_purchase_type_code` | `pchsTyCd` | C Copy, **N** Normal, P Proforma, T Training |
| **Receipt Type Code** | `custom_receipt_type_code` | `rcptTyCd` | **P** Purchase, R Credit Note after Purchase |
| **Payment Type Code** | `custom_payment_type_code` | `pmtTyCd` | **01** Cash, 02 Credit, 03 Cash/Credit, 04 Bank Check, 05 Debit and Credit Card, 06 Mobile Money, 07 Other |
| **Purchase Status Code** | `custom_purchase_status_code` | `pchsSttsCd` | 01 Wait for Approval, **02** Approved, 03 Cancel Request, 04 Cancelled, 05 Credit Note Generated, 06 Transferred |

The form script changes two of these codes for you. Ticking **Is Return (Debit Note)** sets Receipt Type Code to `R` and Purchase Status Code to `05`. Unticking it puts them back to `P` and `02`.

### 3. Enter supplier, bill number and items

1. Select the **Supplier**. Once the invoice has been saved, the form shows an orange headline when the supplier's `custom_kra_pin_verified` is not ticked: **Supplier KRA PIN not verified — input VAT may be rejected**. It is a warning only. See [Supplier PIN Verification](./supplier-pin-verification.md).
2. Enter **Supplier Invoice No** (`bill_no`). It is sent as `spplrInvcNo`, and the [Invoice Checker](./invoice-checker.md) also uses it.
3. Add the items. Each row gets three fetched fields: **Tax Code** (`custom_tax_code`), **Maintain Stock** (`custom_maintain_stock`, from `item_code.is_stock_item`) and `custom_stock_master_updated`.
4. Tick **Update Purchase In eTIMS** if this purchase must be sent to KRA.

### 4. Save

Saving runs the following hooks from `hooks.py`:

| Event | Function | Effect |
|---|---|---|
| `before_save` | `purchase_invoice.validate` | On an existing invoice that already has an Invoice Number, checks whether another Purchase Invoice uses the same number. If one does, it clears the number and assigns a new one. |
| `on_update` | `purchase_invoice.insert_invoice_number` | Assigns the eTIMS Invoice Number once: it keeps an existing number, or else takes the next number for the branch under a lock on the branch device row. It writes the per-band tax amounts into the tax rows, sets **Tax Branch Office** to the user's branch, and computes `custom_total_taxable_amount` and `custom_total_nontaxable_amount`. It also applies the Update Stock rules below. |
| `on_change` | `purchase_invoice.add_taxes` | Adds tax rows from each item's tax template when **Accounts Settings > Add Taxes from Item Tax Template** is on. |

The Update Stock rules (in `insert_invoice_number`) are:

| Situation | Result | Message title |
|---|---|---|
| Update Stock ticked and any row links a Purchase Receipt | Update Stock is set to 0 | **Update Stock disabled** (orange): "Auto-disabled 'Update Stock' on this invoice because it links to a Purchase Receipt. Stock was already booked by the PR — eTIMS will receive the stock movement from there." |
| Update Stock ticked and no row is a stock item | Update Stock is set to 0 | **Update Stock disabled** (orange): "Auto-disabled 'Update Stock' on this invoice because none of the items are stock items (all are services). No stock movement to send." |
| Update Stock off, stock items present, no Purchase Receipt link | No change | **KRA stock reconciliation risk** (yellow): "'Update Stock' is OFF on this invoice but items include stock items. KRA's stock register will not receive a stock-in movement, which may cause reconciliation mismatches. Either enable Update Stock or send a separate stock movement." |
| Update Stock stays on and the branch's TIS Device Initialization has a `default_stores_warehouse` | `set_warehouse` becomes that warehouse | none |

### 5. Submit

On submit, `before_submit` runs `purchase_invoice.trnsPurchaseSaveReq`, and then `on_submit` runs `bin.on_submit`.

`trnsPurchaseSaveReq` first builds the payload, which contains:

- the codes from step 2
- `spplrTin`/`spplrBhfId` from the Supplier, `spplrNm` = supplier name, `spplrInvcNo` = `bill_no`
- `pchsDt` = posting date, and `cfmDt` = the current time
- `totItemCnt`, `totTaxblAmt` (= `custom_total_taxable_amount`), `totTaxAmt` (= `base_total_taxes_and_charges`) and `totAmt` (= `grand_total`), all as absolute values
- `remark`, the registrant and modifier user ids, `itemList`, and the per-band tax fields

For a return, it calls `purchase_return_information`. This adds the return's (negative) grand total to the original invoice's grand total:

| Result | Status | Payload change |
|---|---|---|
| Greater than 0 | `partial` | `rfdDt` is added |
| Equal to 0 | `full` | `wrhsDt`, `cnclReqDt` and `cnclDt` are added |
| Less than 0 | `null` | Submit stops with "Invalid, return amount is greater than original amount!" |

What happens next depends on **Update Purchase In eTIMS** and on the eTIMS Settings field `enable_queue`. The DocType default for `enable_queue` is 1; on this site it is 0.

| Update Purchase In eTIMS | `enable_queue` | Behaviour |
|---|---|---|
| Unticked | any | Nothing is sent. The app writes a debug log line "eTIMS purchase skipped for {name}" and calls `stockIOSaveReq`. That function builds the stock payload and returns without posting, because the same flag is off. |
| Ticked | 1 | `queue_processor.enqueue_invoice` stores the payload with endpoint `insert_purchase`, sets **eTIMS Queue Status** to `Queued` and shows "Purchase invoice queued for eTIMS submission" (blue). Submission completes at once. |
| Ticked | 0 | `KRAClient().insert_purchase` posts `insertTrnsPurchase` synchronously. If KRA returns an `Error`, submit fails with the KRA text. A connection, timeout or HTTP error is logged to Error Log as "eTIMS Purchase Invoice Error", and submit fails with "eTIMS Error: …". On success the app calls `stockIOSaveReq`, ticks **Purchase Updated In eTIMS** and shows "Purchase invoice synced to eTIMS successfully". |

`stockIOSaveReq` sends `insertStockIO` with:

- `sarTyCd` `02` for a purchase, or `12` for a return
- `sarNo` taken from the branch's next stock number
- taxable amounts from the rows that have `custom_maintain_stock` = 1 and Tax Code `B` or `E`

If KRA rejects the stock movement, the app logs the error to Error Log ("eTIMS Purchase Stock IO Error") and does **not** block the submit.

After submit, `bin.on_submit` updates the KRA stock master. If the user has no branch, the step is skipped. Otherwise, for each row with **Maintain Stock** ticked, it:

1. reads the remaining quantity (`rsdQty`) from the Bin of the branch's Stores warehouse
2. posts `saveStockMaster`, but only when **Update Purchase In eTIMS** is ticked
3. sets the row's `custom_stock_master_updated` to 1
4. finishes with "eTIMS Master Stock updated for {n} item(s)" (green)

Steps 3 and 4 happen even when the box is unticked and nothing was sent. They also happen when KRA returns an `Error`, because `save_stock_master` returns the error instead of raising it. Only a missing record or a connection error counts as a failure: the app logs it to Error Log ("eTIMS Stock Master Error") and the message becomes **Partial eTIMS update** or **eTIMS update failed**.

If no Stores warehouse exists, the step stops with "No Stores warehouse exists in the system. Create a Warehouse with Type=Stores (not a group) — and ideally link it to Tax Branch Office '{branch}' via the 'Tax Branch Office' field." This happens even with the box unticked, because the Bin quantity is read first.

> **Unverified:** not exercised (production device). The only TIS Device Initialization on the documentation site is in Production mode, so the documentation site never submitted a Purchase Invoice with **Update Purchase In eTIMS** ticked. The sandbox invoice `ACC-PINV-2026-00001` was submitted with the box unticked.

### 6. Follow the queue status

With the queue on, the form shows a headline **eTIMS Status: {status}**. The colour is blue for Queued, orange for Processing, green for Sent and red for Failed. The status lives in `custom_etims_queue_status`, a read-only, no-copy field with options blank, `Queued`, `Processing`, `Sent` and `Failed`.

Three hidden fields support the queue:

- `custom_etims_retry_count`
- `custom_etims_last_error` (first 2000 characters of the last error)
- `custom_etims_queue_entry` (the [eTIMS Invoice Queue](../reference/etims-invoice-queue.md) row)

When the status is `Failed`, **eTIMS Actions > Retry eTIMS** calls `queue_processor.retry_single_entry` and shows "Invoice re-queued for eTIMS".

After the queue processor succeeds, it:

1. ticks `custom_item_updated_in_tims` and saves the invoice with `ignore_validate_update_after_submit`
2. calls `stockIOSaveReq`

A stock IO error at this point is logged as "eTIMS Stock IO Error (post-queue): {name}". Retries and the five-minute `retry_failed_invoices` job are described in [Invoice Queue and Retry](./invoice-queue-and-retry.md).

## Reverse invoicing (not reachable)

`trnsPurchaseSaveReq` starts with a branch for buyer-initiated reverse invoices. It runs only when `custom_is_reverse_invoice` is set, and it then calls `handle_reverse_invoice`, which posts `saveTrnsSalesOsdc`. The form script also has a matching blue banner, "Reverse Invoice mode — generating tax invoice on behalf of supplier".

The field `custom_is_reverse_invoice` does not exist on the Purchase Invoice on this site. It is not among the app's custom field fixtures either. The branch therefore never runs. `handle_reverse_invoice` also reads `custom_supplier_vat_registered` and `custom_supplier_pin` from the Purchase Invoice, and neither field exists there.

## How to verify

- In the form: **Purchase Updated In eTIMS** is ticked (synchronous path), or the headline reads **eTIMS Status: Sent** (queue path).
- In the [eTIMS Invoice Queue](../reference/etims-invoice-queue.md) list: the row named in `custom_etims_queue_entry` is in status Sent.
- In **Error Log**: there is no "eTIMS Purchase Invoice Error" or "eTIMS Purchase Stock IO Error" entry for the invoice.
- The next day: **KRA Match Status** changes from `Pending` after [reconciliation](./kra-purchase-pull.md#reconciliation). This requires the supplier to have reported the sale to KRA.

## Common errors

| Message | Cause | Fix |
|---|---|---|
| Invalid, return amount is greater than original amount! | The return's grand total is larger than the original invoice's | Reduce the return quantities. |
| eTIMS Error: … | Connection, timeout or HTTP error on the synchronous path | Check the network and KRA availability, then submit again; or turn on the queue so failures retry. |
| KRA error text (submit blocked) | KRA returned `Error` for `insertTrnsPurchase` | Read the text against [Error Codes](../administration/error-codes.md); usually an unregistered item, a wrong supplier PIN or a duplicate invoice number. |
| Error calculating tax amounts: … | A tax account or template referenced by the items does not exist | Fix the item tax template or the tax rows. |
| Item {code} not found or is disabled | An item row refers to a disabled item when the eTIMS item list is built | Enable the item or remove the row. |
| eTIMS Status: Failed | Queue processing failed; the reason is in `custom_etims_last_error` | Use **eTIMS Actions > Retry eTIMS** after fixing the cause. |

## Related pages

- [Purchase Invoice custom fields](../reference/purchase-invoice-custom-fields.md)
- [Invoice Checker](./invoice-checker.md)
- [Payment Validation](./payment-validation.md)
- [KRA Purchase Pull and Reconciliation](./kra-purchase-pull.md)
- [Credit Notes and Returns](./credit-notes-and-returns.md)
- [Invoice Queue and Retry](./invoice-queue-and-retry.md)
- [Stock Movements](./stock-movements.md)
