---
title: eTIMS Settings
order: 320
---

# eTIMS Settings

`eTIMS Settings` is the app's site-wide configuration. It is a Single DocType: there is one record, named `eTIMS Settings`, opened at `/app/etims-settings` or from **eTIMS Settings** in the eTIMS workspace sidebar. `after_install` creates it on install. For a task-oriented walkthrough, see [eTIMS Settings (Getting Started)](../getting-started/etims-settings.md).

![eTIMS Settings, upper part: General Settings, Role Based Access Control, API Settings](../images/etims-settings-01-form.png)

![eTIMS Settings, middle part: Retry Settings, Search Settings, Error Handling, Purchase Compliance Settings (2026)](../images/etims-settings-02-form-lower.png)

![eTIMS Settings, lower part: Invoice Queue Settings with the queue status panel, Training Mode, VAT Obligation](../images/etims-settings-03-form-queue-training.png)

## DocType properties

| Property | Value |
|---|---|
| Module | Kenya Etims Compliance |
| Single | Yes |
| Submittable | No |
| Track Changes | Yes |

## Fields

The **Used by** column lists the code that reads each field. "Not read" means no code in the app reads the field apart from `validate()`, so changing it has no effect.

### General Settings

| Label | Fieldname | Type | Default | Used by |
|---|---|---|---|---|
| Default SAR Type - Sales | `default_sar_type_sales` | Select `11` `02` `03` `04` `06` `12` `13` | `11` | `get_sar_type_for_doctype("Sales Invoice")`. Also the fallback `sarTyCd` in `eTIMS.stockReleaseNoSaveReq` and `custom_methods/stock_release.py` |
| Default SAR Type - Purchase | `default_sar_type_purchase` | Select (same options) | `02` | `get_sar_type_for_doctype("Purchase Invoice")` |
| Default SAR Type - Stock Entry | `default_sar_type_stock_entry` | Select (same options) | `06` | `get_sar_type_for_doctype("Stock Entry")` |
| Enable Auto Sync | `enable_auto_sync` | Check | 1 | `eTIMS Stock Release Number.on_submit`: when off, submitting a Stock Release Number does not send it to KRA |

The field description gives the code meanings: 11 = Sales, 02 = Purchase, 03 = Sales Return, 04 = Stock Transfer In, 06 = Material Receipt, 12 = Purchase Return, 13 = Inter-Branch Transfer Out. `get_sar_type_for_doctype` is used only by Stock Release Number, when the record has no `sar_type` of its own. See [Stock Release Numbers](../workflows/stock-release-numbers.md).

### Role Based Access Control

| Label | Fieldname | Type | Default | Used by |
|---|---|---|---|---|
| Enable RBAC | `enable_rbac` | Check | 1 | `is_rbac_enabled()`, called only by `eTIMS Stock Release Number` (`validate` runs the branch check; `on_submit` runs the sync-permission check) |
| Enforce Branch Isolation | `enforce_branch_isolation` | Check | 1 | Not read. `is_branch_isolation_enforced()` exists but has no callers |
| Allow Cross-Branch Operations | `allow_cross_branch_operations` | Check | 0 | Not read. `is_cross_branch_allowed()` exists but has no callers |

### API Settings

| Label | Fieldname | Type | Default | Used by |
|---|---|---|---|---|
| API Timeout (seconds) | `api_timeout` | Int | 30 | `KRAClient.post()`: `timeout` of each `requests.post` |
| Production API URL | `production_api_url` | Data | `https://etims-api.kra.go.ke/etims-api/` | `get_api_url("Production")` |
| Sandbox API URL | `sandbox_api_url` | Data | `https://etims-api-sbx.kra.go.ke/etims-api/` | `get_api_url(<anything else>)` |

A blank URL falls back to the default. The endpoint name is appended directly, so keep the trailing `/`. See [Sandbox and Production](../getting-started/sandbox-and-production.md).

### Retry Settings

| Label | Fieldname | Type | Default | Used by |
|---|---|---|---|---|
| Enable Retry Logic | `enable_retry_logic` | Check | 1 | `KRAClient.post()`: when off, one attempt only |
| Max Retry Attempts | `max_retry_attempts` | Int | 3 | `KRAClient.post()` attempt count. Also copied into each new `eTIMS Invoice Queue` entry's `max_retries` |
| Retry Delay (seconds) | `retry_delay` | Int | 2 | `KRAClient.post()`: sleep between attempts |

`KRAClient` retries **only on `requests.ConnectionError`**. A timeout, an invalid JSON body, an empty body or a KRA error code returns at once without retry.

### Search Settings

| Label | Fieldname | Type | Default | Used by |
|---|---|---|---|---|
| Default Search Limit | `default_search_limit` | Int | 100 | Not read (only `validate()`) |
| Max Search Limit | `max_search_limit` | Int | 1000 | Not read (only `validate()`) |

### Error Handling

