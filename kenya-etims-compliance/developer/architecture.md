---
title: Architecture
order: 10
---

# Architecture

## Module map

The app is organised as a single Frappe app with the following Python package structure:

```
kenya_etims_compliance/
  hooks.py                       — Frappe hook registrations
  tasks.py                       — Scheduler task entry points
  setup_dashboard.py             — Creates Number Cards and Dashboard Charts
  retry_may2026.py               — One-off script that prints eTIMS Invoice Queue counts (not wired to any hook)
  patches.txt, patches/          — One post-model-sync patch: v15_repair_child_table_columns
  custom_fields/                 — supplier_etims_fields.json, purchase_invoice_etims_fields.json (not loaded by any code)
  custom_methods/                — Business logic per document type and feature
    sales_invoice.py / .js       — Sales Invoice hooks, payload builder, sign_submitted_invoice
    purchase_invoice.py / .js    — Purchase Invoice hooks
    stock.py, bin.py, bin_stock_entry.py — Stock Entry hooks and stock-master updates
    item.py / .js, item_list.js  — Item registration and lookups
    customer.py / .js, supplier.py / .js — Customer and Supplier eTIMS actions
    queue_processor.py           — eTIMS Invoice Queue: enqueue, worker, retry
    install_queue_fields.py      — Creates queue and receipt-label custom fields (after_migrate)
    receipt_labels.py            — Receipt label (NS/NC/CS/CC/TS/TC/PS) logic
    reconciliation.py            — Purchase reconciliation engine
    stock_reconciliation_etims.py — Stock reconciliation helpers
    compliance_scoring.py        — Monthly compliance score
    supplier_scoring.py          — Weekly supplier score
    notifications.py             — Email alert helpers
    device_status.py, etims_status.py, dashboard.py — Connection checks, copy counts, dashboard data
    setup_wizard.py              — eTIMS Setup Wizard page back end
    import_workflow.py           — Import item fetch and processing
    invoice_checker.py, payment_entry.py — Invoice verification and Payment Entry validation
    purchase_order.py, stock_release.py, organization.py — Purchase orders, stock release numbers, org info
    bom.py / bom.js              — BOM sync
    bulk_operations.py           — Bulk registration helpers
  utils/
    kra_client.py                — Centralized KRA API client (post, retry, circuit breaker)
    etims_utils.py               — eTIMS class: request builders, date helpers, error logging
    error_codes.py               — KRA result code → message mapping
    pin_checker.py               — Supplier PIN verification
    permissions.py               — Permission helpers (can_sync_to_etims, ...)
    escpos.py                    — ESC/POS QR helper for the thermal print format
    version_utils.py             — Frappe version detection
  installation/
    after_install.py             — Post-install workspace, sidebar and icon setup
    etims_roles.py               — Role creation
  kenya_etims_compliance/        — Frappe module
    doctype/                     — 42 DocTypes
    report/                      — 9 Script Reports
    page/etims_setup_wizard/     — Setup Wizard page
    print_format/                — kenya_detailed_tax_invoice, kenya_etims_pos_receipt
    custom/                      — Module-level custom field and property-setter JSON for ERPNext DocTypes
    custom_fields/               — Copy of the two orphan JSON files above
    workspace/, workspace_sidebar/, desktop_icon/
    test_etims_api.py            — API tests
  fixtures/                      — custom_field, etims_credit_note_reason, role, workspace, workspace_sidebar
  tests/                         — Unit tests (see Testing)
```

## Data flow: Sales Invoice submission to KRA

The steps below trace a Sales Invoice from save to a stored KRA receipt. Frappe runs `before_save` only on a draft save. On submit it runs `before_validate`, `before_submit`, `on_update` and then `on_submit`. An invoice is normally saved as a draft first, so steps 3 and 4 have already run at least once before you submit.

1. **You save, then submit, the Sales Invoice** in Desk or POS.
2. **`before_validate`** (`sales_invoice.enforce_vat_obligation`): when **VAT Obligation** in [eTIMS Settings](../getting-started/etims-settings.md) is `Not Registered`, removes VAT-bearing tax rows (rate > 0) from eTIMS-bound invoices before ERPNext calculates taxes.
3. **`before_save`** (`sales_invoice.validate`): if the invoice has a POS Profile whose `custom_enable_etims_signing` is set, sets `custom_update_invoice_in_tims = 1`. If the invoice already has a `custom_invoice_number` that collides with another invoice, clears it and calls `insert_invoice_number` to allocate a fresh one.
4. **`on_update`** (`sales_invoice.insert_invoice_number`): throws `Sales Invoice must have at least one item to submit to eTIMS` when the invoice has no items. When `custom_update_invoice_in_tims` is set, it reads the user's eTIMS branch and its `TIS Device Initialization` record, and computes the tax-band amounts. It assigns `custom_invoice_number` once (an existing number is kept) and adjusts **Update Stock**: the flag is turned off when the invoice links to a Delivery Note or has no stock items, and you are warned when it is off but stock items are present. It writes `custom_sales_control_unit`, `custom_tax_branch_office`, `custom_total_taxable_amount`, `custom_total_nontaxable_amount`, `custom_item_count`, `custom_total_discount_amount` and `custom_total_before_discount` with `db.set_value`.
5. **`before_submit`** (`sales_invoice.trnsSalesSaveWrReq`): returns immediately unless `custom_update_invoice_in_tims` is set. Otherwise builds the payload with `build_sales_payload(doc)` and then:
   - **Queue enabled** (`enable_queue` in eTIMS Settings, default on): calls `queue_processor.enqueue_invoice(doc, payload, "save_sales", branch_id)`. This inserts an [eTIMS Invoice Queue](../reference/etims-invoice-queue.md) entry with status `Queued`, sets `custom_etims_queue_status = Queued` and `custom_etims_queue_entry` on the invoice, and enqueues `process_queue_entry` on the `short` queue after commit. The submit does not wait for KRA.
   - **Queue disabled**: calls `KRAClient().save_sales(payload)` synchronously. On success, writes the receipt fields (`custom_current_receipt_number`, `custom_total_receipt_number`, `custom_internal_data`, `custom_receipt_signature`, `custom_control_unit_date_time`/`_date`/`_time`, `custom_receipt_qr_code`, `custom_receipt_qr_url`), creates the [eTIMS Sales Receipt](../reference/etims-sales-receipt.md), calls `stockIOSaveReq`, and sets `custom_update_sales_to_etims = 1`. On a KRA error or a connection/timeout/HTTP error, throws and the submit is rolled back.
