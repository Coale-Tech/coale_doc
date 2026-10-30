---
title: Kenya eTIMS Compliance
order: 10
---

# Kenya eTIMS Compliance

The **Kenya eTIMS Compliance** app (`kenya_etims_compliance`, app title **eTIMS**, publisher Upande Ltd) connects ERPNext to the Kenya Revenue Authority (KRA) **eTIMS** API. When documents are submitted it sends sales, purchases, stock movements and item registrations to KRA. It also pulls KRA reference data (codes, item classifications, notices, purchase records) and provides reports and compliance tooling.

The app adds an **eTIMS** tile to the apps screen (route `/app/etims-compliance`) and an **eTIMS Compliance** workspace.

## Who it is for

| User | What the app does for them |
|---|---|
| Finance / tax team | Sends Sales and Purchase Invoices to KRA on submit, prints KRA receipt data and QR codes, provides VAT and daily (X/Z) reports |
| Accounts payable | Checks supplier PINs and invoices against KRA; validates Payment Entries for eTIMS invoices |
| Stock / warehouse | Reports stock movements and stock master levels to KRA; keeps Stock Release Numbers |
| System administrator | Sets up the device, branches, users, roles and [eTIMS Settings](getting-started/etims-settings.md) |
| Auditor | Read access to receipts, queue, logs and compliance scores (see [Roles and Permissions](getting-started/roles-and-permissions.md)) |

## What it replaces

Without an integration, every fiscal document has to be captured in ERPNext and again in KRA's systems. This app does the KRA transmission from ERPNext's own document events, so one submission does both.

## Feature map

### Sales workflows

| Feature | Page |
|---|---|
| Sales Invoice sync to KRA on submission | [Sales Invoice Sync](workflows/sales-invoice-sync.md) |
| Credit notes and return invoices | [Credit Notes and Returns](workflows/credit-notes-and-returns.md) |
| Background queue and retry | [Invoice Queue and Retry](workflows/invoice-queue-and-retry.md) |
| QR code and receipt generation | [Receipts and QR Codes](workflows/receipts-and-qr-codes.md) |

### Purchase workflows

| Feature | Page |
|---|---|
| Purchase Invoice sync to KRA on submission | [Purchase Invoice Sync](workflows/purchase-invoice-sync.md) |
| Pull KRA-generated purchase records | [KRA Purchase Pull](workflows/kra-purchase-pull.md) |
| Verify supplier KRA PIN | [Supplier PIN Verification](workflows/supplier-pin-verification.md) |
| Supplier compliance scoring | [Supplier Scoring](workflows/supplier-scoring.md) |
| Invoice Checker API integration | [Invoice Checker](workflows/invoice-checker.md) |
| Block payment on unverified invoices | [Payment Validation](workflows/payment-validation.md) |
| Purchase Order tracking | [Purchase Orders](workflows/purchase-orders.md) |

### Stock and item workflows

| Feature | Page |
|---|---|
| Item registration with KRA | [Item Registration](workflows/item-registration.md) |
| Stock movement reporting | [Stock Movements](workflows/stock-movements.md) |
| Stock Release Numbers (SAR types) | [Stock Release Numbers](workflows/stock-release-numbers.md) |
| Import items from KRA | [Import Items](workflows/import-items.md) |
| Bill of Materials sync | [BOM Sync](workflows/bom-sync.md) |
| Bulk operations | [Bulk Operations](workflows/bulk-operations.md) |

### Reports

| Report | Page |
|---|---|
| eTIMS X Daily Report | [reports/etims-x-daily-report.md](reports/etims-x-daily-report.md) |
| eTIMS Z Daily Report | [reports/etims-z-daily-report.md](reports/etims-z-daily-report.md) |
| VAT Return Preview | [reports/etims-vat-return-preview.md](reports/etims-vat-return-preview.md) |
| Purchase Reconciliation | [reports/etims-purchase-reconciliation.md](reports/etims-purchase-reconciliation.md) |
| Stock Reconciliation | [reports/etims-stock-reconciliation.md](reports/etims-stock-reconciliation.md) |
| Supplier Compliance | [reports/etims-supplier-compliance.md](reports/etims-supplier-compliance.md) |
| PLU Report | [reports/etims-plu-report.md](reports/etims-plu-report.md) |
| Income/Expense Validation | [reports/etims-income-expense-validation.md](reports/etims-income-expense-validation.md) |
| Payment Reconciliation | [reports/etims-payment-reconciliation.md](reports/etims-payment-reconciliation.md) |

