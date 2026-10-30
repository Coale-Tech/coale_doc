---
title: Invoice Checker
order: 50
---

# Invoice Checker

The Invoice Checker confirms that a supplier's invoice exists in KRA's records before you pay it. It works from the Purchase Invoice form:

- **Verify Invoice with KRA** looks the invoice up, first in the locally pulled [eTIMS Purchase Register Entry](../reference/etims-purchase-register-entry.md) records and then in KRA's purchase list.
- **Mark as Manually Verified** records an audited override.

Both actions fill the **eTIMS Invoice Verification** section ([Purchase Invoice custom fields](../reference/purchase-invoice-custom-fields.md#purchase-invoice-etims-invoice-verification-section)). [Payment Validation](./payment-validation.md) then allows or blocks payment based on that section.

## Goal

Pay only for purchases that KRA knows about, because only those are deductible. Where KRA cannot confirm an invoice, record who accepted it and why.

## Prerequisites

- The Purchase Invoice is saved; it may be draft or submitted. The buttons do not appear on an unsaved invoice.
- The supplier has a **Supplier Pin** ([Supplier custom fields](../reference/supplier-custom-fields.md)).
- The invoice has **Supplier Invoice No** (`bill_no`) or **Supplier CU Invoice No** (`custom_supplier_cu_invoice_no`). If both are empty, the app uses the Purchase Invoice name as the trader invoice number.
- You have **write** permission on Purchase Invoice. Both calls check `can_modify_doctype("Purchase Invoice", "write")` and otherwise throw "Not permitted".

## Steps

### 1. Open the eTIMS Actions menu

Open the Purchase Invoice (`/desk/purchase-invoice/<name>`) and click **eTIMS Actions**. While **Invoice Verified** is unticked, the menu offers **Verify Invoice with KRA** and **Mark as Manually Verified**. The orange headline in the screenshot comes from the [supplier PIN check](./supplier-pin-verification.md).

![eTIMS Actions menu on sandbox invoice ACC-PINV-2026-00001 with Verify Invoice with KRA and Mark as Manually Verified](../images/invoice-checker-01-etims-actions-menu.png)

### 2. Verify Invoice with KRA

Click **Verify Invoice with KRA**. The form freezes with "Verifying invoice with KRA eTIMS..." and calls `custom_methods.purchase_invoice.verify_supplier_invoice(docname)`, which works as follows:

1. If the invoice is already verified, it returns at once.
2. It reads the supplier's `custom_supplier_pin`. If the PIN is empty, the dialog shows the reason "Please set the Tax PIN for this supplier in the Supplier master."
3. It sets the identifiers: invoice number = `bill_no`, or the document name if that is empty; CU number = `custom_supplier_cu_invoice_no`; date = `bill_date`, or `posting_date` if that is empty; amount = `grand_total`.
4. **Local fast path.** It looks for an eTIMS Purchase Register Entry with the same `supplier_pin` and `kra_invoice_number` = the invoice number, and then the CU number. A match counts as success without calling KRA. Register entries store `kra_invoice_number` as an **Int**, so an alphanumeric bill number such as `DOCS-Purchases-INV-001` can never match locally.
5. **KRA lookup.** Otherwise it calls `eTIMS.invoiceCheckerReq`, which posts `selectTrnsPurchaseSalesList` with `lastReqDt` set to 90 days before the invoice date. It then searches the returned `saleList` for a record that matches either:
   - the trader number: `spplrInvcNo` equals the invoice number and, when a PIN is known, `spplrTin` equals the PIN; or
   - the CU number. In the eTIMS format `KRACU…/seq`, `spplrSdcId`/`bcncSdcId` must equal the CU id and `sdcRcptNo`/`totSdcRcptNo` must equal the sequence. In the TIMS numeric format, the value must equal any of `sdcRcptNo`, `totSdcRcptNo`, `spplrInvcNo`, `rcptNo` or `intrlData`.

   The first match wins. A total difference above 0.01 is recorded in the response as `_variance` but **does not stop verification**.
6. **On success** it writes, with `update_modified=False`:
   - `custom_invoice_verified` = 1
   - `custom_verification_date` = now
   - `custom_qr_code` = KRA `qrCode`
   - `custom_kra_invoice_number` = KRA `invcNo`
   - `custom_supplier_pin_verified` = the PIN

   It shows **Verification Successful**: "Invoice verified successfully with KRA eTIMS system.", and reloads the form.
7. **On failure** it shows **Verification Failed** with the reason and a checklist.

![Verification Failed dialog: "KRA returned no purchases since 20260801. Invoice not found."](../images/invoice-checker-03-verify-result.png)

The screenshot shows a real response. KRA returned an empty list for the 90-day window, so `invoiceCheckerReq` returned "KRA returned no purchases since 20260801. Invoice not found." If KRA returns a list that does not contain the invoice, the reason is instead "Invoice not found in KRA's records since {date} (searched by trader invoice … or CU invoice …, supplier …). The supplier may not have submitted this invoice to eTIMS yet."

> **Note:** this request went to the KRA endpoint configured on the documentation site's only device, which is in Production mode. `selectTrnsPurchaseSalesList` is a read-only query. No further KRA calls were made for this page.

Every attempt, successful or not, is written to the Frappe **Error Log** (`/desk/error-log`) by `eTIMS.log_errors`, with titles such as "Invoice Verified: {no}", "Invoice Verification Failed: {no}" or "Invoice Verification Exception". The Error Log is therefore also the audit trail of verification attempts.

### 3. Mark as Manually Verified (override)

Use the override when KRA cannot confirm a legitimate invoice. Typical cases are a supplier that is not on eTIMS, a KRA outage or a small purchase. Click **eTIMS Actions > Mark as Manually Verified**. A dialog titled **Manual Verification Override** asks for **Reason for Manual Verification**, which is required.

![Manual Verification Override dialog with the Reason for Manual Verification field](../images/invoice-checker-04-manual-prompt.png)

Click **Verify**. The call `mark_invoice_as_manually_verified(docname, reason)` sets:

- `custom_invoice_verified` = 1
- `custom_verification_date` = now
- `custom_qr_code` = `MANUAL_VERIFICATION: {reason}`
- `custom_kra_invoice_number` = `MANUAL_OVERRIDE`
- `custom_verification_override_reason` = the reason

It logs "Manual Verification Override: {name}" with the reason and user to Error Log, and then shows:

![Manual Verification message: Invoice marked as manually verified. Note: This may not be accepted by KRA for tax deduction.](../images/invoice-checker-05-manual-result.png)

### 4. Check the result

The **eTIMS Invoice Verification** section is on the **More Info** tab and is collapsible.

![eTIMS Invoice Verification section after a manual verification: Invoice Verified ticked, KRA Invoice Number MANUAL_OVERRIDE, QR Code MANUAL_VERIFICATION: …](../images/invoice-checker-02-verification-section.png)

Once the invoice is verified, two things change:

- The dashboard shows the green indicator **Verified with KRA: {date}**.
- **eTIMS Actions** offers only **Show QR Code**. This button opens **KRA eTIMS QR Code** with the stored code, the verification date and the KRA invoice number. A manual override shows its `MANUAL_VERIFICATION: …` text there.

![eTIMS Actions after verification showing only Show QR Code](../images/invoice-checker-06-verified-state.png)

There is no button to undo a verification. To reverse it, a System Manager must clear the fields directly, for example with `frappe.db.set_value` in **System Console** (`/desk/system-console`). All the verification fields are read-only in the form.

## Automatic verification (not active)

`purchase_invoice.auto_verify_invoice` would verify an invoice on submit when all three of these are set:

- the eTIMS Settings field **Auto-Verify Invoices** (`auto_verify_invoices`)
- the supplier's **Auto-Verify Invoices**
- the supplier's **Registered in eTIMS**

The function is **not attached** to any Purchase Invoice event in `hooks.py`. Its own docstring tells you to add it. The three switches therefore have no effect in this version.

## Whitelisted API

| Method | Arguments | Returns |
|---|---|---|
| `kenya_etims_compliance.custom_methods.purchase_invoice.verify_supplier_invoice` | `docname` | `{verified, message, details, qr_code, verification_date}`, or `{verified: false, error/warning, message}` |
| `kenya_etims_compliance.custom_methods.purchase_invoice.mark_invoice_as_manually_verified` | `docname`, `reason` | `{success, message}` (`success: false`, "Invoice is already verified" if already verified) |
| `kenya_etims_compliance.custom_methods.purchase_invoice.get_supplier_invoice_status` | `supplier` | `{supplier, total_invoices, verified_invoices, unverified_invoices, verification_rate}` |
| `kenya_etims_compliance.custom_methods.invoice_checker.check_invoice_validity` | `invoice_no`, `supplier_pin`, `invoice_date`, `total_amount` | `{valid, invoice_details, qr_code, kra_invoice_number, …}` or `{valid: false, error, message}`. It rejects missing inputs and an amount of 0 or less before calling KRA. It does not update any document. |
| `kenya_etims_compliance.custom_methods.invoice_checker.bulk_verify_invoices` | `invoice_list` (list of dicts with the four keys above) | `{results: [...], summary: {total, verified, failed}}`; it calls `check_invoice_validity` once per row, so one KRA query per row |
| `kenya_etims_compliance.custom_methods.invoice_checker.get_verification_status` | `purchase_invoice` | `{verified, verification_date, qr_code, kra_invoice_number, message}` |
| `kenya_etims_compliance.custom_methods.invoice_checker.get_unverified_invoices` | `limit=100` | **Broken.** It selects `custom_supplier_pin` from Purchase Invoice, which has no such field. On this site it fails with `OperationalError (1054, "Unknown column 'custom_supplier_pin' in 'SELECT'")`. |

The `invoice_checker` methods check `frappe.has_permission("Purchase Invoice", "read")`. The form script also contains a handler for a field `custom_search_purchase_transaction` (it calls `purchase_invoice.searchPurchaseTrnsReq`). No such field exists on Purchase Invoice, so the handler never fires.

## How to verify

- **Invoice Verified** is ticked, and **Verification Date** and **KRA Invoice Number** are filled.
- On a KRA match, **KRA Invoice Number** is KRA's `invcNo`, and **Verified Supplier PIN** equals the supplier's PIN. On an override it is `MANUAL_OVERRIDE`.
- Error Log has an "Invoice Verified: …" or "Manual Verification Override: …" entry.
- A Payment Entry against the invoice can now be submitted ([Payment Validation](./payment-validation.md)).

## Common errors

| Reason shown | Cause | Fix |
|---|---|---|
| Please set the Tax PIN for this supplier in the Supplier master. | Supplier has no **Supplier Pin** | Set the PIN on the Supplier. |
| KRA returned no purchases since {yyyymmdd}. Invoice not found. | KRA's purchase list for your PIN is empty for the 90 days before the bill date | The supplier has not transmitted, or the bill date is wrong. Ask the supplier for the CU number, or use the manual override. |
| Invoice not found in KRA's records since … | KRA has purchases, but none match the trader or CU number | Check **Supplier Invoice No** against the supplier's eTIMS receipt; fill **Supplier CU Invoice No** (`KRACU…/n`). |
| KRA error text (for example an authentication or `resultCd` message) | `selectTrnsPurchaseSalesList` failed | See [Error Codes](../administration/error-codes.md) and [Troubleshooting](../administration/troubleshooting.md). |
| An error occurred during verification: … | Network or HTTP error | Retry later. |
| Not permitted | No write permission on Purchase Invoice | Ask for the Purchase Invoice write permission. |

## Related pages

- [Payment Validation](./payment-validation.md)
- [Purchase Invoice custom fields](../reference/purchase-invoice-custom-fields.md)
- [KRA Purchase Pull](./kra-purchase-pull.md)
- [Supplier PIN Verification](./supplier-pin-verification.md)
- [Error Logging](../administration/error-logging.md)