6. **`on_submit`**:
   - `bin.on_submit`: eTIMS stock-master update for the invoice items.
   - `sales_invoice.show_etims_queued_message`: shows the "queued" message only after the submit has succeeded.
7. **Background worker** (`queue_processor.process_queue_entry`): locks the queue row (`SELECT ... FOR UPDATE`), skips it unless status is `Queued` or `Failed`, sets `Processing`, runs a pre-flight `check_status()`, then calls the `KRAClient` method named in `api_endpoint`. On success sets `Sent` and calls `_handle_success`, which writes the same receipt fields as the synchronous path, sets `custom_update_sales_to_etims = 1`, publishes the realtime event `etims_invoice_signed`, creates the eTIMS Sales Receipt and calls `stockIOSaveReq`. On failure sets `Failed`, increments `retry_count`, and sets `next_retry_at` with exponential backoff (1, 2, 4, 8, 16, then capped at 30 minutes).
8. **Scheduler, every 5 minutes** (`queue_processor.retry_failed_invoices`): re-enqueues stuck entries. See [Scheduled jobs](../administration/scheduled-jobs.md).

## Data flow: KRA purchase pull

1. **Every 15 minutes**: `tasks.fetch_purchase_transactions` calls `selectTrnsPurchaseSalesList` with `lastReqDt`.
2. New entries are inserted into [eTIMS Purchase Register Entry](../reference/etims-purchase-register-entry.md) with `match_status = Pending`.
3. **Daily**: `tasks.run_reconciliation_task` calls `reconciliation.run_reconciliation` for the previous month. It matches register entries to local Purchase Invoices and writes an [eTIMS Reconciliation Log](../reference/etims-reconciliation-log.md).

## Data flow: Item registration

1. You click the **Register Item** button (custom field `custom_register_item` on Item).
2. `item.js` calls `custom_methods.item.validate_item_for_etims`. If it returns errors, a dialog titled "Item cannot be registered in eTIMS" lists them and the flow stops.
3. Otherwise the form calls the registration method. `custom_methods.item.itemSaveReq` checks `can_sync_to_etims("Item")` and then calls `eTIMS.itemSaveReq` in `utils/etims_utils.py`, which calls `KRAClient().save_item(payload)`.
4. On success it sets `custom_registered_in_tims = 1` on the Item and saves it. On error it logs the error with `eTIMS.log_errors("Item Registration", ...)` and returns `{"Error": ...}` to the form.

Separately, `Item.before_save` (`item.autofill_tims_info`) fills the eTIMS item fields when `custom_update_item_to_tims = 1` and the item is not yet registered. It throws if the item's creator or modifier is not a registered eTIMS Branch User.

## KRA API layer

All outbound KRA calls go through `KRAClient` in `utils/kra_client.py`. See [KRA client](kra-client.md). The client:
- Resolves authentication headers from the active `TIS Device Initialization` for the user's branch.
- Applies a circuit breaker (5 failures, then a 5-minute lockout).
- Retries only on `ConnectionError`, up to `max_retry_attempts` and only when `enable_retry_logic` is set.
- Maps `resultCd` to messages through `utils/error_codes.py`.
- Writes an `Integration Request` audit row only when the caller passes `reference_doctype`. The queue processor and the synchronous sales path call `save_sales(payload)` without one, so those submissions are not logged to Integration Request.

## DocType relationships

| DocType | Relates to |
|---|---|
| `eTIMS Settings` | Singleton; global configuration |
| `TIS Device Initialization` | One per branch; holds auth headers (PIN, branch ID, communication key) |
| `eTIMS Invoice Queue` | Child of a submission attempt; one row per failed/pending submission |
| `eTIMS Sales Receipt` | Created per transmitted Sales Invoice; stores KRA receipt details |
| `eTIMS Purchase Register Entry` | Created by the 15-min pull task; one per KRA purchase record |
| `eTIMS Reconciliation Log` | One per reconciliation run |
| `eTIMS Compliance Score` | One per month (per branch); computed monthly |
| `eTIMS Notice` | One per KRA notice; created by the daily fetch task |
| `Error Logging` | Legacy; current logging goes to Frappe's built-in `Error Log` |

## CSS and JS assets

Two CSS files are included globally via `app_include_css` in `hooks.py`:
- `etims_dashboard.css` — Dashboard and queue UI styles
- `etims_setup_wizard.css` — Setup wizard page styles

Custom JS form scripts are registered via `doctype_js` and `doctype_list_js` (see [Hooks](hooks.md)).

## Related pages

- [Hooks](hooks.md)
- [KRA Client](kra-client.md)
- [Extending](extending.md)
