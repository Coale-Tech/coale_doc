---
title: Sales Invoice — eTIMS Custom Fields
order: 410
---

# Sales Invoice — eTIMS Custom Fields

The `kenya_etims_compliance` app adds custom fields to the stock ERPNext **Sales Invoice** DocType. These fields are installed as fixtures (`fixtures/custom_field.json` and database records created during install). They appear in the Sales Invoice form and are populated by the app's hooks and background workers.

This page documents only the eTIMS-relevant custom fields. Other custom fields visible on your site (e.g. `lease_information`, `job_card`, `shopify_order_id`, `workflow_state`) were added by other modules or apps and are out of scope.

## Field table — eTIMS toggle and identification

| Label | Fieldname | Type | R/W | Depends on | Description |
|---|---|---|---|---|---|
| Update Invoice In TIMS | `custom_update_invoice_in_tims` | Check | RW | `!doc.__islocal` (hidden on new) | Master switch. Tick to enrol this invoice in eTIMS processing. When unticked, no queue entry is created and no fiscal fields are populated. |
| Invoice Number | `custom_invoice_number` | Int | RW | `custom_update_invoice_in_tims` | Sequential eTIMS invoice number allocated by `insert_invoice_number` on first save. Once assigned it is never re-allocated (subsequent saves keep the existing value). |
| Original Invoice Number | `custom_original_invoice_number` | Int | RW | `custom_update_invoice_in_tims` | For credit notes: the `custom_invoice_number` of the invoice being reversed. Copied from the original invoice when a return is created. |
| Invoice Number Previous | `custom_invoice_number_previous` | Data | RW | `custom_update_invoice_in_tims` | Previous invoice number in the sequence (informational). |
| Old System Invoice Number | `custom_old_system_invoice_number` | Data | RW | — | Free-text reference to an invoice number from a legacy system (pre-eTIMS migration). Appears in the list view. |
| Sales Control Unit | `custom_sales_control_unit` | Data | RW | `custom_update_invoice_in_tims` | Sales Control Unit ID from the active TIS Device Initialization for the user's branch. Set automatically on first save. |
| Sales Control Unit ID | `custom_sales_control_unit_id` | Link → TIS Device | RW | — | Link to the specific TIS Device Initialization record. |
| SR Number | `custom_sr_number` | Int | RW | — | Stock Release Number assigned from the eTIMS Stock Release Number sequence. |
| Tax Branch Office | `custom_tax_branch_office` | Link → Tax Branch Office | RW | `custom_update_invoice_in_tims` | KRA branch identifier; set to the submitting user's branch. |

## Field table — eTIMS Information section (visible when Update Invoice In TIMS is ticked)

| Label | Fieldname | Type | R/W | Depends on | Description |
|---|---|---|---|---|---|
| Sales Type Code | `custom_sales_type_code` | Select | RW | — | KRA sales type: `C` Copy, `N` Normal, `P` Proforma, `T` Training. Auto-set by the form script; `N` is the default for submitted invoices. |
| Payment Type Code | `custom_payment_type_code` | Select | RW | — | KRA payment method: `01` Cash, `02` Credit, `03` Cash/Credit, `04` Bank Cheque, `05` Debit/Credit Card, `06` Mobile Money, `07` Other. |
| Receipt Type Code | `custom_receipt_type_code` | Select | RW | — | `S` Sale (normal), `R` Credit Note after Sale. Auto-set by form script from `is_return`. |
| Invoice Status Code | `custom_invoice_status_code` | Select | RW | — | KRA invoice status: `01` Wait for Approval, `02` Approved, `03` Cancel Request, `04` Cancelled, `05` Credit Note Generated, `06` Transferred. |
| Credit Note Reason Code | `custom_credit_note_reason_code` | Select | RW | `doc.is_return==1` | KRA reason code for a return. Only visible when Is Return is ticked. Values: `01`–`06` (see [eTIMS Credit Note Reason](etims-credit-note-reason.md)). |

## Field table — submission status

| Label | Fieldname | Type | R/W | Description |
|---|---|---|---|---|
| Registered In TIMs | `custom_update_sales_to_etims` | Check | RW | Set to `1` by the background worker after KRA accepts the submission. Visible only when `custom_update_invoice_in_tims` is checked. |
| Receipt Copy Count | `custom_receipt_copy_count` | Int | RO | Number of copy receipts printed via **eTIMS Actions > Print Copy**. Incremented by `increment_copy_count`. Shown on form with helper text. |
| Receipt Label | `custom_receipt_label` | Data | RO | Two-character KRA receipt label: `NS`, `NC`, `CS`, `CC`, `TS`, `TC`, or `PS`. Set by `get_receipt_label` during payload build. |
| eTIMS Queue Status | `custom_etims_queue_status` | Select | RO | Queue processing status mirrored from the eTIMS Invoice Queue entry: `Queued`, `Processing`, `Sent`, `Failed`. Displayed as a coloured headline indicator on the form. |
| eTIMS Queue Entry | `custom_etims_queue_entry` | Link → eTIMS Invoice Queue | RO hidden | Name of the linked queue entry. Not visible in the form UI; used by the **Retry eTIMS** button handler. |
| eTIMS Last Error | `custom_etims_last_error` | Small Text | RO hidden | Last error message mirrored from the queue entry on failure. |
| eTIMS Retry Count | `custom_etims_retry_count` | Int | RO hidden | Retry count mirrored from the queue entry. |
| eTIMS Idempotency Key | `custom_etims_idempotency_key` | Data | RW hidden | Internal key used to prevent duplicate submissions in edge-case retries. Not shown in the UI. |

## Field table — eTIMS Receipt Details section (visible when Registered In TIMs is ticked)

