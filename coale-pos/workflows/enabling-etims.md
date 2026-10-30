---
title: Enabling Kenya eTIMS
order: 320
---

Coale POS integrates with Kenya eTIMS through the `kenya_etims_compliance` app. The integration is disabled by default and must be turned on at the app level, then on each POS Profile that should submit fiscal receipts to KRA.

## Prerequisites

Complete the following before enabling eTIMS in Coale POS.

### 1 — Install `kenya_etims_compliance`

The `kenya_etims_compliance` app must be installed and fully migrated on the same bench:

```bash
cd ~/frappe-bench
bench get-app kenya_etims_compliance
bench --site <site> install-app kenya_etims_compliance
bench --site <site> migrate
```

See [eTIMS compliance — getting started](../../kenya-etims-compliance/getting-started/README.md) for the complete setup, including device registration and TIS Device Initialization.

### 2 — TIS Device Initialization

At least one **TIS Device Initialization** record must exist with its **API Mode** set to `Sandbox` (for testing) or `Production`. Coale POS reads the device mode at signing time; if no initialized device exists the queue will fail immediately.

Verify in Frappe Desk:
1. Go to **eTIMS → Getting Started → Setup Wizard → TIS Device Initialization**.
2. Confirm **API Mode** is correct. Every device on the site must be Sandbox or Production — a mix is not supported.

### 3 — eTIMS Settings

Open **eTIMS Settings** in Frappe Desk and confirm:
- **Sandbox API URL** / **Production API URL** are correct.
- **Wait for eTIMS before printing receipt** is ticked (default: on) — this makes the POS hold the print dialog briefly so the QR code from KRA is included on the first receipt.
- **eTIMS print wait (seconds)** — default `6`. The POS waits up to this many seconds for the `etims_invoice_signed` realtime event before printing.

![eTIMS Settings — print wait fields](../images/enabling-etims-03-etims-settings-wait-fields.png)

| Field | Fieldname | Default | Effect |
|---|---|---|---|
| Wait for eTIMS before printing receipt | `wait_for_etims_before_print` | 1 (on) | If on, the print dialog waits up to the timeout for the QR code to arrive. Turn off to print immediately (QR reprint will happen automatically when signing completes). |
| eTIMS print wait (seconds) | `etims_print_wait_seconds` | 6 | Maximum wait time in seconds. `etimsGate.js:waitForEtimsSigned` uses this value as `timeoutMs`. |

Source: `kenya_etims_compliance/doctype/etims_settings/etims_settings.json` lines 307–319. Read by `coale_pos/api/pos.py:get_pos_profile_details` (~line 1636–1643) and returned to the frontend as `etims_wait_before_print` and `etims_print_wait_seconds`.

### 4 — Print Format: Kenya eTIMS POS Receipt

The `kenya_etims_compliance` app ships the **Kenya eTIMS POS Receipt** print format. Confirm it exists in **Frappe Desk → Settings → Print Format**. If it is missing, re-run `bench --site <site> migrate` for `kenya_etims_compliance`.

The `is_etims_integration_available()` function in `coale_pos_settings.py` checks for this print format at save time (line 34):

```python
frappe.db.exists("Print Format", "Kenya eTIMS POS Receipt")
```

### 5 — Required custom fields

`kenya_etims_compliance` installs custom fields on several DocTypes via `custom_methods/install_queue_fields.py`. These fields must be present:

| DocType | Fields required |
|---|---|
| `Sales Invoice` | `custom_update_invoice_in_tims`, `custom_etims_queue_status`, `custom_update_sales_to_etims`, `custom_receipt_qr_url`, `custom_invoice_number` |
| `eTIMS Settings` | `wait_for_etims_before_print`, `etims_print_wait_seconds` |
| `POS Profile` | `custom_enable_etims_signing` |
| `Account` | `custom_tax_code` |

These are checked in `coale_pos_settings.py:is_etims_integration_available()`:

```python
all(
    frappe.get_meta(doctype).has_field(field)
    for doctype, fields in _ETIMS_REQUIRED_FIELDS.items()
    for field in fields
)
```

If any field is missing, saving **Coale POS Settings** with **Enable Kenya eTIMS Integration** ticked will throw:

> Kenya eTIMS is not fully installed and migrated on this site

