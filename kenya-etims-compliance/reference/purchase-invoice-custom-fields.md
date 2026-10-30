---
title: Purchase Invoice custom fields
order: 400
---

# Purchase Invoice custom fields

The app adds 33 fields to the ERPNext **Purchase Invoice** and 3 to its child table **Purchase Invoice Item**. They hold four kinds of data:

- the KRA purchase payload codes
- the [eTIMS Invoice Queue](etims-invoice-queue.md) state
- the [Invoice Checker](../workflows/invoice-checker.md) result
- the [reconciliation](../workflows/kra-purchase-pull.md#reconciliation) result

The list below is read from the **Custom Field** records on the documentation site. They are shipped as fixtures in `fixtures/custom_field.json`, `kenya_etims_compliance/custom/purchase_invoice.json` and `purchase_invoice_item.json`, and the queue fields also come from `custom_methods/install_queue_fields.py`.

![Purchase Invoice Details tab with the eTIMS fields](../images/purchase-invoice-sync-02-form-etims-section.png)

![eTIMS Information section](../images/purchase-invoice-sync-04-etims-information.png)

![eTIMS Invoice Verification section on the More Info tab, after a manual verification](../images/invoice-checker-02-verification-section.png)

## Purchase Invoice: Details tab

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Branch ID | `custom_branch_id` | Link (Tax Branch Office) | No | Placed after `supplier_name` and fetched from `supplier.custom_branch_id`. The app's code does not read it: the purchase payload takes the supplier's branch from the Supplier record. |
| Update Purchase In eTIMS | `custom_update_purchase_in_tims` | Check | No | Placed after `company`. It gates every KRA call on submit (`insertTrnsPurchase`, `insertStockIO`, `saveStockMaster`). See [Purchase Invoice Sync](../workflows/purchase-invoice-sync.md). |
| eTIMS Idempotency Key | `custom_etims_idempotency_key` | Data, hidden | No | Fixture field. No code in the app reads or writes it on the Purchase Invoice. |
| KRA Match Status | `custom_kra_match_status` | Select, read-only | No | Options `Pending`, `Matched`, `Mismatched`, `Not in KRA`; it shows `Pending` until set. It is a standard list filter. Written by `reconciliation.run_reconciliation`. |
| KRA Variance Amount | `custom_kra_variance_amount` | Currency, read-only | No | Our `base_grand_total` minus KRA's total, written by reconciliation for the best candidate. |
| Purchase Updated In eTIMS | `custom_item_updated_in_tims` | Check | No | Set to 1 after KRA accepts the purchase, either synchronously or by the queue processor. |
| eTIMS Queue Status | `custom_etims_queue_status` | Select, read-only, no copy | No | Options blank, `Queued`, `Processing`, `Sent`, `Failed`. Drives the **eTIMS Status** headline and the **Retry eTIMS** button. |
| eTIMS Retry Count | `custom_etims_retry_count` | Int, hidden, read-only, no copy | No | The queue entry's retry count, copied on failure. |
| eTIMS Last Error | `custom_etims_last_error` | Small Text, hidden, read-only, no copy | No | The first 2000 characters of the last queue error. |
| eTIMS Queue Entry | `custom_etims_queue_entry` | Link (eTIMS Invoice Queue), hidden, read-only, no copy | No | The queue row that carries this invoice. |
| Tax Branch Office | `custom_tax_branch_office` | Link (Tax Branch Office) | No | Placed after `due_date`. Overwritten on every save by `insert_invoice_number` with the current user's branch id. |
| Purchase Is From eTIMS | `custom_purchase_is_from_etims` | Check | No | Set when the invoice was created from an [eTIMS Purchase Invoice](etims-purchase-invoice.md). Reconciliation marks such submitted invoices `Matched`. |
| eTIMS Purchase Invoice | `custom_etims_purchase_invoice` | Link (eTIMS Purchase Invoice) | No | Shown only when `custom_purchase_is_from_etims == 1`. Back-link to the pulled KRA record. |

## Purchase Invoice: eTIMS Information section

The section break `custom_tims` ("eTIMS Information") is placed after `amended_from`. `custom_column_break_pph4s` splits it into two columns.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Invoice Number | `custom_invoice_number` | Int | No | eTIMS purchase number (`invcNo`). Assigned once per invoice on the first save, from the branch's counter. |
| Original Invoice Number | `custom_original_invoice_number` | Int | No | `orgInvcNo`, fetched from `return_against.custom_invoice_number`. |
| Registration Type Code | `custom_registration_type_code` | Select | No | `A` Automatic (default), `M` Manual. |
| Purchase Type Code | `custom_purchase_type_code` | Select | No | `C` Copy, `N` Normal (default), `P` Proforma, `T` Training. |
| Receipt Type Code | `custom_receipt_type_code` | Select | No | `P` Purchase (default), `R` Credit Note after Purchase. The form script sets `R` when **Is Return** is ticked. |
| Payment Type Code | `custom_payment_type_code` | Select | No | `01` Cash (default) to `07` Other; see the field description in the form. |
| Purchase Status Code | `custom_purchase_status_code` | Select | No | `01`–`06`, default `02` Approved. The form script sets `05` (Credit Note Generated) on a return. |
| Total Taxable Amount | `custom_total_taxable_amount` | Currency | No | Placed after `section_break_49` in the totals area. Computed on save and sent as `totTaxblAmt`. |
| Total Non-Taxable Amount | `custom_total_nontaxable_amount` | Currency | No | Computed on save. |

## Purchase Invoice: eTIMS Invoice Verification section

The section break `custom_etims_verification_section` is placed after `terms_section_break`, so it appears on the **More Info** tab. It is collapsible. Except for **Supplier CU Invoice No**, every field here is read-only and no-copy. Amending or duplicating an invoice therefore never copies a verification.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Supplier CU Invoice No | `custom_supplier_cu_invoice_no` | Data | No | The control-unit number from the supplier's fiscal receipt: `KRACU…/seq` (eTIMS) or a long numeric (TIMS). The checker uses it when the trader invoice number does not match. |
| Invoice Verified | `custom_invoice_verified` | Check | No | Default 0. Set by **Verify Invoice with KRA** or **Mark as Manually Verified**. Required by [Payment Validation](../workflows/payment-validation.md). |
| Verification Date | `custom_verification_date` | Datetime | No | When the invoice was verified. |
| KRA Invoice Number | `custom_kra_invoice_number` | Data | No | `invcNo` from KRA on a real match, or `MANUAL_OVERRIDE` after a manual verification. Payment Validation tests for this literal. |
| Verified Supplier PIN | `custom_supplier_pin_verified` | Data | No | The supplier PIN used for a successful KRA match. Not set by a manual verification. |
| QR Code | `custom_qr_code` | Small Text | No | KRA `qrCode` on a match, or `MANUAL_VERIFICATION: {reason}`. Shown by **Show QR Code**. |
| Manual Verification Reason | `custom_verification_override_reason` | Small Text | No | The reason typed in the **Manual Verification Override** dialog. |
| KRA Reconciliation Acceptance Reason | `custom_kra_acceptance_reason` | Small Text | No | Description: "Why this invoice was accepted as an unmatched reconciliation exception". No code in the app writes it. |

`custom_kra_invoice_number` has `insert_after` = `column_break_etims_verify`. That field does not exist, so Frappe places the field at the end of the section.

## Purchase Invoice Item

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Tax Code | `custom_tax_code` | Data | No | Placed after `item_tax_template`. Fetched from `item_code.custom_taxation_type_code` (KRA band A–E). Stock IO counts taxable value only for bands `B` and `E`. |
| Maintain Stock | `custom_maintain_stock` | Check | No | Fetched from `item_code.is_stock_item`. Rows with 1 get a stock master update on submit. |
| Stock Master Updated | `custom_stock_master_updated` | Check | No | Set to 1 by `bin.on_submit` after the stock master step for the row; see the caveat in [Purchase Invoice Sync](../workflows/purchase-invoice-sync.md#5-submit). |

## Events attached to Purchase Invoice

| Event | Handler | Purpose |
|---|---|---|
| `before_save` | `custom_methods.purchase_invoice.validate` | Re-allocates a duplicate Invoice Number |
| `on_update` | `custom_methods.purchase_invoice.insert_invoice_number` | Invoice Number, tax amounts, branch, Update Stock rules |
| `on_change` | `custom_methods.purchase_invoice.add_taxes` | Tax rows from item tax templates |
| `before_submit` | `custom_methods.purchase_invoice.trnsPurchaseSaveReq` | KRA purchase and stock IO |
| `on_submit` | `custom_methods.bin.on_submit` | KRA stock master |

Form script: `custom_methods/purchase_invoice.js` (registered under `doctype_js`). See [Invoice Checker](../workflows/invoice-checker.md) for its buttons.

## Related pages

- [Purchase Invoice Sync](../workflows/purchase-invoice-sync.md)
- [Invoice Checker](../workflows/invoice-checker.md)
- [Payment Validation](../workflows/payment-validation.md)
- [KRA Purchase Pull and Reconciliation](../workflows/kra-purchase-pull.md)
- [Supplier custom fields](supplier-custom-fields.md)
- [Custom fields (developer)](../developer/custom-fields.md)
