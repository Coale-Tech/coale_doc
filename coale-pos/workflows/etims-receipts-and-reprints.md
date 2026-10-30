---
title: eTIMS Receipts and Reprints
order: 340
---

When KRA signing is enabled, each submitted Sales Invoice gets a QR code that links to the fiscal receipt verification URL. This page describes the signed receipt format, how automatic reprints work, and how to manually reprint.

## The Kenya eTIMS POS Receipt print format

When a POS Profile has `custom_enable_etims_signing = 1`, the POS uses the **Kenya eTIMS POS Receipt** print format (shipped by `kenya_etims_compliance`) instead of the standard **Coale POS Receipt**.

This is determined server-side in `api/print.py:get_pos_print_format` (line 913–916):

```python
if is_etims_integration_enabled() and frappe.db.get_value(
    "POS Profile", pos_profile, "custom_enable_etims_signing"
):
    return "Kenya eTIMS POS Receipt"
```

And client-side in `services/printService.js:getQzPrintFormat` (line 175–178):

```js
export function getQzPrintFormat(posProfile) {
  return posProfile.custom_enable_etims_signing
    ? 'Kenya eTIMS POS Receipt'
    : 'Coale POS Receipt'
}
```

### Receipt content

The Kenya eTIMS POS Receipt print format includes:

- Company name and KRA PIN
- Company address
- Receipt header (from Coale POS Settings)
- Invoice number (KRA sequence: `custom_invoice_number`)
- Date and time
- Line items with quantities and amounts
- Tax breakdown (VAT inclusive / exclusive)
- Total amounts
- Receipt type label (`custom_receipt_label`, e.g. `NS` = Normal Sale, `CS` = Copy Sale)
- SCU serial number (`custom_sales_control_unit`)
- QR code linking to KRA's receipt verification URL (`custom_receipt_qr_url`)
- Plain text fallback: "Scan to verify on KRA: [url]"

> **Screenshot note**: The signed receipt's fiscal fields (QR payload, KRA verification URL, SCU serial) were not captured because no invoice successfully completed KRA signing on this sandbox during documentation (all received KRA error 999). The QR code ESC/POS command bundle is stripped by `api/print.py:_strip_escpos` (lines 48–55) for non-ESC/POS output paths, and the URL is printed as plain text. **Mask applied**: Any screenshots referencing QR data should be cropped or blurred per `.authoring/mask.js` rules.

> **Unverified:** The exact appearance of the signed receipt on screen (receipt preview in browser print dialog) could not be captured during this documentation run due to KRA sandbox error 999 on all test invoices. The print format template is at `kenya_etims_compliance/print_format/kenya_etims_pos_receipt/kenya_etims_pos_receipt.json`.

---

## Automatic QR reprint

Because KRA signs invoices asynchronously (within seconds to a few minutes after submit), the POS may print the receipt before the QR code is available. When this happens, a second print with the QR runs automatically.

### How it works

1. **ReceiptSendDialog** (after `waitForEtimsSigned` times out): calls `registerProvisionalReprint(invoiceName)` → `addPendingReprint` → writes `{invoice, at: Date.now()}` to `localStorage["etims_pending_reprints"]`.
2. **`onEtimsSigned` listener** in Retail.vue (line 563–573): listens to the `etims_invoice_signed` realtime event for the session's lifetime. When the event arrives for a pending invoice, re-confirms via `getEtimsSigningStatus`, then calls `reprintQrCopy(inv, posProfileDetails)`.
3. **`reconcilePendingReprints`** in `services/etimsGate.js` (line 76–85): runs on POS page mount (`onMounted`, Retail.vue line 1665–1668). Checks each `localStorage` entry, prints if signed, removes on success. Entries older than 30 minutes are discarded.

The print-then-remove ordering guarantees at most one duplicate reprint on a crash between print and remove. A lost QR receipt is never the outcome.

Source: `services/etimsGate.js`, `services/etimsReprint.js`, `components/pos/ReceiptSendDialog.vue` line 217–231, `pages/pos/Retail.vue` lines 563–573, 1663–1685.

---

## Pending reprints in localStorage

| Key | Value |
|---|---|
| `etims_pending_reprints` | JSON array of `{invoice: string, at: number}` |

If a cashier refreshes or reopens the POS on the same device, `reconcilePendingReprints` will run on mount and retry all pending entries that are less than 30 minutes old.

To manually clear a stuck pending entry, a developer can run in the browser console (on the POS page):

```js
localStorage.removeItem("etims_pending_reprints")
```

---

## Manual reprint from past orders

A cashier can reprint any past receipt (including the QR-signed version) from the **Past Orders** panel:

1. In the POS, click **Past orders** in the top right.
2. Find the sale by date or customer.
3. Click **Reprint** (or the printer icon).

This triggers `printViaQzTray` or `printReceipt` with the correct format determined by whether the invoice's profile has signing enabled. If the invoice is already signed (`custom_update_sales_to_etims = 1`), the QR URL is included in the print template automatically.

---

## Signing status endpoint

`api/print.py:get_etims_signing_status` (line 924–980) is a whitelisted GET endpoint used by both the frontend and the manual reprint path:

```python
@frappe.whitelist()
def get_etims_signing_status(invoice_name: str) -> Dict[str, Any]:
```

Returns:

```json
{
  "success": true,
  "signing_enabled": true,
  "status": "Sent",
  "signed": true,
  "qr_url": "https://...",
  "invoice_number": 42
}
```

Fields read from the Sales Invoice:
- `custom_update_invoice_in_tims` → `signing_enabled`
- `custom_etims_queue_status` → `status`
- `custom_update_sales_to_etims` → `signed`
- `custom_receipt_qr_url` → `qr_url`
- `custom_invoice_number` → `invoice_number`

---

## Related pages

- [eTIMS Signing at Checkout](etims-signing-at-checkout.md)
- [eTIMS Troubleshooting](etims-troubleshooting.md)
- [Past Orders](past-orders.md)
- [eTIMS fields reference](../reference/etims-fields.md)
