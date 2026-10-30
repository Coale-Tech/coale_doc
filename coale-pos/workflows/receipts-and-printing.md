---
title: Receipts and Printing
order: 60
---

After a sale is submitted, the `ReceiptSendDialog` appears. It lets the cashier print the receipt, email it, or send it as an SMS. The exact print path depends on the `custom_print_method` field on the POS Profile.

## Print methods

| Method | Where configured | How it works |
|--------|-----------------|-------------|
| **Browser** (default) | POS Profile `custom_print_method` | Opens the Frappe print view (`/printview?doctype=Sales Invoice…`) in a new tab. The user's browser print dialog appears. |
| **QZ Tray** | POS Profile `custom_print_method` | Sends ESC/POS raw bytes (or HTML) to a locally-installed QZ Tray printer socket. Requires the QZ Tray desktop agent running on the cashier's workstation. |
| **Thermal** | POS Profile `custom_print_method` | Sends the receipt via `coale_pos.api.print.get_receipt_content` to the URL configured in `thermal_printer_url` (Coale POS Settings). |

The `printService.js` service (`/src/services/printService.js`) implements the client-side dispatch:
- `printViaQzTray(invoiceName, profile)` — connects to QZ Tray via WebSocket and sends the print job.
- `printReceipt(invoiceName, profile, settings)` — falls back to Browser or Thermal depending on settings.
- `getQzPrintFormat(profile)` — resolves the print format to use with QZ Tray from the POS Profile.

---

## ReceiptSendDialog

The dialog opens automatically after payment is complete. It also opens when the cashier clicks **Print** on a row in [Past Orders](past-orders.md).

![Receipt send dialog showing print, email, SMS buttons](../images/payments-01-dialog-open.png)

### Change banner

If the customer received change, an amber banner appears:

```
💰  Give customer change: KES 50.00
```

This is display-only; no cash drawer command is sent by default (cash drawer integration is via the IoT device, see [Hardware and IoT Devices](hardware-and-iot-devices.md)).

### Action buttons

| Button | Action |
|--------|--------|
| **Print** | Executes the print method configured on the POS Profile |
| **Email** toggle | Reveals an email address input (pre-filled from the customer record) |
| **SMS** toggle | Reveals a phone number input (pre-filled from the customer record) |
| **Done** | Closes the dialog |

### Auto-print

When `auto_print_receipt_on_submit` is enabled in [Coale POS Settings](../reference/coale-pos-settings.md), the dialog auto-triggers printing as soon as it opens (after the optional eTIMS wait; see below). If auto-print is disabled the cashier must click **Print** manually.

### eTIMS wait gate

When the POS Profile has `custom_enable_etims_signing = 1` and `etims_wait_before_print = 1`, the Print button shows `eTIMS…` and is temporarily disabled. The dialog waits up to `etims_print_wait_seconds` (default 6 s) for KRA signing via `waitForEtimsSigned`. If signing times out, the invoice is added to the provisional reprint queue and the cashier can print immediately (without the QR code); the QR copy is printed later when signing completes. See [eTIMS Receipts and Reprints](etims-receipts-and-reprints.md).

---

## Email receipts

1. Click **Email** in the dialog. An email input appears pre-filled with the customer's `email_id`.
2. Edit the address if needed.
3. Click **Send Receipt**.

Backend: `coale_pos.api.print.email_receipt(invoice_name, recipient_email, print_format, subject, message)`.

- Requires `Sales Invoice` read + write permission.
- Generates a PDF of the invoice using `frappe.get_print(..., as_pdf=True)`.
- Calls `frappe.sendmail` with the PDF attached as `receipt_<invoice>.pdf`.
- Subject defaults to `Your Receipt from <Company> - <invoice>`.

Returns `{ success: true, message: "Receipt sent to <email>" }` on success.

---

## SMS receipts

1. Click **SMS** in the dialog. A phone number input appears pre-filled from the customer's `mobile_no`.
2. Edit the number (international format, e.g. `+254700000000`).
3. Click **Send Receipt**.

Backend: `coale_pos.api.print.send_receipt_sms(invoice_name, recipient_phone, message)`.