### Administration

| Area | Page |
|---|---|
| Scheduled jobs | [administration/scheduled-jobs.md](administration/scheduled-jobs.md) |
| Error logging | [administration/error-logging.md](administration/error-logging.md) |
| KRA error codes | [administration/error-codes.md](administration/error-codes.md) |
| Device status | [administration/device-status.md](administration/device-status.md) |
| Notifications | [administration/notifications.md](administration/notifications.md) |
| Compliance score | [administration/compliance-score.md](administration/compliance-score.md) |
| Reconciliation | [administration/reconciliation.md](administration/reconciliation.md) |
| Troubleshooting | [administration/troubleshooting.md](administration/troubleshooting.md) |

## Architecture at a glance

The app uses **Frappe document event hooks** (`doc_events` in `hooks.py`) on standard ERPNext DocTypes. It does not override any core DocType class. It adds custom fields through fixtures (`fixtures/custom_field.json`, `custom_fields/*.json`) and through installer code (for example `custom_methods/install_queue_fields.py`, which runs on `after_migrate`).

| ERPNext DocType | Event → handler | What happens |
|---|---|---|
| **Sales Invoice** | `before_validate` → `sales_invoice.enforce_vat_obligation` | If **VAT Obligation** is `Not Registered`, removes VAT-bearing tax rows |
| | `before_save` → `sales_invoice.validate` | Fills eTIMS fields |
| | `before_submit` → `sales_invoice.trnsSalesSaveWrReq` | Builds the sales payload (SAR type `11`, or `03` for returns) and sends it to KRA endpoint `saveTrnsSalesOsdc`, or queues it |
| | `on_update` → `sales_invoice.insert_invoice_number` | Assigns the eTIMS invoice number |
| | `on_submit` → `bin.on_submit`, `sales_invoice.show_etims_queued_message` | Stock master update; queued notice |
| **Purchase Invoice** | `before_save` → `purchase_invoice.validate`; `before_submit` → `purchase_invoice.trnsPurchaseSaveReq`; `on_update` → `insert_invoice_number`; `on_change` → `add_taxes`; `on_submit` → `bin.on_submit` | Purchase submission to KRA and stock master update |
| **Stock Entry** | `before_validate` → `stock.insert_tax_rate_and_amount`; `before_submit` → `stock.update_stock_to_etims`; `on_submit` → `bin_stock_entry.on_submit` | Stock movement to KRA and stock master update |
| **Item** | `before_save` → `item.autofill_tims_info` | Fills eTIMS item fields |
| **Supplier** | `validate` → `supplier.validate` | Supplier eTIMS validation |
| **Payment Entry** | `before_submit` → `payment_entry.validate_payment_for_etims_invoice` | Payment validation against eTIMS verification of the invoice |

Handler details are on the workflow pages and in [Hooks](developer/hooks.md).

Most KRA calls go through `KRAClient.post()` (`utils/kra_client.py`). See [KRA client](developer/kra-client.md):

- **Authentication headers:** `tin`, `bhfId` and `cmcKey`, taken from the active `TIS Device Initialization` for the user's branch. If there is no such device, the call returns an error without contacting KRA.
- **Timeout:** `api_timeout` from eTIMS Settings (default 30 s).
- **Retry:** only on connection errors. With **Enable Retry Logic** on, it makes `max_retry_attempts` attempts (default 3) with `retry_delay` seconds between them (default 2). With it off, it makes one attempt.
- **Circuit breaker:** each connection error or timeout adds 1 to the cache key `etims_circuit_breaker`, with a 300-second expiry. At 5 or more, calls return `eTIMS circuit breaker is open. Too many recent failures. Will auto-reset in 5 minutes.` A `000` or `001` result clears the counter.
- **Result codes:** `000` is success. `001` is an empty result, also treated as success. Any other code is mapped to a message by `utils/error_codes.py`. If `wrnCd` > 0, a **KRA Warning** message is shown.
- **Logging:**
  - Errors are written to Frappe's **Error Log**, titled `KRA API: <endpoint>`.
  - When the caller passes a `reference_doctype`, an **Integration Request** (service `eTIMS`) is also recorded with the result code.
  - Neither goes to the app's `Error Logging` DocType. See [Error Logging](administration/error-logging.md).

