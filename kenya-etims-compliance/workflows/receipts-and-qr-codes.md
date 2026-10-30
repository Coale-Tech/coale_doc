---
title: Receipts and QR Codes
order: 40
---

# Receipts and QR Codes

After KRA accepts a Sales Invoice submission, the app generates two outputs: a **receipt signature** (and associated control-unit data) stored on the Sales Invoice, and a **QR code PNG** attached to the invoice and encoded into all printed formats. This page covers both the A4 tax invoice format and the ESC/POS thermal receipt format, and explains how to print copies and verify receipts.

## Receipt labels

Every eTIMS receipt is stamped with a two-character label defined in `receipt_labels.py`:

| Label | Meaning | When assigned |
|---|---|---|
| `NS` | Normal Sale | Default for a submitted, signed Sales Invoice |
| `NC` | Normal Credit | Default for a submitted, signed credit-note Sales Invoice |
| `CS` | Copy Sale | When `custom_receipt_copy_count > 0` on a non-credit invoice |
| `CC` | Copy Credit | When `custom_receipt_copy_count > 0` on a credit-note invoice |
| `TS` | Training Sale | When eTIMS Settings → Training Mode is enabled |
| `TC` | Training Credit | Training mode + credit note |
| `PS` | Proforma Sale | When `docstatus = 0` (draft/unsaved) |

The label is stored in `custom_receipt_label` on the Sales Invoice and appears in the KRA Control Unit Invoice No line as `NS-CU001/42` (label-SCU ID/invoice number).

## QR code generation

After KRA returns a success response, `create_qr_code(pin, branch_id, rcpt_signature)` runs:

1. Determines the host URL from the active **TIS Device Initialization** record (`api_mode`):
   - **Production**: `https://etims.kra.go.ke`
   - **Sandbox**: `https://etims-sbx.kra.go.ke`
2. Builds the KRA receipt-verification URL:
   ```
   {host}/common/link/etims/receipt/indexEtimsReceiptData?Data={pin}{branch_id}{rcptSign}
   ```
3. Generates a PNG from the URL using the `segno` library (scale 5, saved to `private/files/{rcptSign}.png`).
4. Creates a private **File** attachment linked to the Sales Invoice.
5. Stores the file URL in `custom_receipt_qr_code` and the full URL string in `custom_receipt_qr_url`.

> **Design note:** `create_qr_code` never raises an exception. If the PNG cannot be saved (disk full, library error), it returns `(None, url)` — the verification URL is still stored, the thermal receipt can print the QR via ESC/POS, and only the PDF attachment is missing. This ensures a missing QR never prevents the fiscal data from being recorded.

To view the QR code, click **eTIMS Actions > Show QR Code** on any signed Sales Invoice. A dialog opens with the QR image and the scannable verification link.

## Print formats

The app ships two print formats for Sales Invoice, both under **Kenya Etims Compliance** module:

### Kenya Detailed Tax Invoice (A4 PDF)

Format name: `Kenya Detailed Tax Invoice`  
Type: Jinja HTML  
Raw printing: No  
Paper size: A4 with 10 mm margins

Designed for formal printed invoices and email attachments. Layout:

- **Header**: company letterhead, company PIN, address.
- **Invoice metadata**: TRADER INVOICE NUMBER, invoice date, customer PIN, customer name.
- **Items table**: No, Description, Qty, Rate, Disc., Amount, VAT Rate (shows KRA tax band e.g. `B-16.00%`).
- **Totals**: Net Amount (excluding VAT), VAT, Gross Amount (including VAT).
- **Tax summary table**: one row per active KRA band (A–E) showing Taxable Amount and VAT Amount.
- **Control Unit Information section**: Control Unit Date, Time, Control Unit ID, Control Unit Invoice No (`{label}-{SCU}/{invcNo}`), Internal Data (hyphen-grouped 4-char blocks), Receipt Signature (hyphen-grouped).
- **QR code image**: the private-file attachment (`custom_receipt_qr_code`).

![Kenya Detailed Tax Invoice print preview](../images/receipts-qr-codes-01-tax-invoice-print.png)

*Print preview of a Sales Invoice using the **Kenya Detailed Tax Invoice** format, showing the invoice header, item lines, and VAT totals. The Control Unit Information section (containing fiscal identifiers) is cropped from this image to redact production data; see the field descriptions above for its layout.*

To print: click **Print** on a submitted Sales Invoice and select **Kenya Detailed Tax Invoice** from the format dropdown.

### Kenya eTIMS POS Receipt (ESC/POS thermal)

Format name: `Kenya eTIMS POS Receipt`  
Type: Jinja — `raw_commands` field (not `html`)  
Raw printing: **Yes** (requires QZ Tray or compatible raw-print integration)  
Page margins: 0 mm (all sides)