Run `bench --site <site> migrate` to install the missing fields.

---

## Step 1 — Enable eTIMS in Coale POS Settings

1. Open **Frappe Desk → Coale POS → Coale POS Settings**.
2. Under **General Settings**, tick **Enable Kenya eTIMS Integration**.
3. Click **Save**.

![Coale POS Settings — eTIMS integration enabled](../images/enabling-etims-01-coale-pos-settings-etims-enabled.png)

The field description reads: *Allow Coale POS to use Kenya eTIMS when the app and required schema are available. Disabled by default.* (`coale_pos_settings.json` line 120–123.)

**What happens on save**: `CoalePOSSettings.validate()` calls `is_etims_integration_available()`. If the prerequisites above are not met it throws the error quoted above and the save is blocked.


> **Before state**: Coale POS Settings with the Enable Kenya eTIMS Integration checkbox **unticked** is the default install state. The save is accepted even when unticked — validation only runs when you attempt to save with the field ticked and prerequisites are missing.


---

## Step 2 — Enable signing on each POS Profile

The Coale POS Settings toggle enables the integration globally but does **not** automatically sign invoices. You must also turn on signing per POS Profile.

1. Open **Frappe Desk → POS → POS Profile → [your profile]** (e.g. **Smoketest POS Profile**).
2. Tick **Enable eTIMS Signing** (fieldname `custom_enable_etims_signing`).
3. Click **Save / Enable** (the profile status button at the top).

![POS Profile — Enable eTIMS Signing ticked](../images/enabling-etims-04-pos-profile-etims-signing.png)

The description on the field: *Automatically enable eTIMS signing on Sales Invoices created from this POS Profile.* This field is added by `kenya_etims_compliance` (fixtures/custom_field.json).

**How it works at checkout**: `coale_pos/api/pos.py:get_pos_profile_details` reads `custom_enable_etims_signing` and returns it to the frontend as `custom_enable_etims_signing` (line 1662–1664). The frontend then gates the `etimsGate.js:waitForEtimsSigned` call on this flag (Retail.vue line 557–558).

On the server side, `kenya_etims_compliance/custom_methods/sales_invoice.py:validate` reads the same field and sets `custom_update_invoice_in_tims = 1` on the invoice (line 142–145), which queues the invoice for KRA submission on submit.

---

## Step 3 — Configure eTIMS Settings for the wait

If the `Wait for eTIMS before printing receipt` toggle in eTIMS Settings is **off**, the POS will print immediately after submit (without the QR code) and reprint automatically once KRA signs the invoice. If it is **on** (default), the receipt dialog waits up to `etims_print_wait_seconds` (default 6) before showing the print button.

To change the wait time:
1. **Frappe Desk → eTIMS → eTIMS Settings**.
2. Adjust **eTIMS print wait (seconds)**.
3. Save.

---

## Verification

After enabling:

1. Open the POS cashier UI at `/coale-pos/pos`.
2. Select **Smoketest POS Profile** (or the profile with signing enabled) and open a session.
3. Add any item with an eTIMS tax code set on its Sales Account, then proceed to **Checkout**.
4. Complete a cash payment.
5. In **Frappe Desk → Accounting → Sales Invoice**, open the new invoice and click the **eTIMS Details** tab. Confirm:
   - **eTIMS Queue Status** = `Sent` (success) or `Failed` (KRA returned an error — see [eTIMS Troubleshooting](etims-troubleshooting.md))
   - **Update Invoice in eTIMS** = checked
   - **Invoice Number** is populated

---

## Role requirements

No extra roles are required to enable the integration — it is configured by a System Manager in Frappe Desk. Cashiers using the POS need the standard `POS Cashier` role. The `require_etims` validation runs server-side on submit; the cashier sees no extra UI controls.

---

## Related pages

- [eTIMS Signing at Checkout](etims-signing-at-checkout.md)
- [eTIMS Receipts and Reprints](etims-receipts-and-reprints.md)
- [eTIMS Troubleshooting](etims-troubleshooting.md)
- [Coale POS Settings reference](../reference/coale-pos-settings.md)
- [eTIMS fields reference](../reference/etims-fields.md)
- [kenya_etims_compliance — Device Setup](../../kenya-etims-compliance/getting-started/README.md)