A few older code paths, such as [eTIMS Branch User](reference/etims-branch-user.md) registration, call `requests` directly and get none of the above.

When **Enable Background Queue** is on, sales submissions can be placed in `eTIMS Invoice Queue`. The scheduler runs `queue_processor.retry_failed_invoices` every 5 minutes. See [Invoice Queue and Retry](workflows/invoice-queue-and-retry.md).

## Scheduled background tasks

| Frequency | Task |
|---|---|
| Every 5 min | Retry failed queue entries (`retry_failed_invoices`) |
| Every 15 min | Fetch KRA purchase records (`tasks.fetch_purchase_transactions`; its docstring says "Daily", but hooks schedule it on cron `*/15 * * * *`) |
| Daily | Fetch KRA notices; run reconciliation; fetch import items; send VAT filing deadline reminders |
| Weekly | Verify supplier PINs; recalculate supplier compliance scores |
| Monthly | Generate compliance scorecard |

## Supported versions

| Component | Value | Source |
|---|---|---|
| Frappe / ERPNext | v15 and v16 claimed | App `README.md` badges. This documentation was produced on a v16 site |
| Required apps | `frappe`, `erpnext` | `hooks.py` `required_apps` |
| Python | `>=3.10` | `pyproject.toml` |
| Python dependencies | `segno~=1.6.1`, `stripe~=2.56.0` | `pyproject.toml` |
| Publisher | Upande Ltd | `hooks.py` |

`Workspace Sidebar` fixtures are exported only on Frappe v16 or later. `hooks.py` checks `frappe.__version__`.

> **Unverified:** behaviour on Frappe/ERPNext v15. Every screenshot here is from a v16 site.

## Glossary of eTIMS terms

| Term | Definition |
|---|---|
| **eTIMS** | KRA's electronic Tax Invoice Management System. |
| **OSCU/VSCU** | The KRA control-unit types named in the app's messages, for example the eTIMS Settings **Test Connection** button: `OSCU/VSCU is online ...`. Sales are sent to the `saveTrnsSalesOsdc` endpoint. |
| **TIS** | The prefix used in DocType names `TIS Device Initialization` and `TIS Communication Key`. |
| **PIN / `tin`** | KRA taxpayer PIN. Stored in the Company's `tax_id`, copied to `TIS Device Initialization.pin`, and sent as the `tin` header. The wizard expects one letter followed by nine digits. |
| **Branch / `bhfId`** | KRA branch code (for example `00`). Stored as `Tax Branch Office.branch_id`. See [Branches](getting-started/branches.md). |
| **Communication Key / `cmcKey`** | Key returned by KRA `selectInitOsdcInfo` during device initialisation. Stored on `TIS Device Initialization` and copied to `TIS Communication Key`. Sent as a header on every authenticated call. |
| **SAR type (`sarTyCd`)** | Stock adjustment reason code. Defaults in eTIMS Settings: sales `11`, purchase `02`, stock entry `06`. Sales returns use `03`. |
| **Stock Release Number** | Sequential number recorded per stock movement in `eTIMS Stock Release Number`. See [Stock Release Numbers](workflows/stock-release-numbers.md). |
| **Result code (`resultCd`)** | KRA response status. `000` = success, `001` = no data. Other codes are mapped in `utils/error_codes.py`. See [Error Codes](administration/error-codes.md). |
| **Training Mode** | eTIMS Settings flag. Sets `rcptTyCd = "T"` on sales payloads and prints a TRAINING banner on receipts. |
| **VAT Obligation** | eTIMS Settings value. When `Not Registered`, VAT rows are removed from Sales Invoices and the KRA payload is normalised to tax band D. |
| **Invoice Checker** | Purchase-side verification used by payment validation. See [Invoice Checker](workflows/invoice-checker.md). |
| **Reconciliation** | Daily comparison of ERPNext and KRA records, logged to `eTIMS Reconciliation Log`. See [Reconciliation](administration/reconciliation.md). |

## Section index

- [Getting Started](getting-started/README.md) — installation, first-run wizard, settings, roles, environments
- [Workflows](workflows/README.md) — step-by-step business process guides
- [Reference](reference/README.md) — every DocType with field tables, permissions, controller behaviour
- [Reports](reports/README.md) — report descriptions, filters, columns
- [Administration](administration/README.md) — scheduled jobs, errors, troubleshooting
- [Developer](developer/README.md) — architecture, hooks, extending the app