- Requires `Sales Invoice` read + write permission.
- Calls `frappe.core.doctype.sms_settings.sms_settings.send_sms`.
- The default message body includes: company, invoice, date, total, paid amount.
- SMS delivery requires the Frappe SMS Settings (`SMS Settings` DocType) to be configured with a provider.

---

## WhatsApp receipts

1. Click **WA** in the dialog. A phone number input appears pre-filled from the customer's `mobile_no`.
2. Edit the number if needed (supported formats: `07xx…`, `+254…`, `254…`).
3. Click **Open WhatsApp**. A new browser tab opens to `https://wa.me/<number>?text=<receipt summary>` with the message pre-filled (company name and invoice number). The cashier presses **Send** inside WhatsApp.

WhatsApp receipts open in a new tab using the WhatsApp click-to-chat protocol. No backend credentials are required. The message is pre-filled but the cashier sends it manually. Auto-send without user interaction is not supported by this channel.

Kenyan numbers are normalised automatically: `07xx` → `2547xx`, `+254` → `254`, `254xxx` is kept as-is.

---

## Printer Settings Dialog

`PrinterSettingsDialog.vue` opens automatically when QZ Tray is the print method and no printer mapping exists for the current print format (or when the existing mapping does not match an available printer).

1. The dialog fetches the printer list from QZ Tray (`getQzPrinterList`).
2. It fetches available print formats from Frappe (`getAvailablePrintFormats`).
3. The cashier maps each print format to a printer.
4. Mappings are validated: no duplicate print format is allowed.
5. Click **Save**. Mappings are stored in `localStorage` (key `pos-printer-map-Sales Invoice`).

After saving, the dialog closes and the pending print job retries automatically.

---

## Print formats

The POS resolves the print format in this order (implemented in `coale_pos.api.print._resolve_print_format`):

1. Explicit `print_format` parameter (if passed by the caller).
2. The POS Profile's own print format (via `get_pos_print_format(pos_profile)`).
3. The system-wide default POS print format (`get_default_pos_print_format()`).

For eTIMS-signed invoices, `get_pos_print_format` returns the eTIMS-aware receipt that carries the KRA invoice number, signature, and QR code.

### Output types (API)

`get_receipt_content(invoice_name, output_type)` can return:

| `output_type` | Content | Use case |
|---------------|---------|----------|
| `html` | 58mm-styled HTML page | Android PrintService / WebView printing |
| `text` | Raw ESC/POS bytes (unchanged) | Sunmi AIDL `printText`, raw network socket |
| `raw` | ESC/POS bytes reflowed to 32 cols | 58mm printers via `IPrinterService.printRaw` |
| `plain` | Plain text, no control bytes | NB55 AIDL `printText` that rejects ESC/POS |

---

## Verifying the print

After the print job is dispatched:
- Browser method: the print dialog appears in a new tab.
- QZ Tray: check the QZ Tray status indicator in the system tray.
- Thermal: check the printer queue on the Android device.

If the receipt does not print, open the browser console. `ReceiptSendDialog` logs verbose print status:

```
ReceiptSendDialog: print method = QZ Tray, invoice = ACC-SINV-2026-00031
ReceiptSendDialog: calling printViaQzTray...
ReceiptSendDialog: printViaQzTray result = { needs_mapping: false }
```

---

## Common errors

| Error | Cause | Fix |
|-------|-------|-----|
| "No printers found" in Printer Settings | QZ Tray is not running | Start the QZ Tray application |
| Email failed: `SMTPAuthenticationError` | Frappe outgoing email not configured | Configure **Email Account** in Desk → Email Account |
| SMS failed: `SMSError` | Frappe SMS Settings not configured | Configure Desk → SMS Settings |
| Browser print opens a blank page | Invoice not yet saved / CSRF error | Refresh and reopen the receipt dialog |
| "eTIMS…" button stays disabled for long | KRA sandbox slow / offline | Wait; the provisional reprint path will trigger automatically |

---

## Related pages

- [Payments and Split Tender](payments-and-split-tender.md)
- [eTIMS Receipts and Reprints](etims-receipts-and-reprints.md)
- [Hardware and IoT Devices](hardware-and-iot-devices.md)
- [Coale POS Settings](../reference/coale-pos-settings.md)
