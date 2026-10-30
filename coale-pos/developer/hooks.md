---
title: Hooks Reference
order: 20
---

All Frappe integration points for Coale POS are declared in `coale_pos/coale_pos/hooks.py`. This page covers every entry, what it does, and the source line it resolves to.

Source file: `coale_pos/coale_pos/hooks.py`.

## App metadata

```python
app_name = "coale_pos"
app_title = "Coale POS"
app_publisher = "CoaleTech"
app_description = "Retail Point of Sale with offline support"
app_email = "info@coale.tech"
app_license = "gpl3"
required_apps = ["erpnext"]
```

`required_apps` enforces that ERPNext is installed before Coale POS.

## Apps screen

```python
add_to_apps_screen = [{
    "name": "coale_pos",
    "logo": "/assets/coale_pos/images/coale-pos-icon.svg",
    "title": "Coale POS",
    "route": "/coale-pos",
    "has_permission": "coale_pos.api.permission.has_app_permission"
}]
```

Adds a tile to the Frappe app switcher. The `has_permission` callable (`coale_pos.api.permission.has_app_permission`) controls tile visibility: it returns `True` if the user holds any POS role (`POS Cashier`, `POS Sales Person`, `POS Manager`) or is assigned to a POS Profile. Source: `permission.py` lines 48–68.

## Website routes

```python
website_route_rules = [
    {'from_route': '/coale-pos', 'to_route': 'coale-pos'},
    {'from_route': '/coale-pos/<path:app_path>', 'to_route': 'coale-pos'}
]
```

Both rules resolve to the `coale-pos` www template (`coale_pos/www/coale-pos.html`), which serves the Vue SPA. The catch-all second rule allows Vue Router to handle all sub-paths (select-profile, sync, approvals, etc.) without Frappe intercepting them.

## Installation hooks

```python
after_install = "coale_pos.setup.install.after_install"
after_migrate = "coale_pos.setup.install.after_migrate"
```

- `after_install` runs once on first install. Creates default settings, roles, and fixtures.
- `after_migrate` runs after every `bench migrate`. Creates or updates the `Coale POS Settings` singleton and any fixtures that need post-schema-sync setup.

Source: `coale_pos/setup/install.py`.

## DocType class override

```python
override_doctype_class = {
    "POS Opening Entry": "coale_pos.overrides.pos_opening_entry.CoalePOSOpeningEntry"
}
```

Replaces the ERPNext `POS Opening Entry` controller class. The `CoalePOSOpeningEntry` override fixes a self-referential validation bug in the stock entry logic when multiple payment methods share the same account. Source: `coale_pos/overrides/pos_opening_entry.py`.

## Client scripts (Desk)

```python
doctype_js = {
    "Purchase Receipt": "public/js/purchase_receipt.js"
}
```

Injects a custom Desk client script into the **Purchase Receipt** form. This script adds a **Calculate POS Pricing** button that calls `coale_pos.api.purchase_pricing.get_pricing_draft_for_receipt`, allowing a buyer to preview margin-adjusted selling prices directly from the purchase receipt before committing them to Global Item Pricing. Source: `coale_pos/public/js/purchase_receipt.js`.

## Document Events (`doc_events`)

### Sales Invoice

| Event | Handler | What it does |
|---|---|---|
| `on_submit` | `coale_pos.api.pos.on_sales_invoice_submit` | Post-submit processing (loyalty accrual trigger, eTIMS signing queue) |
| `on_submit` | `coale_pos.api.activity_log.log_invoice_submit` | Writes an `invoice_submitted` audit row to `tabActivity Log` |
| `on_cancel` | `coale_pos.api.activity_log.log_invoice_cancel` | Writes an `invoice_cancelled` audit row |
| `validate` | `coale_pos.api.session_management.link_invoice_to_session` | Ensures the invoice carries the current `POS Opening Entry` name in a custom field, enabling session reconciliation |

### POS Opening Entry

| Event | Handler | What it does |
|---|---|---|
| `validate` | `coale_pos.api.session_management.validate_pos_opening` | Prevents duplicate open sessions for the same user/profile |
| `on_submit` | `coale_pos.api.session_management.on_pos_opening_submit` | Logs `session_opened` to Activity Log; invalidates the session cache |
| `on_cancel` | `coale_pos.api.session_management.on_pos_opening_cancel` | Marks the session as cancelled; cleans up any pending sync entries |

### POS Closing Entry

| Event | Handler | What it does |
|---|---|---|
| `validate` | `coale_pos.api.session_management.validate_pos_closing` | Checks for unsubmitted invoices linked to the session; blocks close if any exist |
| `on_submit` | `coale_pos.api.session_management.on_pos_closing_submit` | Logs `session_closed`; archives the session's sync log entries |
| `on_cancel` | `coale_pos.api.session_management.on_pos_closing_cancel` | Reverts session status to Open |

### Item

| Event | Handler | What it does |
|---|---|---|
| `validate` | `coale_pos.api.item_barcode.validate_barcode_uniqueness` | Raises a validation error if the item's barcode already exists on another Item |
| `on_update` | `coale_pos.api.cache.invalidate_item_cache` | Deletes the Redis item cache key so the next `get_cached_items` call re-fetches |
| `on_trash` | `coale_pos.api.cache.invalidate_item_cache` | Same cache invalidation on delete |