| Label | Fieldname | Type | R/W | Description |
|---|---|---|---|---|
| Current Receipt Number | `custom_current_receipt_number` | Data | RO | KRA `curRcptNo` — sequential receipt counter at the control unit. |
| Total Receipt Number | `custom_total_receipt_number` | Data | RO | KRA `totRcptNo` — cumulative count of all receipts at the control unit. |
| Internal Data | `custom_internal_data` | Data | RO | KRA `intrlData` — encrypted verification string. Displayed hyphen-grouped on printed receipts. |
| Receipt Signature | `custom_receipt_signature` | Data | RO | KRA `rcptSign` — short cryptographic signature. Used to build the QR verification URL. |
| Control Unit Date Time | `custom_control_unit_date_time` | Datetime | RO | Parsed KRA `sdcDateTime` (full datetime). |
| Control Unit Date | `custom_control_unit_date` | Date | RO | Date portion of `sdcDateTime`. |
| Control Unit Time | `custom_control_unit_time` | Time | RO | Time portion of `sdcDateTime`. |
| Receipt QR Code | `custom_receipt_qr_code` | Data | RO | File URL of the QR PNG attachment (e.g. `/private/files/XXXX-XXXX-XXXX-XXXX.png`). |
| Receipt QR URL | `custom_receipt_qr_url` | Small Text | RO hidden | Full KRA verification URL encoded in the QR code. |

## Field table — tax computation fields

These fields are populated by `insert_invoice_number` on every save and are used in the KRA payload and print formats.

| Label | Fieldname | Type | R/W | Description |
|---|---|---|---|---|
| Total Taxable Amount | `custom_total_taxable_amount` | Currency | RW | Sum of VAT-bearing line amounts (base). |
| Total Non-Taxable Amount | `custom_total_nontaxable_amount` | Currency | RW | Sum of non-VAT line amounts (base). |
| Total Discount Amount | `custom_total_discount_amount` | Currency | RW | Total discount across all items. |
| Total Before Discount | `custom_total_before_discount` | Currency | RW | Grand total before discounts are applied (`grand_total + total_discount`). |
| Item Count | `custom_item_count` | Int | RW | Number of line items; sent as `totItemCnt` in the KRA payload. |
| Original Currency Amount | `custom_original_currency_amount` | Currency | RO | Original invoice amount in the transaction currency (for multi-currency invoices). |
| eTIMS Exchange Rate | `custom_etims_exchange_rate` | Float | RO | Exchange rate used to convert the original currency amount to KES. |

## Form script behaviour (`sales_invoice.js`)

The form script (`custom_methods/sales_invoice.js`) adds the following client-side behaviour:

| Event | What happens |
|---|---|
| `onload` / `is_return` | Calls `updateSalesType(frm)`: if `is_return = 1`, sets Sales Type Code = `N`, Receipt Type Code = `R`, Invoice Status Code = `05`; otherwise sets Sales Type Code = `N`, Receipt Type Code = `S`, Invoice Status Code = `02`. Refreshes those three fields. |
| `pos_profile` | Reads `custom_enable_etims_signing` from the selected POS Profile; if enabled, ticks `custom_update_invoice_in_tims` automatically. |
| `refresh` | Adds the `eTIMS Status` headline indicator (blue=Queued, orange=Processing, green=Sent, red=Failed). Shows **Retry eTIMS** button when status=Failed. Adds **Search Sales Transaction**, **Print Copy**, **Show QR Code**, and **Send to eTIMS** buttons to the **eTIMS Actions** group. Adds green indicator `Submitted to eTIMS: {invoice_number}` when signed. |
| `after_save` | When `update_stock = 1` and `set_warehouse` is set, refreshes those warehouse fields. |
| `custom_search_sales_transaction` | Calls `searchSalesTrnsReq` with the invoice number and displays the raw KRA response in a dialog. |

## VAT obligation enforcement

Before every save, `enforce_vat_obligation` checks eTIMS Settings → **VAT Obligation**. If the value is `Not Registered`, all tax rows whose account carries a non-zero VAT rate are silently removed from the invoice before ERPNext computes taxes. This ensures the submitted invoice and the KRA payload both contain no VAT.

## POS Profile integration

The **POS Profile** DocType gains a `custom_enable_etims_signing` checkbox (Check field, inserted after `disabled`). When a POS Profile with this checkbox ticked is selected on a Sales Invoice, the form script automatically ticks **Update Invoice In TIMS** — removing the need for POS cashiers to manually enable eTIMS on each invoice.

## Whitelisted API methods

| Method | Call from | Purpose |
|---|---|---|
| `sales_invoice.searchSalesTrnsReq(invoice_no, last_req_dt)` | Client (eTIMS Actions menu) | Search KRA for a specific invoice by number. |
| `sales_invoice.selectSalesTrnsInfoReq(invoice_no)` | Client | Retrieve full KRA detail for one invoice. |
| `sales_invoice.sign_submitted_invoice(invoice_name)` | Client (Send to eTIMS button) | Queue a submitted invoice that was originally submitted without eTIMS signing. |
| `etims_status.get_etims_signing_status(invoice_name)` | Client (POS wait gate) | Lightweight status check used by POS screens to poll for signing completion. |
| `queue_processor.retry_single_entry(queue_entry_name)` | Client (Retry eTIMS button) | Manually retry one failed queue entry. |

## Related pages

- [Sales Invoice Sync](../workflows/sales-invoice-sync.md)
- [Credit Notes and Returns](../workflows/credit-notes-and-returns.md)
- [Receipts and QR Codes](../workflows/receipts-and-qr-codes.md)
- [eTIMS Sales Receipt](etims-sales-receipt.md)
- [eTIMS Invoice Queue](etims-invoice-queue.md)
- [eTIMS Credit Note Reason](etims-credit-note-reason.md)
