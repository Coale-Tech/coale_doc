---
title: Supplier PIN Verification
order: 30
---

# Supplier PIN Verification

This page covers how the app checks a supplier's KRA PIN. There are three mechanisms: a format check every time you save a Supplier, an on-demand lookup against the KRA **PIN Checker by PIN** API, and a weekly batch job. The result is stored in **KRA PIN Verified** and **PIN Verified Date** on the Supplier ([Supplier custom fields](../reference/supplier-custom-fields.md)). A Purchase Invoice shows a warning headline while the supplier is not verified.

## Goal

Make sure input VAT is claimed only on purchases from suppliers whose PIN exists and is `Active` at KRA, and stop malformed PINs from reaching the purchase payload, where the PIN is sent as `spplrTin`.

## Prerequisites

- A Supplier with **Supplier Pin** (`custom_supplier_pin`) or **Tax ID** (`tax_id`) filled in.
- For the KRA lookup only: PIN Checker credentials. The code reads them from three eTIMS Settings fields, `pin_checker_consumer_key`, `pin_checker_consumer_secret` and `pin_checker_mode`. **None of these fields exist in the eTIMS Settings DocType on this site**, so the lookup cannot authenticate (see step 3).

## Steps

### 1. Enter the PIN on the Supplier

Open `/desk/supplier/<name>` (or `/desk/supplier/new`). Type the PIN in **Supplier Pin** on the **Details** tab.

The form script reacts as you type:

- Lowercase letters are converted to uppercase at once.
- If the value does not match `^[AP]\d{9}[A-Z]$`, an orange dialog appears. It is a warning only; you can keep typing.

![Client-side warning "Invalid Tax PIN Format" shown while typing a malformed PIN](../images/supplier-pin-verification-04-client-format-warning.png)

### 2. Save

On save, the server hook `supplier.validate` checks both **Tax ID** and **Supplier Pin**. It strips and uppercases each value. If either one fails the same pattern, the save is blocked:

![Server validation "Invalid KRA PIN" blocking the save of PIN P12345](../images/supplier-pin-verification-05-server-validation.png)

The rule is: the letter `A` (individual) or `P` (non-individual), then 9 digits, then one uppercase letter, for 11 characters in total. A Tax ID in another format, for example a foreign VAT number, also blocks the save.

### 3. Verify the PIN with KRA

On a saved Supplier that has a **Supplier Pin**, open the **eTIMS** button group and click **Verify KRA PIN**.

![The separate eTIMS button group with Verify KRA PIN](../images/supplier-pin-verification-02-etims-menu.png)

The button calls `kenya_etims_compliance.custom_methods.supplier.verify_supplier(supplier_name)` with the freeze message "Verifying with KRA...". The function does the following:

1. Takes `custom_supplier_pin`, or else `tax_id`, uppercased. If both are empty, it returns "No PIN on this supplier. Set Tax ID or Supplier PIN first."
2. Calls `utils/pin_checker.check_pin`, which:
   1. checks the format again;
   2. gets an OAuth token from `{base}/v1/token/generate`, using `client_credentials` with the consumer key and secret, and caches the token for 55 minutes;
   3. posts `{"KRAPIN": pin}` to `{base}/checker/v1/pinbypin`.

   `{base}` is `https://sbx.kra.go.ke` unless `pin_checker_mode` is `Production`, in which case it is `https://api.kra.go.ke`. On a 401 it refreshes the token once.
3. If KRA answers `Status: OK` with `PINDATA`, it sets **KRA PIN Verified** to 1 when `StatusOfPIN` is `Active` (0 otherwise) and **PIN Verified Date** to now.

The result appears as a toast, and then the form reloads:

| Result | Toast |
|---|---|
| Active | green: "PIN verified — Active. Taxpayer: {Name} ({TypeOfTaxpayer})" |
| Valid but not active | red: "PIN is {StatusOfPIN}. Taxpayer: {Name}" |
| Any failure | red: the failure message |

The failure messages include:

- "Could not authenticate with KRA: …"
- "Could not reach KRA: …"
- "Auth retry failed: …"
- "KRA returned non-JSON (HTTP …)"
- "KRA Sandbox backend is unreachable (HTTP …). This is a KRA-side outage …"
- KRA's own `Message`

On a failure, the Supplier is not changed.

On this site the call stops before any network request, because the credential fields do not exist:

![Red toast "Could not authenticate with KRA: PIN Checker credentials not configured in eTIMS Settings"](../images/supplier-pin-verification-03-verify-result.png)

When **KRA PIN Verified** is ticked, the form headline reads **KRA PIN Verified**.

### 4. Other buttons in eTIMS Actions

