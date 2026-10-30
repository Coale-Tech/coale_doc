---
title: Extending
order: 70
---

This page documents the extension points that the app exposes through code structure or configuration. Only what is actually implemented in the source is listed here; speculative extension points are marked `> **Unverified:**`.

## Custom fields on POS Profile (the custom fields panel)

Coale POS reads a set of custom field definitions from the POS Profile at startup (`coale_pos.api.pos.get_pos_custom_fields`) and renders them as an extra panel in the POS form. Any custom field you add to the `POS Profile` DocType with `module = Coale POS` will be picked up automatically.

**How it works:**

1. `get_pos_custom_fields(pos_profile)` fetches all `Custom Field` records where `dt = "POS Profile"` and `module = "Coale POS"`.
2. The Vue component reads the returned field definitions and renders appropriate inputs (text, select, check, etc.) using the `posCustomFields` and `customFieldValues` refs in the `pos.js` store.
3. The entered values are passed in the `invoice_data` payload when `create_pos_invoice` is called, and stored as custom fields on the Sales Invoice.

**Steps to add a custom field:**

1. In Desk, go to **Custom Field → New**.
2. Set `Document Type = POS Profile`, `Module = Coale POS`.
3. Fill in the field label, fieldtype, and fieldname.
4. Save and reload the POS.

The field will appear in the POS form's custom fields section without any code change.

## Hooks you can override

### Adding a doc_events handler in your app

You can listen to the same document events in a custom app without modifying `coale_pos`:

```python
# your_app/hooks.py
doc_events = {
    "Sales Invoice": {
        "on_submit": "your_app.your_module.on_pos_invoice_submit"
    }
}
```

Frappe calls all registered handlers for an event; they do not replace each other.

### Overriding the DocType controller further

`coale_pos` already overrides `POS Opening Entry` with `CoalePOSOpeningEntry`. If you need to extend this override in your own app:

1. Create a subclass:
   ```python
   # your_app/overrides/pos_opening_entry.py
   from coale_pos.overrides.pos_opening_entry import CoalePOSOpeningEntry

   class YourPOSOpeningEntry(CoalePOSOpeningEntry):
       def validate(self):
           super().validate()
           # your logic
   ```
2. Register it in your app's `hooks.py`:
   ```python
   override_doctype_class = {
       "POS Opening Entry": "your_app.overrides.pos_opening_entry.YourPOSOpeningEntry"
   }
   ```

Only one override can be active per DocType. If two apps both override the same DocType, the last one installed wins. Use subclassing to chain them.

## Adding a payment method

Payment methods available in the POS are the modes of payment configured on the **POS Profile** (ERPNext standard). To add a new payment mode:

1. Create a **Mode of Payment** in Desk (e.g. "Tap-to-Pay").
2. Add an account link to the mode under the company.
3. Add the mode to the **POS Profile → Payments** child table.
4. The mode will appear in the payment dialog automatically.

For **contactless payment** integration (QR or NFC), the `contactless_payment.py` module provides the server-side callbacks. On the frontend, the payment dialog reads `get_payment_capabilities` to know whether QR/NFC options should be shown.

To add a brand-new payment mode with a custom UI flow:
1. Add the mode to the POS Profile.
2. In `Retail.vue` or the payment dialog component, add a branch for the new mode's `mode_of_payment` value.
3. Wire up the server callback (if the payment is initiated externally) to `contactless_payment.nfc_payment_callback` or create a new whitelisted endpoint.

## Adding an offer type

Coale POS Offer documents have an `offer_type` select field. The evaluation logic is in `coale_pos/api/offers.py` in the `_evaluate_offer` and `_compute_reward` functions. These functions use `if/elif` branches on `offer_type`.

To add a new offer type:

1. Add the new value to the `offer_type` select field options in the `Coale POS Offer` DocType JSON (or via Custom Field).
2. Extend `_evaluate_offer` and `_compute_reward` in a custom app. However, since these are internal functions (not whitelisted), you cannot override them without forking `offers.py` or monkey-patching.

> **Unverified:** There is no plugin or hook mechanism for injecting a new offer type without modifying the source or patching at import time. The current architecture requires modifying `offers.py` to add a new type.

**Practical approach:** Create a separate `Coale POS Offer`-like DocType in your app, implement its own evaluation endpoint, and call it from a `doc_events` or a custom Vue service. Then contribute the new type upstream if it is generally useful.

## Adding a report

The six Coale POS reports are standard ERPNext Script Reports. To add a seventh:

1. Create a **Report** DocType in your custom app with `ref_doctype = Sales Invoice` and `module = <Your Module>`.
2. Write the Python script in `your_app/your_app/report/your_report/your_report.py`.
3. The report will appear in the Reports list accessible from the POS Dashboard Workspace.

Do not add custom reports to the `Coale POS` module; they would be exported as fixtures and conflict with future upgrades.

## Extending the Vue frontend

The frontend is a compiled Vite build; it is not designed for hot-extension without a rebuild. However:

- **Adding a page:** Create a new Vue page, add a router entry, rebuild (see [frontend.md](frontend.md#adding-a-new-page)).
- **Adding a Pinia store:** Create a store file and import it where needed.
- **Overriding API calls:** Because the frontend uses `frappe-ui`'s `call` directly, you can intercept at the `frappe.call` level by modifying `frappeShim.js`.

For white-label or multi-app builds, the recommended approach is to maintain a fork of the `frontend/` directory. No plugin architecture exists for the Vue app.

## Extending POS Role Permissions

The capability model is driven by the `POS Role Permission` DocType. To add a new capability:

1. Add a new Check field to `POS Role Permission` (via Custom Field or DocType edit).
2. Reference the field name in your backend code: `check_permission("your_capability")`.
3. The `permission.py` module reads capabilities from the matched `POS Role Permission` record dynamically, so new fields are picked up without code changes to `permission.py` (as long as the field name is used correctly in `_DEFAULT_PERMISSIONS` fallback dict).

> **Unverified:** The auto-discovery of new capability fields was not tested. The `_DEFAULT_PERMISSIONS` dict in `permission.py` must be updated to include the new capability's default value for roles that don't have a `POS Role Permission` record.
