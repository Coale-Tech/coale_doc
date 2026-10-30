---
title: eTIMS Troubleshooting
order: 350
---

This page lists the symptoms, causes, and fixes for problems observed in Coale POS's eTIMS integration, traced from code paths and from actual behaviour on the sandbox site during documentation.

---

## Symptom table

| Symptom | Likely cause | Fix |
|---|---|---|
| "Kenya eTIMS is not fully installed and migrated on this site" on save | `is_etims_integration_available()` returned false | Run `bench --site <site> migrate` for `kenya_etims_compliance`; check all required custom fields exist (see [Enabling eTIMS](enabling-etims.md)) |
| POS cashier sees receipt without QR code | KRA signing took longer than `etims_print_wait_seconds` (default 6 s) | Normal; QR auto-reprints when `etims_invoice_signed` event fires. Check `localStorage["etims_pending_reprints"]`. Increase wait timeout in eTIMS Settings if needed. |
| No auto-reprint after timed-out signing | Device was offline or tab was closed before the realtime event arrived | `reconcilePendingReprints` runs on next POS page mount; or open Past Orders and reprint manually. |
| `custom_etims_queue_status = "Failed"`, error "999 — Unrecognized error code" | KRA rejected the request; cause not determined (seen on the sandbox) | Retry manually: open the invoice in Frappe Desk → **eTIMS Actions → Re-queue** (if available), and check the device and payload in [eTIMS Fields](../reference/etims-fields.md). > **Unverified:** whether 999 clears on retry. |
| `custom_etims_queue_status = "Failed"`, item missing tax classification | Item's Sales Account has no `custom_tax_code` set | Open the Item's Sales Account in **Chart of Accounts** and set **Tax Code** (`custom_tax_code`). |
| Invoice signed flag set but QR URL missing | Queue processor `_handle_sales_invoice_success` failed before writing QR | Check Frappe Error Logs for "eTIMS Stock IO Error". The invoice is still signed at KRA; the QR will not appear unless the error is resolved and the record is manually updated. |
| "Invalid Request" in POS cashier payment dialog | POS Opening Entry is outdated (age > ~30 days) | Close the current session (**More actions → Close session**) and open a new one. See "Outdated POS Opening Entry" below. |
| `custom_update_invoice_in_tims` remains 0 after submit | Invoice was created by an API path that set `docstatus = 1` before insert, bypassing `before_save` hooks | Always use `create_pos_invoice`. Do not pre-set `docstatus`. See `api/pos.py` lines 893–907 for the documented reason. |
| Print dialog blocked — shows "Finalizing" indefinitely | `waitForEtimsSigned` promise did not resolve | Rare; clear by refreshing the POS page. Check for JavaScript errors in the browser console on `etimsGate.js`. |
| `Coale POS Settings` field `enable_etims_integration` not visible | The field was not added — `kenya_etims_compliance` not installed | Install the app and run migrate. |

---

## Outdated POS Opening Entry

**Symptom**: After clicking **Complete Payment**, the payment dialog shows:

> POS Opening Entry - POS-OPE-YYYY-NNNNN is outdated. Please close the POS and create a new POS Opening Entry.

**Cause**: The POS session (POS Opening Entry) has been open for more than its configured maximum age. The `validate_pos_session` API (`api/session_management.py:272`) checks the entry age and rejects checkout.

**Fix**:
1. Click **Cancel** in the payment dialog.
2. Click **More actions → Close session** in the top-right of the POS.
3. Confirm the closure (items in cart will be lost).
4. Select the profile again and open a new session.

---

## Signing stuck at "Queued"

**Symptom**: `custom_etims_queue_status = "Queued"` for more than a few minutes.

**Cause**: The background queue processor is not running.

**Fix**: Ensure the Frappe scheduler is running:

```bash
bench --site <site> doctor
```

Check for any failed workers. The queue processor job is scheduled as part of `kenya_etims_compliance`'s scheduled tasks. It processes `eTIMS Invoice Queue` entries in order.

---

## Tax mismatch or missing tax code

**Symptom**: KRA returns a `400` or `422` error about an item's tax classification.

**Cause**: The Account linked as the tax account for a line item does not have `custom_tax_code` set, or the tax code does not match KRA's supported values (A = VAT Standard, B = VAT Zero-rated, C = VAT Exempt, D = Non-VAT).

**Fix**:
1. In **Frappe Desk → Accounting → Chart of Accounts**, find the tax account used on the Sales Invoice.
2. Open it and set **Tax Code** (`custom_tax_code`) to the correct KRA code.
3. Retry the queue entry.

---

## Offline sales and eTIMS signing

Sales completed while the POS device is offline are stored locally and synced to the server when connectivity is restored (`offline_sync.py`). After sync, the Sales Invoice is submitted normally and follows the standard signing path.

The eTIMS signing for offline-synced sales therefore happens after the cashier reconnects, not at the time of sale. The QR reprint mechanism handles this: the pending reprint is written to `localStorage` during sync and cleared after signing.

The `reconcilePendingReprints` backstop handles any reprint whose realtime event arrived before the device reconnected: it fires on session load and retries any localStorage entries that did not receive a signed confirmation.

---

## POS SPA CSRF token

The Coale POS SPA reads `window.csrf_token` for every API request. The token is
injected by the server-rendered `coale-pos.html` template's boot loop (Jinja:
`{% for key in boot %} window["{{ key }}"] = ... {% endfor %}`). This requires
Frappe to find and load the Python controller `coale_pos/www/coale_pos.py` (note
the underscore form — Frappe converts hyphens in template names to underscores
when searching for the companion Python module). A secondary safety net in
`frappeShim.js` reads `window.frappe.csrf_token` (from the boot's `frappe`
object) and propagates it to `window.csrf_token` if the top-level key was not
set.

The boot values are produced by `get_context` in `coale_pos/www/coale_pos.py`,
which converts every value to a plain `str` (a werkzeug `LocalProxy` such as
`frappe.lang` makes the template's `tojson` fail with a 500).

If you see `CSRFTokenError` errors after a fresh login, clear browser cookies,
reload the page, and ensure the server is running the latest app code (run
`bench migrate`).

---
## Checking eTIMS status from the Past Orders panel

The **Past Orders** panel in the POS cashier UI shows each sale's status. When an invoice's `custom_etims_queue_status` is `Failed`, the Past Orders entry displays a visual failure badge next to the invoice. This gives the cashier an at-a-glance signal that the fiscal receipt was not submitted to KRA.

To open Past Orders: click the grid/list icon in the top-right of the POS cashier screen. Each row shows the invoice name, total, and queue status. Click the row to open the detail view, which includes a **Reprint** action — useful if the QR auto-reprint was missed.

See [Past Orders](past-orders.md) for the full workflow.


## Related pages

- [Enabling eTIMS](enabling-etims.md)
- [eTIMS Signing at Checkout](etims-signing-at-checkout.md)
- [eTIMS Receipts and Reprints](etims-receipts-and-reprints.md)
- [eTIMS fields reference](../reference/etims-fields.md)
- [kenya_etims_compliance troubleshooting](../../kenya-etims-compliance/administration/troubleshooting.md)