| Label | Fieldname | Type | Default | Used by |
|---|---|---|---|---|
| Enable Error Logging | `enable_error_logging` | Check | 1 | Only `log_permission_check()` in `utils/permissions.py`. API errors are written to Error Log whatever this setting is |
| Enable Permission Logging | `enable_permission_logging` | Check | 1 | Not read. `is_permission_logging_enabled()` has no callers |
| Error Notification Email | `error_notification_email` | Data (Email) | none | Not read. No email is sent |

The field description of **Enable Error Logging** says "Log API errors to Error Logging doctype". The code does not do that: `KRAClient` uses `frappe.log_error` (Error Log) and Integration Request. See [Error logging](../administration/error-logging.md).

### Purchase Compliance Settings (2026)

| Label | Fieldname | Type | Default | Used by |
|---|---|---|---|---|
| Enforce Invoice Verification | `enforce_invoice_verification` | Check | 1 | `payment_entry.validate_payment_for_etims_invoice` (Payment Entry `before_submit`) |
| Auto-Verify Invoices | `auto_verify_invoices` | Check | 0 | Read only by `purchase_invoice.auto_verify_invoice()`, which is **not registered in `hooks.py`** (its docstring says to add it). The setting therefore has no effect |
| Allow Payment Without Verification | `allow_payment_unverified` | Check | 0 | `validate_payment_for_etims_invoice`: warn instead of block |

With enforcement on, submitting a Payment Entry that references a Purchase Invoice with `custom_invoice_verified = 0` throws "Cannot make payment for unverified invoices." and lists them, unless **Allow Payment Without Verification** is on, in which case it shows an orange warning and logs the override. See [Payment validation](../workflows/payment-validation.md) and [Invoice checker](../workflows/invoice-checker.md).

### Invoice Queue Settings

| Label | Fieldname | Type | Default | Used by |
|---|---|---|---|---|
| Enable Background Queue | `enable_queue` | Check | 1 | `sales_invoice.py`, `purchase_invoice.py`, `stock.py`, `queue_processor.is_queue_enabled()`: on = create an `eTIMS Invoice Queue` entry and send in a background job; off = send during submit |
| Queue Max Retries | `queue_max_retries` | Int | 10 | Not read. Queue entries take `max_retries` from **Max Retry Attempts** (fallback 3) |
| Queue Retry Interval (minutes) | `queue_retry_interval` | Int | 5 | Not read. The retry job runs on the fixed cron `*/5 * * * *` in `hooks.py` |

Below **Queue Retry Interval** the form script draws an **Invoice Queue Status** panel with the count of `eTIMS Invoice Queue` entries per status (Queued, Processing, Sent, Failed, Cancelled), a total, and a **View Queue List** link. The counts come from `queue_processor.get_queue_status`, which needs read permission on eTIMS Invoice Queue. See [Invoice queue and retry](../workflows/invoice-queue-and-retry.md).

### Training Mode (Spec 4.1.3)

| Label | Fieldname | Type | Default | Used by |
|---|---|---|---|---|
| Training Mode | `training_mode` | Check | 0 | `sales_invoice.py`: sets `rcptTyCd = "T"` in the sales payload. `receipt_labels.py`: training receipt label |
| Wait for eTIMS before printing receipt | `wait_for_etims_before_print` | Check | 1 | Not read in this app. Returned by `get_etims_settings()` for the CoaleTech POS app |
| eTIMS print wait (seconds) | `etims_print_wait_seconds` | Int | 6 | As above. Shown only when the previous field is ticked |

The app's test `test_etims_wait_before_print.py` expects `coale_pos.api.pos.get_pos_profile_details` to pass these two values to the POS. `coale_pos` is not installed on the bench used for these docs.

> **Unverified:** POS behaviour of the two print-wait settings.

### VAT Obligation

| Label | Fieldname | Type | Default | Used by |
|---|---|---|---|---|
| VAT Obligation | `vat_obligation` | Select `Registered` / `Not Registered` | `Registered` | `sales_invoice.py`: when `Not Registered`, VAT-rated lines on eTIMS-bound sales invoices are converted to Non-VAT (band D) before sending |

Only the exact value `Not Registered` changes behaviour. A blank value acts like `Registered`.

## Defaults applied in code

`get_etims_settings()` (whitelisted) returns every field of the record laid over these defaults. A field whose stored value is `None` gets the default:

`default_sar_type_sales` "11", `default_sar_type_purchase` "02", `default_sar_type_stock_entry` "06", `api_timeout` 30, `production_api_url` and `sandbox_api_url` (as above), `enable_retry_logic` 1, `max_retry_attempts` 3, `retry_delay` 2, `default_search_limit` 100, `max_search_limit` 1000, `enable_error_logging` 1, `enable_auto_sync` 1, `enable_queue` 1, `queue_max_retries` 10, `queue_retry_interval` 5, `wait_for_etims_before_print` 1, `etims_print_wait_seconds` 6, `vat_obligation` "Registered".

