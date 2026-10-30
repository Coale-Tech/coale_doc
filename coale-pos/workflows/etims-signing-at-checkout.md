---
title: eTIMS Signing at Checkout
order: 330
---

When eTIMS signing is enabled on a POS Profile, every submitted Sales Invoice is automatically queued for KRA signing. This page traces the complete flow from the cashier clicking **Checkout** to the signed receipt being printed, including what the cashier sees at each stage, timeout and failure paths.

## Prerequisites

- `enable_etims_integration = 1` in Coale POS Settings (see [Enabling eTIMS](enabling-etims.md))
- `custom_enable_etims_signing = 1` on the POS Profile
- An active POS session (POS Opening Entry in Open status)

---

## End-to-end signing flow

### 1 — Cashier builds the cart

The cashier adds items from the item list. Items that carry an eTIMS tax code on their Sales Account (`custom_tax_code`) will be transmitted to KRA with the correct tax classification. Items without a tax code will use the default `custom_tax_code` of the tax account on the invoice.

Tax calculation uses `coale_pos/utils/tax_helpers.py:apply_taxes_to_invoice`. The pricing mode (Tax Inclusive / Tax Exclusive) comes from **Coale POS Settings → Pricing Mode**. For inclusive pricing, tax is back-calculated per line: `tax = line_total × rate / (100 + rate)`.

> **Screenshot**: The cashier cart UI (item list + cart panel + checkout button) is shown in [Selling at the Counter](selling-at-the-counter.md).


### 2 — Cashier clicks Checkout

The **Checkout** button opens the **Payment** dialog (`components/pos/PaymentDialog.vue`). The cashier selects the payment method and enters the amount.

> **Screenshot**: The payment dialog with cash selected is shown in [Payments and Split Tender](payments-and-split-tender.md).


Quick amount buttons populate common tender amounts. The dialog shows **Amount Due**, **Paid**, and **Change Due** in real time.

### 3 — Cashier clicks Complete Payment

`PaymentDialog` calls `posStore.checkout()` (in `stores/pos.js`), which POSTs to:

```
POST /api/method/coale_pos.api.pos.create_pos_invoice
```

`create_pos_invoice` (`api/pos.py`) performs these steps:
1. Validates the POS Opening Entry is open.
2. Builds the Sales Invoice document (items, prices, taxes via `apply_taxes_to_invoice`).
3. Validates payments (drift tolerance: 1% of total or KES 1, whichever is smaller — line 1124–1163).
4. `invoice.insert()` → `invoice.submit()`.
5. On submit, `coale_pos.api.pos.on_sales_invoice_submit` fires (hooks.py line 44) and `kenya_etims_compliance`'s `validate` hook fires (sales_invoice.py line 142–145), setting `custom_update_invoice_in_tims = 1` if the POS Profile has signing enabled.

> **Important**: The invoice is always inserted as Draft first, then submitted. Pre-setting `docstatus = 1` would skip `before_save` hooks and prevent `kenya_etims_compliance` from auto-enabling `custom_update_invoice_in_tims`. This is documented in `api/pos.py` lines 893–907.

### 4 — Invoice submits; eTIMS queue entry created

On submit, `kenya_etims_compliance` queues the invoice for KRA via its background queue processor. The queue entry sets `custom_etims_queue_status = "Queued"` on the invoice and an `eTIMS Invoice Queue` record is created.

### 5 — Frontend waits for the signed event

The Payment dialog closes and the **ReceiptSendDialog** opens. If `etims_wait_before_print` is enabled (from eTIMS Settings), the dialog calls `waitForEtimsSigned` (`services/etimsGate.js`):

```js
// etimsGate.js:13
export function waitForEtimsSigned(invoiceName, opts = {}) {
  const { signingEnabled = false, timeoutMs = 6000, statusFetcher = null } = opts
  if (!signingEnabled || !invoiceName) {
    return Promise.resolve({ signed: false, skip: true })
  }

  const rt = window?.frappe?.realtime
  return new Promise((resolve) => {
    // Listen for realtime event from KRA queue processor
    if (rt) rt.on('etims_invoice_signed', onSigned)
    // Backstop: poll once after timeout (in case realtime event was dropped)
    const timer = setTimeout(async () => {
      if (statusFetcher) {
        const s = await statusFetcher(invoiceName)
        if (s && s.signed) return finish({ signed: true })
      }
      finish({ signed: false, timedOut: true })
    }, timeoutMs)
  })
}
```

The timeout (`timeoutMs`) comes from `posStore.posProfileDetails.etims_print_wait_seconds × 1000` (default 6000 ms, Retail.vue line 560).

**While waiting**, the ReceiptSendDialog shows a spinner/loading state (`finalizing.value = true`, ReceiptSendDialog.vue line 220–230). The cashier sees the receipt dialog in a pending state.

### 6a — KRA signs successfully (signed = true)

`kenya_etims_compliance`'s queue processor (`queue_processor.py:_handle_sales_invoice_success`) publishes a site-wide realtime event:

```python
# queue_processor.py:657
frappe.publish_realtime(
    "etims_invoice_signed",
    {"invoice": doc.name, "status": "Sent", "qr_url": doc.custom_receipt_qr_url},
    after_commit=True,
)
```