### Item Price

| Event | Handler | What it does |
|---|---|---|
| `on_update` | `coale_pos.api.cache.invalidate_item_cache` | Invalidates item cache (price is embedded in the cache payload) |
| `on_trash` | `coale_pos.api.cache.invalidate_item_cache` | Same |

### Pricing Rule

| Event | Handler | What it does |
|---|---|---|
| `on_update` | `coale_pos.api.cache.invalidate_pricing_cache` | Deletes the Redis pricing rules cache key |
| `on_trash` | `coale_pos.api.cache.invalidate_pricing_cache` | Same |

### Customer

| Event | Handler | What it does |
|---|---|---|
| `on_update` | `coale_pos.api.cache.invalidate_customer_cache` | Deletes the Redis customer cache key |
| `on_trash` | `coale_pos.api.cache.invalidate_customer_cache` | Same |

### Purchase Receipt

| Event | Handler | What it does |
|---|---|---|
| `on_submit` | `coale_pos.api.purchase_pricing.on_purchase_receipt_submit` | Auto-creates or updates a **Global Item Pricing** draft for the receipt's items, pre-filling buying price and suggested selling price |

### Landed Cost Voucher

| Event | Handler | What it does |
|---|---|---|
| `on_submit` | `coale_pos.api.purchase_pricing.on_landed_cost_voucher_change` | Recalculates landed cost in any Global Item Pricing drafts linked to the LCV's source receipts |
| `on_cancel` | `coale_pos.api.purchase_pricing.on_landed_cost_voucher_change` | Same (removes the landed cost component) |

### Coale POS Settings

| Event | Handler | What it does |
|---|---|---|
| `on_update` | `coale_pos.api.cache.invalidate_settings_cache` | Clears the Redis settings cache so the next request picks up the new configuration |

## Jinja methods

```python
jinja = {
    "methods": [
        "coale_pos.api.session_management.get_session_figures",
        "coale_pos.api.session_management.get_session_analytics"
    ]
}
```

Makes two functions callable from Jinja print templates:

- `get_session_figures(session_name)` — Returns totals for a POS session (invoice count, total sales, total cash, etc.) for use in closing report print formats.
- `get_session_analytics(session_name)` — Returns an analytics breakdown (per-payment-mode totals, top items) for richer closing reports.

Source: `coale_pos/api/session_management.py`.

## Fixtures

```python
fixtures = [
    {"dt": "Custom Field", "filters": [["module", "=", "Coale POS"]]},
    {"dt": "Property Setter", "filters": [["module", "=", "Coale POS"]]},
    {"dt": "Role", "filters": [["name", "in", ["POS Sales Person", "POS Cashier", "POS Manager"]]]},
    {"dt": "Report", "filters": [["module", "=", "Coale POS"]]},
    {"dt": "Notification", "filters": [["module", "=", "Coale POS"]]},
    {"dt": "Number Card", "filters": [["module", "=", "Coale POS"]]},
    {"dt": "Dashboard Chart", "filters": [["module", "=", "Coale POS"]]},
    {"dt": "Dashboard", "filters": [["name", "in", ["POS Analytics"]]]},
    {"dt": "Workflow State", "filters": [...]},
    {"dt": "Workflow Action Master", "filters": [...]},
    {"dt": "Workflow", "filters": [["document_type", "=", "Sales Invoice"], ["name", "like", "POS%"]]},
    {"dt": "Print Format", "filters": [["module", "=", "Coale POS"]]},
]
```

| Fixture DocType | What is exported |
|---|---|
| Custom Field | All custom fields with `module = Coale POS` (fields added to POS Profile, Sales Invoice, Item, etc.) |
| Property Setter | All property overrides (e.g. hiding or making fields mandatory) with the same module filter |
| Role | Three POS roles: **POS Sales Person**, **POS Cashier**, **POS Manager** |
| Report | All six POS reports |
| Notification | None currently shipped (filter matches zero records) |
| Number Card | KPI cards on the POS Dashboard |
| Dashboard Chart | Charts on the POS Analytics dashboard |
| Dashboard | The **POS Analytics** dashboard |
| Workflow State | States used by POS approval workflows: Draft, Pending Return Approval, Approved, Rejected, Pending Discount Approval, Discount Approved, Discount Rejected |
| Workflow Action Master | Actions: Submit for Approval, Approve, Reject, Request Discount Approval, Approve Discount, Reject Discount |
| Workflow | All workflows with `document_type = Sales Invoice` and `name LIKE 'POS%'` |
| Print Format | All print formats with `module = Coale POS` (thermal receipt, eTIMS receipt, session closing report) |

Fixtures are exported to JSON files in `coale_pos/fixtures/` and re-imported on every `bench migrate` (via `after_migrate`) and `bench --site <site> import-fixtures`.

## Scheduler events

See [Scheduled Jobs](../administration/scheduled-jobs.md) for the full list.

```python
scheduler_events = {
    "daily": ["coale_pos.tasks.daily"],
    "hourly": ["coale_pos.tasks.hourly"],
    "weekly": ["coale_pos.tasks.weekly"]
}
```
