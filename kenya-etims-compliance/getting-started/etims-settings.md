---
title: eTIMS Settings
order: 30
---

# eTIMS Settings

**eTIMS Settings** holds the site-wide options of the app: the KRA URLs, timeouts and retries, the background queue, training mode, VAT status and the purchase-payment rule. It is a single record. Device credentials and the Sandbox/Production choice are **not** here; they are per branch on [TIS Device Initialization](../reference/tis-device-initialization.md).

Open it from **eTIMS Settings** in the sidebar of the eTIMS workspace, or at `/app/etims-settings`. Only **System Manager** and **eTIMS Administrator** can change it; **eTIMS Auditor** can read and print it.

![eTIMS Settings form with the eTIMS workspace sidebar](../images/etims-settings-01-form.png)

The [reference page](../reference/etims-settings.md) lists every field, its default, and the code that reads it. This page covers what to check on a new site.

## Before the first live invoice

Work through these in order. Each item names the field label on the form.

1. **VAT Obligation.** Choose `Registered` if the company is VAT-registered with KRA, otherwise `Not Registered`. With `Not Registered`, VAT-rated lines on eTIMS sales invoices are sent as Non-VAT (band D). A blank value behaves like `Registered`.
2. **Training Mode.** Leave it off for live use. When it is on, every sales receipt is sent with receipt type `T` and printed as a training receipt. Training Mode is not the same as the Sandbox; see [Sandbox and Production](sandbox-and-production.md#training-mode-is-not-sandbox).
3. **Production API URL / Sandbox API URL.** Leave the defaults (`https://etims-api.kra.go.ke/etims-api/` and `https://etims-api-sbx.kra.go.ke/etims-api/`) unless KRA gives you different hosts. Keep the trailing `/`.
4. **Enable Background Queue.** When ticked, invoices and stock movements are sent to KRA from a background job, and failures are retried every 5 minutes by the scheduler. When cleared, they are sent during submit and the user waits for KRA. The queue needs running background workers and scheduler. See [Invoice queue and retry](../workflows/invoice-queue-and-retry.md).
5. **Enforce Invoice Verification** and **Allow Payment Without Verification.** With enforcement on (the default), a Payment Entry that pays a Purchase Invoice not verified with KRA cannot be submitted. Tick **Allow Payment Without Verification** to downgrade the block to a warning. See [Payment validation](../workflows/payment-validation.md).
6. **Save.** Then use **eTIMS Actions > Test Connection** to check that the active device for your branch can reach KRA.

> **Unverified:** not exercised (production device). Test Connection calls KRA `selectOrgUsrInfo` and was not run for these docs.

![Invoice Queue Settings with the queue status panel, Training Mode and VAT Obligation](../images/etims-settings-03-form-queue-training.png)

## Timeouts and retries

**API Timeout (seconds)**, **Enable Retry Logic**, **Max Retry Attempts** and **Retry Delay (seconds)** control every call made through the app's KRA client:

- Each attempt waits up to **API Timeout** seconds. The form refuses a value below 1 and warns above 300.
- Only a network connection error is retried, up to **Max Retry Attempts** times, with **Retry Delay** seconds between attempts. A timeout or a KRA error code is not retried.
- **Max Retry Attempts** is also the retry limit given to each new queue entry.

If KRA is unreachable, a built-in circuit breaker stops all calls once 5 connection errors or timeouts have been counted with less than 5 minutes between them. Every attempt counts, so with 3 attempts per call two failed calls are enough. Calls then fail at once with "eTIMS circuit breaker is open. Too many recent failures. Will auto-reset in 5 minutes." until 5 minutes pass without a new failure or a call succeeds. The threshold cannot be changed here.

## Settings that currently do nothing

These fields are on the form but no code reads them (details on the [reference page](../reference/etims-settings.md#fields)):

- **Enforce Branch Isolation** and **Allow Cross-Branch Operations**. Branch rules are described in [Branches](branches.md#branch-isolation).
- **Enable Permission Logging**.
- **Error Notification Email**. No email is sent.
- **Default Search Limit** and **Max Search Limit**, apart from the check that the default is not above the maximum.
- **Queue Max Retries** and **Queue Retry Interval (minutes)**. The queue uses **Max Retry Attempts** and a fixed 5-minute schedule.
- **Auto-Verify Invoices**. Its handler is not registered in `hooks.py`.

**Wait for eTIMS before printing receipt** and **eTIMS print wait (seconds)** are passed on to the CoaleTech POS app and are not used by this app itself.

## eTIMS Actions menu

![eTIMS Actions menu on the settings form](../images/etims-settings-04-actions-menu.png)

| Action | Use it to |
|---|---|
| **Run Setup Wizard** | Open the [Setup Wizard](setup-wizard.md) |
| **View Dashboard** | See this month's counts: sales sent and pending, purchases matched, queue failures, supplier verification, compliance score, days to the filing deadline |
| **Test Connection** | Check that the active device of your branch can reach KRA |
| **Bulk Retry Failed** | Re-queue every failed queue entry that is still under its retry limit |

## Related pages

- [eTIMS Settings reference](../reference/etims-settings.md)
- [Setup Wizard](setup-wizard.md)
- [Sandbox and Production](sandbox-and-production.md)
- [Roles and Permissions](roles-and-permissions.md)