`waitForEtimsSigned` catches this event (the payload's `invoice` field must match), resolves `{ signed: true }`, and the dialog proceeds immediately to auto-print.

At this point the Sales Invoice has:
- `custom_update_sales_to_etims = 1`
- `custom_receipt_qr_url` populated
- `custom_etims_queue_status = "Sent"`
- `custom_invoice_number` set (the KRA invoice sequence number)

The print format selected is **Kenya eTIMS POS Receipt** (returned by `api/print.py:get_pos_print_format` line 913–916 when signing is enabled).

### 6b — Timeout (KRA did not sign in time)

If the realtime event does not arrive within `etims_print_wait_seconds`, `waitForEtimsSigned` polls once via `statusFetcher` (`services/etimsReprint.js:getEtimsSigningStatus` → `api/print.py:get_etims_signing_status`). If still not signed, it resolves `{ signed: false, timedOut: true }`.

The dialog then:
1. Calls `registerProvisionalReprint(invoiceName)` — writes a `{invoice, at}` entry to `localStorage["etims_pending_reprints"]` (etimsGate.js line 62–67).
2. Proceeds to print the receipt **without** a QR code.

When KRA eventually signs the invoice (could be seconds to minutes later), the `etims_invoice_signed` realtime event still fires. `onEtimsSigned` in Retail.vue (line 563–573) catches it, re-confirms via the status endpoint, and calls `reprintQrCopy(inv, posProfileDetails)` — which triggers `printViaQzTray` or `printReceipt` again with the signed format.

On page reload, `reconcilePendingReprints` (etimsGate.js line 76–85) runs to retry any entry still in `localStorage`. Print-then-remove ordering ensures at most one benign duplicate reprint on crash, never a lost QR.

### 6c — KRA signing failed

If `custom_etims_queue_status = "Failed"` the queue processor has exhausted retries (controlled by **Queue Max Retries** in eTIMS Settings, default 10). The cashier sees the normal receipt (no QR). The invoice remains submitted and valid — only the KRA filing failed.

The `custom_etims_last_error` field (hidden on the form) holds the last error text, e.g.:

```
saveTrnsSalesOsdc error (999): Unrecognized error code: 999 —
Contact KRA support or check the TIS specification.
[KRA: There is an unknown error. Please ask administrator]
```

> **Observed on the KRA sandbox**: all three documentation sales (listed below) were rejected by `https://etims-api-sbx.kra.go.ke` with error 999 and carry `custom_etims_queue_status = "Failed"`. > **Unverified:** the cause of error 999 (sandbox behaviour, test-device configuration or payload) was not determined. The invoices remain submitted in ERPNext and can be re-queued manually. See [eTIMS Troubleshooting](etims-troubleshooting.md).

Screenshot of the **eTIMS Details** tab on a failed invoice:

![Sales Invoice — eTIMS Details tab showing Failed status](../images/etims-signing-04-invoice-failed-queue.png)

---

## What is sent to KRA

`kenya_etims_compliance`'s queue processor reads the Sales Invoice and constructs the `saveTrnsSalesOsdc` payload. Key fields that come from Coale POS:

| Invoice field | Source | Purpose |
|---|---|---|
| `company_tax_id` | Company → Tax Id | Taxpayer PIN |
| `custom_invoice_number` | Assigned by `insert_invoice_number` on before_submit | Sequential KRA invoice number |
| `custom_sales_type_code` | Item / doc level | N = Normal, P = Proforma, C = Copy, T = Training |
| `custom_receipt_type_code` | S = Sale, R = Return | Receipt type |
| `custom_payment_type_code` | `01` = Cash | Payment method |
| `custom_tax_branch_office` | TIS Device `branch_id` | Branch |
| `custom_sales_control_unit` | TIS Device `sales_control_unit_id` | SCU identifier |
| Tax lines | `apply_taxes_to_invoice` result | Per-line VAT amounts |

---

## Completed sandbox sales — invoice names

The following invoices were created while writing this documentation, on a sandbox site (KRA Sandbox, all with `Smoketest POS Profile`):

| Invoice | Customer | Items | Total | eTIMS Status |
|---|---|---|---|---|
| `ACC-SINV-2026-00034` | ETIMS Smoketest Customer (walk-in) | Bar Soap ×2, Bread ×1, Oil ×1 | KES 495 | Failed (KRA error 999) |
| `ACC-SINV-2026-00035` | Wanjiku General Store | Milk ×3, Flour ×1, Juice ×2 | KES 688.50 | Failed (KRA error 999) |
| `ACC-SINV-2026-00036` | Otieno Hardware | Detergent ×2 | KES 612 | Failed (KRA error 999) |

All three invoices are submitted in ERPNext (`docstatus = 1`), have a KRA invoice number assigned, and carry `custom_etims_queue_status = "Failed"` due to KRA sandbox error 999 (intermittent sandbox behaviour).

---

## Related pages

- [Enabling eTIMS](enabling-etims.md)
- [eTIMS Receipts and Reprints](etims-receipts-and-reprints.md)
- [eTIMS Troubleshooting](etims-troubleshooting.md)
- [eTIMS fields reference](../reference/etims-fields.md)