A stored `0` is not `None`, so it is kept. On the documentation site, for example, **Queue Max Retries** and **Queue Retry Interval** are stored as 0, as the third screenshot shows. If the record cannot be loaded, the function logs **eTIMS: Settings load failed** and returns the defaults.

## Permissions

| Role | Read | Write | Create | Delete | Print | Email | Share |
|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| eTIMS Administrator | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| eTIMS Auditor | Yes | No | No | No | Yes | No | No |

`get_etims_settings()` is whitelisted and does no permission check of its own, so any logged-in user can call it and read all values (no secret is stored here).

## Controller behaviour (`validate`)

| Condition | Result |
|---|---|
| `api_timeout` set and < 1 | Throws "API Timeout must be at least 1 second" |
| `api_timeout` > 300 | Message "Warning: API timeout exceeds 5 minutes. This may cause issues."; the save goes through |
| Retry on and `max_retry_attempts` set and < 1 | Throws "Max Retry Attempts must be at least 1" |
| Retry on and `max_retry_attempts` > 10 | Message "Warning: High retry count may cause delays." |
| Retry on and `retry_delay` < 0 | Throws "Retry Delay cannot be negative" |
| Both search limits set and default > max | Throws "Default Search Limit cannot exceed Max Search Limit" |

Because each check starts with "if the value is set", a value of 0 skips it. An `api_timeout` of 0 is saved, and then `KRAClient` passes `timeout=0` to `requests`.

## Form buttons (eTIMS Actions)

![eTIMS Actions menu](../images/etims-settings-04-actions-menu.png)

| Button | What it does |
|---|---|
| **Run Setup Wizard** | Opens `/app/etims-setup-wizard`. See [Setup Wizard](../getting-started/setup-wizard.md) |
| **View Dashboard** | Calls `custom_methods.dashboard.get_dashboard_data` (database counts only, no KRA call) and shows the **eTIMS Dashboard** dialog |
| **Test Connection** | Calls `custom_methods.device_status.check_connection`. With no active device for the user's branch it returns "No active TIS Device Initialization found for this branch". Otherwise `KRAClient.check_status()` calls KRA `selectOrgUsrInfo` and the dialog shows "OSCU/VSCU is online. Response time: {0}ms" (green) or "OSCU/VSCU is unreachable: {0}" (red) |
| **Bulk Retry Failed** | After confirmation, `queue_processor.bulk_retry_failed` (needs write on eTIMS Invoice Queue) re-enqueues every `Failed` queue entry whose `retry_count` is below its `max_retries`, and shows "{0} entries re-queued for processing" |

![eTIMS Dashboard dialog opened from View Dashboard](../images/etims-settings-05-dashboard.png)

The dashboard cards are: Sales Transmitted, Sales Pending, Sales Success Rate, Queue Failed, Purchases Matched, Purchases Unmatched, Input VAT at Risk, Suppliers Verified, Compliance Score, Days to Deadline (to the 20th of next month), Queue Pending and Errors This Month, plus a Supplier Verification bar. Counts are for the current month.

> **Unverified:** not exercised (production device). **Test Connection** and **Bulk Retry Failed** call KRA and were not clicked; their behaviour is taken from the code.

## Circuit breaker (KRAClient)

Not configurable here, but it applies to every call that uses these settings:

- Each `ConnectionError` attempt and each `Timeout` adds 1 to the cache key `etims_circuit_breaker`, and resets its expiry to 300 seconds.
- While the counter is 5 or more, `KRAClient.post()` returns "eTIMS circuit breaker is open. Too many recent failures. Will auto-reset in 5 minutes." without calling KRA.
- A KRA response with result code `000` or `001` deletes the key.

With the default 3 attempts, two unreachable calls within 5 minutes are enough to open it.

## Helper functions (`etims_settings.py`)

| Function | Returns | Callers |
|---|---|---|
| `get_etims_settings()` | Dict of all values over the defaults | KRAClient, sales/purchase/stock code, payment entry, queue |
| `get_api_timeout()` | `api_timeout` | Tests only |
| `get_sar_type_for_doctype(doctype)` | SAR type for Sales Invoice / Purchase Invoice / Stock Entry, otherwise "11" | eTIMS Stock Release Number |
| `get_retry_settings()` | `{"enabled", "max_attempts", "delay"}` | Tests only |
| `get_api_url(api_mode)` | Production URL when `api_mode == "Production"`, otherwise Sandbox URL | KRAClient, eTIMS utils |
| `is_rbac_enabled()` | `enable_rbac` | eTIMS Stock Release Number |
| `is_branch_isolation_enforced()`, `is_cross_branch_allowed()`, `is_permission_logging_enabled()` | The field value | No callers |

## Related pages

- [eTIMS Settings (Getting Started)](../getting-started/etims-settings.md)
- [Sandbox and Production](../getting-started/sandbox-and-production.md)
- [Roles and Permissions](../getting-started/roles-and-permissions.md)
- [Invoice queue and retry](../workflows/invoice-queue-and-retry.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