![eTIMS Actions group on the Supplier: Test eTIMS Connection, Verify Supplier Registration, View Invoice Statistics](../images/supplier-pin-verification-01-etims-actions.png)

| Button | Shown when | What it does |
|---|---|---|
| **Test eTIMS Connection** | Supplier Pin matches the PIN pattern | Calls `invoice_checker.check_invoice_validity` with invoice `TEST` and amount `0`. That function returns "Invoice amount must be greater than zero" **before** calling KRA. The form ignores the result and always shows **Connection Test** (green): "eTIMS API connection test completed. Check results for details." So it tests nothing. |
| **Verify Supplier Registration** | Supplier Pin set and **Registered in eTIMS** unticked | Shows a message only: "Please verify with the supplier that they are registered in KRA eTIMS system. Once confirmed, check the "Registered in eTIMS" checkbox." Nothing is checked at KRA. |
| **View Invoice Statistics** | Always | Calls `purchase_invoice.get_supplier_invoice_status`, which counts this supplier's submitted Purchase Invoices and how many have **Invoice Verified**. It shows them in a **Supplier Invoice Statistics** dialog (Total, Verified, Unverified, Verification Rate). |

The form also adds dashboard indicators: **Registered in eTIMS** (green) when that box is ticked, and **Auto-Verify Enabled** (blue) when both boxes are ticked. Ticking **Auto-Verify Invoices** on a supplier that is not registered shows a yellow **Warning**: "Auto-verify should only be enabled for suppliers who are registered in KRA eTIMS. …". Unticking **Registered in eTIMS** while auto-verify is on shows "Auto-verify is enabled but the supplier is not marked as registered in eTIMS. …".

## Background job: weekly PIN re-verification

`tasks.verify_supplier_pins` is scheduled **weekly** in `hooks.py`. It processes up to 100 enabled suppliers that have a Supplier Pin, starting with the oldest **PIN Verified Date**. For each one it calls `eTIMS.verify_supplier_pin(pin)` and then sets:

- **KRA PIN Verified** = 1 if the result contains `Success`, else 0
- **PIN Verified Date** = now

`eTIMS.verify_supplier_pin` is a different check from the button. It rejects every PIN whose length is not **10** with `{"Error": "Invalid PIN format"}`. Only a 10-character PIN goes on to the eTIMS `selectCustomer` endpoint. Valid KRA PINs have 11 characters, and Supplier validation enforces 11. The job therefore never calls KRA for a valid supplier, and it **resets KRA PIN Verified to 0** for every supplier it processes. This includes suppliers that the **Verify KRA PIN** button marked Active.

On the documentation site the job last ran on 2026-09-27 (Scheduled Job Type `last_execution`).

> **Unverified:** not exercised (production device). The PIN Checker never authenticated on this site, and the weekly job was not run manually. Its effect is derived from code.

## How to verify

- The Supplier form shows the **KRA PIN Verified** headline, **KRA PIN Verified** is ticked and **PIN Verified Date** is recent.
- Purchase Invoices for this supplier no longer show the orange "Supplier KRA PIN not verified — input VAT may be rejected" headline.
- The [eTIMS Supplier Compliance](../reports/etims-supplier-compliance.md) report reflects the flag after the next scoring run.

## Common errors

| Message | Cause | Fix |
|---|---|---|
| Invalid KRA PIN: "Supplier PIN **…** is not a valid KRA PIN …" or "Tax ID **…** is not a valid KRA PIN …" | The PIN or Tax ID is not `A`/`P` + 9 digits + letter | Correct the value. Clear **Tax ID** if it holds a non-KRA number. |
| Could not authenticate with KRA: PIN Checker credentials not configured in eTIMS Settings | `pin_checker_consumer_key`/`pin_checker_consumer_secret` are missing. On this app version the fields do not exist at all. | Not fixable through configuration. The settings fields must be added to the app. |
| PIN format invalid. Expected: 'A' or 'P' + 9 digits + letter (e.g. P051234567T) | A PIN taken from `tax_id` fails the format check | Fix the PIN. |
| PIN is Inactive/Suspended/… | KRA reports a non-active status | Raise it with the supplier. **KRA PIN Verified** stays 0. |
| KRA PIN Verified keeps returning to 0 | The weekly job's 10-character check (see above) | Known defect; re-run **Verify KRA PIN** after the job, or disable the job. |

## Related pages

- [Supplier custom fields](../reference/supplier-custom-fields.md)
- [Supplier Scoring](./supplier-scoring.md)
- [Invoice Checker](./invoice-checker.md)
- [Scheduled Jobs](../administration/scheduled-jobs.md)
- [eTIMS Settings](../getting-started/etims-settings.md)