This format emits ESC/POS byte commands for 80 mm thermal printers. Key sections:

**Header block**
- Company name (bold, centred)
- Company KRA PIN
- Company address, phone, email

**Status banners** (appear when applicable):
- `*** COPY (Copy #{n}) ***` + `THIS IS NOT AN OFFICIAL RECEIPT` — when `custom_receipt_copy_count > 0`
- `*** TRAINING MODE ***` + `THIS IS NOT AN OFFICIAL RECEIPT` — when eTIMS Settings Training Mode is on
- `PROFORMA` — when the invoice is still a draft

**Document type header**: `TAX INVOICE`, `CREDIT NOTE` (shows original invoice reference), or `PROFORMA`

**Invoice header**: Invoice No, Date, Time, Cashier (owner), Customer PIN, Customer Name

**Items block** (per line item):
- Item name (first 32 chars), then: KRA tax code, Qty, Rate, Amount
- Discount line if `discount_percentage > 0`

**Totals block**:
- Items Count
- Total Before Discount / Total Discount (when applicable)
- Net Amount (Excl VAT)
- Taxable Amount, Non-Taxable Amount (when applicable)
- Total VAT (for VAT-registered companies)
- Grand Total (bold)

**Payment block**: each payment mode and amount, Paid, Change

**VAT tax summary** (VAT-registered only): Tax Summary table per band A–E

**Control Unit Fiscal Details block** (when receipt signature present):
```
CU Date    : 2026-03-10
CU Time    : 16:59:58
CU No      : CU001
CU Inv No  : NS-CU001/42
Receipt No : 001/1234
Internal Data: CEPK-RIBH-OKLS-LHTC-3UEO-HNS3-D4
Receipt Signature: XXXX-XXXX-XXXX-XXXX
```
Followed by the QR code (ESC/POS `GS ( k` command) and the verification URL as plain text.

When the receipt signature is not yet available (still queued or failed), the thermal receipt shows:
- `eTIMS verification pending` — when queue status is anything but Failed
- `eTIMS Status: Failed` + the last error — when `custom_etims_queue_status = Failed`

This means the thermal receipt can be printed immediately after submission, before KRA responds. The fiscal block is populated when the receipt is reprinted after the queue entry reaches `Sent`.

**Footer**: "Prices Inclusive of VAT / Where Applicable" (VAT-registered), "Thank You For Your Business!", paper cut command (`GS V B 1`).

### ESC/POS QR code helper

The Jinja helper function `escpos_qr(data, module_size=6, ec_level='M')` is exposed via `hooks.py → jinja.methods`. It emits the full ESC/POS `GS ( k` QR command sequence for the verification URL. The function returns `""` (falling back to the plain-text URL) when:
- `data` is empty or `None`
- The `storeLen` byte (`len(data) + 3`) would exceed 127 — avoiding multi-byte encoding issues under QZ Tray's default JVM charset.

## Printing copy receipts (Spec 4.1.2)

To print an additional copy of a signed receipt:

1. On the submitted, signed Sales Invoice, click **eTIMS Actions > Print Copy**.
2. The app calls `increment_copy_count(invoice_name)` which increments `custom_receipt_copy_count` and saves.
3. The receipt label updates to `CS` (or `CC` for a credit note).
4. The ERPNext print dialog opens automatically.

Every copy printed is stamped `*** COPY (Copy #{n}) ***` and `THIS IS NOT AN OFFICIAL RECEIPT` — both on the A4 format (via a Jinja condition) and the thermal format.

## Training mode receipts

When **eTIMS Settings → Training Mode** is enabled:
- `build_sales_payload` overrides `rcptTyCd` to `T` in the KRA payload.
- The receipt label is set to `TS` or `TC`.
- The thermal format prints `*** TRAINING MODE ***` and `THIS IS NOT AN OFFICIAL RECEIPT`.

Training-mode receipts are sent to the KRA sandbox and do not count toward official fiscal records.

## Verification

To verify a receipt at KRA:
1. Open the signed Sales Invoice.
2. Click **eTIMS Actions > Show QR Code**.
3. Scan the QR code with any QR reader. The link opens the KRA eTIMS receipt verification portal showing the fiscal data KRA holds for that receipt signature.
4. Alternatively, navigate directly to `custom_receipt_qr_url` in a browser.

## Related pages

- [Sales Invoice Sync](sales-invoice-sync.md)
- [Invoice Queue and Retry](invoice-queue-and-retry.md)
- [eTIMS Sales Receipt](../reference/etims-sales-receipt.md)
- [Sales Invoice Custom Fields](../reference/sales-invoice-custom-fields.md)
