---
title: eTIMS Fields Reference
order: 170
---

This page documents every custom field that the `kenya_etims_compliance` app adds to ERPNext DocTypes, insofar as they are read, written, or displayed by Coale POS. Fields added only to Purchase Invoice, Supplier, Item, Warehouse, Stock Entry, or BOM are not listed here — see the [kenya_etims_compliance reference](../../kenya-etims-compliance/reference/README.md) for the full field inventory.

Source files:
- `kenya_etims_compliance/fixtures/custom_field.json` — POS Profile field
- `kenya_etims_compliance/custom/account.json` — Account field
- `kenya_etims_compliance/custom/sales_invoice.json` — Sales Invoice fields (56 entries)
- `kenya_etims_compliance/doctype/etims_settings/etims_settings.json` — eTIMS Settings fields

---

## POS Profile

| Fieldname | Label | Type | Default | Hidden | Description |
|---|---|---|---|---|---|
| `custom_enable_etims_signing` | Enable eTIMS Signing | Check | 0 | No | Automatically enables eTIMS signing on Sales Invoices created from this POS Profile. Read by `pos.py:get_pos_profile_details` (~line 1662). |

Source: `fixtures/custom_field.json`, `dt = "POS Profile"`.

**How Coale POS uses it**: `get_pos_profile_details` returns this value to the frontend as `custom_enable_etims_signing`. `ReceiptSendDialog.vue` and `etimsGate.js` gate all signing waits on this flag. On the server, `kenya_etims_compliance/custom_methods/sales_invoice.py:validate` reads the invoice's `pos_profile` and sets `custom_update_invoice_in_tims = 1` when this flag is on.

---

## Account

| Fieldname | Label | Type | Default | Hidden | Description |
|---|---|---|---|---|---|
| `custom_tax_code` | Tax Code | Data | — | No | KRA tax classification code for the account. Used when building the eTIMS sales line items payload. Valid codes: A = VAT Standard, B = VAT Zero-Rated, C = VAT Exempt, D = Non-VAT. |

Source: `custom/account.json`, `dt = "Account"`.

**How Coale POS uses it**: `utils/tax_helpers.py` reads `custom_tax_code` from the tax account when building per-line eTIMS tax data. Accounts without a code default to `A` (VAT Standard) in the queue payload.

---

## eTIMS Settings

These fields are added to the `eTIMS Settings` DocType by the `etims_settings.json` definition in `kenya_etims_compliance`. They control the POS print-wait behaviour.

| Fieldname | Label | Type | Default | Description |
|---|---|---|---|---|
| `wait_for_etims_before_print` | Wait for eTIMS before printing receipt | Check | 1 | When on, the POS holds the print dialog briefly so the QR code can be included on the first receipt. Turn off to print immediately without waiting; the QR auto-reprints when signing completes. |
| `etims_print_wait_seconds` | eTIMS print wait (seconds) | Int | 6 | Maximum wait (seconds) for the `etims_invoice_signed` realtime event before proceeding to print without QR. |

Source: `etims_settings.json` lines 307–319 (fieldnames at those approximate positions).

**How Coale POS reads these**: `api/pos.py:get_pos_profile_details` (~line 1636–1643):

```python
etims_wait_before_print = frappe.db.get_single_value(
    "eTIMS Settings", "wait_for_etims_before_print"
) or 0
etims_print_wait_seconds = frappe.db.get_single_value(
    "eTIMS Settings", "etims_print_wait_seconds"
) or 6
```

These are returned to the frontend and passed to `waitForEtimsSigned` as `timeoutMs = etims_print_wait_seconds * 1000`.

---

## Sales Invoice

`kenya_etims_compliance` adds a **eTIMS Details** tab to the Sales Invoice form with the fields below. All fieldnames are prefixed `custom_`.

### Visibility

Fields marked **Hidden** are set via `"hidden": 1` in the JSON and do not appear on the Frappe form view. They are written and read only by server-side code.

### eTIMS Control Fields

