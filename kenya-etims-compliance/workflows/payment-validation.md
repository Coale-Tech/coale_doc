---
title: Payment Validation
order: 60
---

# Payment Validation

Payment Validation stops a **Payment Entry** from being submitted while it pays a Purchase Invoice that has not been verified through the [Invoice Checker](./invoice-checker.md). The check runs on the Payment Entry `before_submit` event (`custom_methods.payment_entry.validate_payment_for_etims_invoice`). Three switches in [eTIMS Settings](../getting-started/etims-settings.md) control it.

## Goal

Make sure money only goes out against supplier invoices that KRA has on record, or that someone has knowingly overridden. KRA may refuse the expense deduction for an invoice that is not in eTIMS.

## Prerequisites

The switches are in the **Purchase Compliance Settings (2026)** section of eTIMS Settings (`/desk/etims-settings`):

| Label | Fieldname | DocType default | Value on the documentation site | Effect |
|---|---|---|---|---|
| **Enforce Invoice Verification** | `enforce_invoice_verification` | 1 | 1 | When 0, the check returns immediately and nothing is shown. The code also treats a missing value as 1. |
| **Allow Payment Without Verification** | `allow_payment_unverified` | 0 | 0 | When 1, unverified invoices give a warning instead of an error. |
| **Auto-Verify Invoices** | `auto_verify_invoices` | 0 | 0 | No effect on payments; see [automatic verification](./invoice-checker.md#automatic-verification-not-active). |

The check only looks at Payment Entry reference rows whose **Type** is `Purchase Invoice`. Payments against Journal Entries, Purchase Orders or customer invoices pass through untouched.

## Steps

### 1. Create the Payment Entry

From a submitted Purchase Invoice choose **Create > Payment**, or open `/desk/payment-entry/new` with **Party Type** `Supplier`. Then allocate the invoice in **Payment References**. Saving a draft runs no eTIMS check.

### 2. Submit: unverified invoice is blocked

On **Submit**, every referenced Purchase Invoice is classified:

| Invoice state | Classification |
|---|---|
| **Invoice Verified** unticked | unverified; the listed amount is the row's `allocated_amount` |
| **Invoice Verified** ticked and **KRA Invoice Number** = `MANUAL_OVERRIDE` | manual override; the listed amount is the invoice `grand_total` |
| **Invoice Verified** ticked with a real KRA number | verified |

If any invoice is unverified and **Allow Payment Without Verification** is 0, the submit fails with:

![Message "Cannot make payment for unverified invoices." listing ACC-PINV-2026-00001 (DOCS-Purchases-Supplier): 1000.0](../images/payment-validation-01-blocked-dialog.png)

The full text is: "**Cannot make payment for unverified invoices.** The following Purchase Invoices have not been verified with KRA eTIMS: - {invoice} ({supplier}): {amount} Please verify each invoice before making payment. Go to Purchase Invoice > Click 'Verify Invoice with KRA' button. If you need to make an exception, please enable 'Allow Payment Without Verification' in eTIMS Settings or mark the invoice as manually verified."

The Payment Entry stays in draft.

### 3. Verify or override the invoice

Open the Purchase Invoice and use **eTIMS Actions > Verify Invoice with KRA**, or **Mark as Manually Verified** with a reason. See [Invoice Checker](./invoice-checker.md).

### 4. Submit again

Submit the Payment Entry again.

- If every invoice is verified against KRA, the submit completes with no message.
- If any invoice was manually overridden, the submit completes and a yellow alert lists them. On the documentation site, the sandbox Payment Entry `ACC-PAY-2026-00004` showed:

  > **Notice:** The following invoices were manually verified (override): - ACC-PINV-2026-00001 (DOCS-Purchases-Supplier): 1000.0 - Reason: DOCS-Purchases sandbox: supplier invoice not yet in KRA These may not be accepted by KRA for tax deduction.

  The Payment Entry was then **Submitted**.

### Warning mode

With **Allow Payment Without Verification** = 1, unverified invoices do not block the submit. An orange alert reads "**Warning:** The following invoices have not been verified with KRA eTIMS: … Payment is allowed because manual override is enabled. Please verify these invoices when possible.". In addition, an Error Log entry titled "Payment allowed for unverified invoices: {payment entry}" records the invoice names and the user.

> **Unverified:** warning mode was not exercised. The Foundation writer owns eTIMS Settings, and the switch stayed at 0. The behaviour is described from code.

## What the system does in the background

- Only the Payment Entry `before_submit` hook is involved. Nothing runs on save, on cancel, or on Journal Entry payments.
- Payment Validation makes no KRA call. It reads only fields already stored on the Purchase Invoice.
- The check uses the eTIMS Settings singleton (`get_etims_settings`). It is not per company or per branch.

## Whitelisted API

These methods check read permission on Purchase Invoice. Without it, they throw "Permission Denied: you do not have read permission for Purchase Invoice."

| Method | Arguments | Returns |
|---|---|---|
| `kenya_etims_compliance.custom_methods.payment_entry.check_payment_eligibility` | `payment_entry_name` | `{eligible, unverified_invoices, manual_verified_invoices, message}`. The message is "All invoices are verified. Payment can be made.", "Payment can be made. Note: Some invoices were manually verified." or "{n} invoice(s) not verified. Please verify before payment.". On error it returns `{eligible: false, error, message}`. It ignores the eTIMS Settings switches. |
| `kenya_etims_compliance.custom_methods.payment_entry.get_payment_verification_summary` | `from_date`, `to_date` (optional, on `posting_date`) | `{total_payments, verified_payments, unverified_payments, manual_override_payments, verification_rate}` over all submitted Payment Entries. A payment with no Purchase Invoice reference counts as verified. It loads every Payment Entry and invoice one by one, so it is slow on large sites. |
| `kenya_etims_compliance.custom_methods.payment_entry.get_unpaid_invoices_summary` | none | `{unverified_unpaid, verified_unpaid, total_unpaid, unverified_amount, verified_amount}` for submitted Purchase Invoices whose status is not `Paid`. Amounts are `grand_total`. |

## How to verify

- The Payment Entry status is **Submitted**.
- `check_payment_eligibility` returns `eligible: true` for it.
- For overrides, Error Log holds the "Manual Verification Override: {invoice}" entry written when the invoice was overridden.

## Common errors

| Message | Cause | Fix |
|---|---|---|
| Cannot make payment for unverified invoices. | A referenced Purchase Invoice has **Invoice Verified** unticked and warning mode is off | Verify or manually verify the invoice, then submit again. |
| Notice: The following invoices were manually verified (override) … | Informational; the payment went through | None. The record is kept for audit. |
| Payment submits without any check | **Enforce Invoice Verification** is 0, or the reference rows are not Purchase Invoices | Intended behaviour. Turn enforcement on in eTIMS Settings if required. |

## Related pages

- [Invoice Checker](./invoice-checker.md)
- [Purchase Invoice custom fields](../reference/purchase-invoice-custom-fields.md)
- [eTIMS Settings](../getting-started/etims-settings.md)
- [eTIMS Payment Reconciliation report](../reports/etims-payment-reconciliation.md)
- [Error Logging](../administration/error-logging.md)
