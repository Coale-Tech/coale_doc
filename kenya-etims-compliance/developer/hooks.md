---
title: Hooks
order: 20
---

# Hooks

All Frappe hook registrations are in `kenya_etims_compliance/hooks.py`. This page documents every active entry.

## App metadata

```python
app_name        = "kenya_etims_compliance"
app_title       = "eTIMS"
app_publisher   = "Upande Ltd"
app_description = "Frappe Etims Compliance App"
app_email       = "dev@upande.com"
app_license     = "mit"
required_apps   = ["frappe", "erpnext"]
```

## Apps screen

```python
add_to_apps_screen = [{
    "name": "kenya_etims_compliance",
    "logo": "/assets/kenya_etims_compliance/images/etims-icon.jpg",
    "title": "eTIMS",
    "route": "/app/etims-compliance",
    "has_permission": "kenya_etims_compliance.check_app_permission",
}]
```

Adds the eTIMS tile to the Frappe v16 apps home screen. Permission is checked by `check_app_permission` in the package `__init__.py`.

## Global CSS

```python
app_include_css = [
    "/assets/kenya_etims_compliance/css/etims_dashboard.css",
    "/assets/kenya_etims_compliance/css/etims_setup_wizard.css",
]
```

Included in every Desk page. `etims_dashboard.css` styles the workspace dashboard modal and queue dashboard. `etims_setup_wizard.css` styles the setup wizard page.

## SVG icons

```python
app_include_icons = ["/assets/kenya_etims_compliance/icons.svg"]
```

Registers the `icon-etims` symbol for use in the Desk.

## Jinja

```python
jinja = {
    "methods": ["kenya_etims_compliance.utils.escpos.escpos_qr"],
}
```

Adds `escpos_qr` to Jinja templates. Used in the POS thermal receipt print format to emit a byte-safe ESC/POS QR code command.

## Installation hooks

```python
before_install = "kenya_etims_compliance.installation.etims_roles.before_install"
after_install  = "kenya_etims_compliance.installation.after_install.after_install"
after_migrate  = [
    "kenya_etims_compliance.installation.after_install.setup_workspace_sidebar",
    "kenya_etims_compliance.installation.after_install.setup_desktop_icon",
    "kenya_etims_compliance.custom_methods.install_queue_fields.install_queue_fields",
    "kenya_etims_compliance.setup_dashboard.execute",
]
```

- **`before_install`**: Creates the seven eTIMS roles before any DocType is installed.
- **`after_install`**: Sets up the eTIMS workspace, imports fixtures, creates Number Cards and Dashboard Charts.
- **`after_migrate`**: Re-runs workspace sidebar, desktop icon, queue field installation, and dashboard chart setup after every `bench migrate`. Safe to run multiple times.

## Form JS scripts (`doctype_js`)

| DocType | Script file |
|---|---|
| Item | `custom_methods/item.js` |
| Customer | `custom_methods/customer.js` |
| BOM | `custom_methods/bom.js` |
| Sales Invoice | `custom_methods/sales_invoice.js` |
| Purchase Invoice | `custom_methods/purchase_invoice.js` |
| Supplier | `custom_methods/supplier.js` |

## List JS scripts (`doctype_list_js`)

| DocType | Script file |
|---|---|
| Item | `custom_methods/item_list.js` |

## Document events (`doc_events`)

### Sales Invoice

| Event | Handler |
|---|---|
| `before_validate` | `custom_methods.sales_invoice.enforce_vat_obligation` |
| `before_save` | `custom_methods.sales_invoice.validate` |
| `before_submit` | `custom_methods.sales_invoice.trnsSalesSaveWrReq` |
| `on_update` | `custom_methods.sales_invoice.insert_invoice_number` |
| `on_submit` | `custom_methods.bin.on_submit` |
| `on_submit` | `custom_methods.sales_invoice.show_etims_queued_message` |

`enforce_vat_obligation`: determines if the invoice must be reported to eTIMS.
`validate`: field-level validation for eTIMS custom fields.
`trnsSalesSaveWrReq`: sends invoice to KRA; queues on retryable failure.
`insert_invoice_number`: writes KRA sequence number after commit.
`bin.on_submit`: updates stock bin records.
`show_etims_queued_message`: shows a user message if transmission was deferred.

### Stock Entry

| Event | Handler |
|---|---|
| `before_validate` | `custom_methods.stock.insert_tax_rate_and_amount` |
| `before_submit` | `custom_methods.stock.update_stock_to_etims` |
| `on_submit` | `custom_methods.bin_stock_entry.on_submit` |

### Item

| Event | Handler |
|---|---|
| `before_save` | `custom_methods.item.autofill_tims_info` |

Auto-fills eTIMS classification fields from `eTIMS Item Information` when the item is saved.

### Supplier

| Event | Handler |
|---|---|
| `validate` | `custom_methods.supplier.validate` |

Validates the supplier KRA PIN format on save.

### Purchase Invoice

| Event | Handler |
|---|---|
| `before_save` | `custom_methods.purchase_invoice.validate` |
| `before_submit` | `custom_methods.purchase_invoice.trnsPurchaseSaveReq` |
| `on_update` | `custom_methods.purchase_invoice.insert_invoice_number` |
| `on_change` | `custom_methods.purchase_invoice.add_taxes` |
| `on_submit` | `custom_methods.bin.on_submit` |

### Payment Entry

| Event | Handler |
|---|---|
| `before_submit` | `custom_methods.payment_entry.validate_payment_for_etims_invoice` |

Validates that the payment references eTIMS-compliant invoices before submission (Phase 1 Invoice Checker integration).

## Scheduler events

| Schedule | Handler |
|---|---|
| `*/5 * * * *` (every 5 min) | `custom_methods.queue_processor.retry_failed_invoices` |
| `*/15 * * * *` (every 15 min) | `tasks.fetch_purchase_transactions` |
| daily | `tasks.fetch_kra_notices` |
| daily | `tasks.run_reconciliation_task` |
| daily | `tasks.fetch_import_items` |
| daily | `tasks.send_deadline_reminders` |
| weekly | `tasks.verify_supplier_pins` |
| weekly | `tasks.calculate_supplier_scores` |
| monthly | `tasks.generate_compliance_score` |

## Fixtures

```python
fixtures = [
    {"dt": "Custom Field", "filters": [["module", "=", "Kenya Etims Compliance"]]},
    {"dt": "Workspace",    "filters": [["name", "=", "eTIMS Compliance"]]},
    {"dt": "Role",         "filters": [["name", "in", [
        "eTIMS Administrator", "eTIMS Manager", "eTIMS Operator",
        "eTIMS Auditor", "eTIMS Sales Clerk", "eTIMS Purchase Clerk", "eTIMS Store Keeper"
    ]]]},
    {"dt": "eTIMS Credit Note Reason", "filters": [["code", "!=", ""]]},
]
```

On v16, a `Workspace Sidebar` fixture is added dynamically from a try/except block.

## Related pages

- [Architecture](architecture.md)
- [Scheduled Jobs](../administration/scheduled-jobs.md)
- [Extending](extending.md)