| Fieldname | Label | Type | Hidden | Description |
|---|---|---|---|---|
| `custom_update_invoice_in_tims` | Update Invoice In eTIMS | Check | No | When checked, the queue processor will (re-)submit this invoice to KRA. Auto-set to 1 on submit by `sales_invoice.py:validate` when the POS Profile has signing enabled. Can be set manually to trigger a re-send. |
| `custom_update_sales_to_etims` | Registered In eTIMS | Check | No | Set to 1 by the queue processor after KRA confirms successful signing. Read by `get_etims_signing_status` to determine if the invoice is signed. |
| `custom_etims_queue_status` | eTIMS Queue Status | Select | No | Queue lifecycle state. Options: `Queued`, `Processing`, `Sent`, `Failed`. Displayed on the eTIMS Details tab. |
| `custom_etims_last_error` | eTIMS Last Error | Small Text | **Yes** | Last error message from KRA or the queue processor. Not shown on the form; visible in raw document API or bench console. Example: `saveTrnsSalesOsdc error (999): Unrecognized error code: 999 — Contact KRA support`. |
| `custom_etims_retry_count` | eTIMS Retry Count | Int | **Yes** | Number of times the queue processor has retried sending this invoice. Compared against **Queue Max Retries** in eTIMS Settings to decide when to mark as Failed. |
| `custom_etims_queue_entry` | eTIMS Queue Entry | Link | **Yes** | Link to the `eTIMS Invoice Queue` entry for this invoice. Hidden. |
| `custom_etims_idempotency_key` | eTIMS Idempotency Key | Data | **Yes** | KRA-side deduplication key. Hidden. |

### eTIMS Receipt Fields

These fields are populated by the queue processor on successful KRA signing.

| Fieldname | Label | Type | Hidden | Description |
|---|---|---|---|---|
| `custom_invoice_number` | Invoice Number | Int | No | KRA sequential invoice number assigned before submission. |
| `custom_receipt_qr_url` | Receipt QR URL | Small Text | **Yes** | KRA receipt verification URL embedded in the QR code. Hidden on the form; read by `get_etims_signing_status` and passed to the print format. |
| `custom_receipt_qr_code` | Receipt QR Code | Data | No | QR payload data. |
| `custom_receipt_signature` | Receipt Signature | Data | No | KRA receipt signature. |
| `custom_receipt_label` | Receipt Label | Data | No | Two-character label combining sales type and receipt type, e.g. `NS` = Normal Sale, `CS` = Copy Sale. Printed on the receipt. |
| `custom_receipt_copy_count` | Receipt Copy Count | Int | No | Number of reprints issued for this invoice. Incremented by `registerProvisionalReprint` / `reprintQrCopy`. |
| `custom_current_receipt_number` | Current Receipt Number | Data | No | Filled by KRA on successful signing. |
| `custom_total_receipt_number` | Total Receipt Number | Data | No | Total receipts issued on the SCU at time of signing. |
| `custom_internal_data` | Internal Data | Data | No | KRA internal data field. |
| `custom_receipt_type_code` | Receipt Type Code | Select | No | `S` = Sale, `R` = Credit Note after Sale. |
| `custom_sales_type_code` | Sales Type Code | Select | No | `N` = Normal, `P` = Proforma, `C` = Copy, `T` = Training. |

### eTIMS Tax and Summary Fields

These are computed before submission and sent as part of the KRA payload.

| Fieldname | Label | Type | Hidden | Description |
|---|---|---|---|---|
| `custom_tax_branch_office` | Tax Branch Office | Link | No | Branch office code (`00` = head office). Comes from the TIS Device's `branch_id`. |
| `custom_sales_control_unit` | Sales Control Unit | Data | No | SCU serial number from the TIS Device (e.g. `KRACU0300000789`). |
| `custom_payment_type_code` | Payment Type Code | Select | No | `01` = Cash, `02` = Credit, `03` = Cash/Credit, `04` = Bank Check, `05` = Debit & Credit Card, `06` = Mobile Money, `07` = Other. |
| `custom_invoice_status_code` | Invoice Status Code | Select | No | `01` = Wait for Approval, `02` = Approved, `03` = Cancel Request, `04` = Cancelled, `05` = Credit Note Generated, `06` = Transferred. |
| `custom_item_count` | Item Count | Int | No | Number of line items on the invoice. |
| `custom_total_before_discount` | Total Before Discount | Currency | No | Gross total before discounts. |
| `custom_total_discount_amount` | Total Discount Amount | Currency | No | Total discount amount. |
| `custom_total_taxable_amount` | Total Taxable Amount | Currency | No | Net taxable amount (excluding VAT). |
| `custom_total_nontaxable_amount` | Total Non-Taxable Amount | Currency | No | Net non-taxable amount. |
| `custom_etims_exchange_rate` | eTIMS Exchange Rate | Float | No | Exchange rate at time of signing (for multi-currency invoices). |
| `custom_original_currency_amount` | Original Currency Amount | Currency | No | Amount in the original (non-KES) currency. |

### eTIMS Reference Fields

| Fieldname | Label | Type | Description |
|---|---|---|---|
| `custom_sr_number` | SR Number | Int | SR (Service Request) number from TIS. |
| `custom_invoice_number_previous` | Invoice Number Previous | Data | Previous KRA invoice number (for amendments). |
| `custom_original_invoice_number` | Original Invoice Number | Int | For credit notes: the KRA invoice number of the original sale. |
| `custom_credit_note_reason_code` | Credit Note Reason Code | Select | KRA reason code for the credit note. |
| `custom_old_system_invoice_number` | Old System Invoice Number | Data | For migrated invoices from a legacy system. |
| `custom_control_unit_date` | Control Unit Date | Date | Date reported by the SCU at signing time. |
| `custom_control_unit_time` | Control Unit Time | Time | Time reported by the SCU at signing time. |
| `custom_control_unit_date_time` | Control Unit Date Time | Datetime | Combined datetime from the SCU. |

---

## eTIMS Invoice Queue (DocType)

`eTIMS Invoice Queue` is a DocType in `kenya_etims_compliance` (not a custom field) that tracks each signing attempt. It is referenced on the Sales Invoice via `custom_etims_queue_entry`. Key fields visible in the Queue list and used by troubleshooting:

| Field | Description |
|---|---|
| `reference_doctype` | Always `Sales Invoice` for POS submissions |
| `reference_name` | e.g. `ACC-SINV-2026-00034` |
| `api_endpoint` | `saveTrnsSalesOsdc` for standard sales invoices |
| `status` | `Queued`, `Processing`, `Sent`, `Failed` |
| `last_error` | Error text from the last failed attempt |
| `retry_count` | Number of retries |
| `queued_at` | Timestamp when the entry was added |
| `processing_at` | Timestamp of the last processing attempt |

To view the queue: **Frappe Desk → eTIMS → eTIMS Invoice Queue**.

---

## How these fields appear on the Sales Invoice form

On a Sales Invoice that has gone through Coale POS with signing enabled, click the **eTIMS Details** tab. You will see:

- **eTIMS Information** section: Tax Branch Office, Payment Type Code, Sales Control Unit, Invoice Status Code, SR Number, Sales Type Code, Receipt Type Code, Item Count, Total Discount Amount, Total Before Discount, Original Currency Amount, Total Non-Taxable Amount, Total Taxable Amount, eTIMS Exchange Rate
- **eTIMS Queue Status** field (e.g. `Sent`, `Failed`, `Queued`)
- **eTIMS Receipt Details** section: Invoice Number, Receipt Label, QR Code, Signature, Receipt Copy Count, Current/Total Receipt Number, etc.
- A banner showing **eTIMS Status: Failed** in red (or none on success) — this is a server-side validation alert added by `kenya_etims_compliance`

Screenshot of a failed invoice's eTIMS Details tab:

![Sales Invoice — eTIMS Details tab with Failed status](../images/etims-signing-04-invoice-failed-queue.png)

---

## Related pages

- [Enabling eTIMS](../workflows/enabling-etims.md)
- [eTIMS Signing at Checkout](../workflows/etims-signing-at-checkout.md)
- [eTIMS Troubleshooting](../workflows/etims-troubleshooting.md)
- [Coale POS Settings reference](coale-pos-settings.md)
- [kenya_etims_compliance reference](../../kenya-etims-compliance/reference/README.md)
