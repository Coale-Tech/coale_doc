---
title: Hooks and configuration
order: 20
---

Everything Hoteli plugs into Frappe and ERPNext is declared in `hoteli/hooks.py`. This page lists each hook, what it points to and why, so that you can predict side effects before changing an ERPNext document or upgrading the app.

## App identity

| Hook | Value |
|---|---|
| `app_name` | `hoteli` |
| `app_title` | `hoteli` |
| `app_publisher` | Coale Tech |
| `app_description` | Hotel Management System |
| `app_license` | `mit` |
| `required_apps` | `erpnext`, `hrms`, `tax_integration` |

`required_apps` makes `bench install-app hoteli` fail if one of the three is missing from the site.

## Install hook

`after_install` runs `hoteli.hoteli.setup.install.after_install`. It creates the roles *Restaurant Manager*, *Restaurant Staff*, *Kitchen Staff*, *Restaurant Cashier*, *Housekeeping* and *Housekeeping Supervisor* when absent, adds an *Is Housekeeping Item* checkbox (`is_housekeeping_item`) to Item, and creates the *Can Request Item* role. If it fails it writes an Error Log entry titled `Hoteli installation failed` and re-raises.

## Desk client scripts

| Hook | DocType | File |
|---|---|---|
| `doctype_js` | Payment Entry | `public/js/payment_entry.js` |
| `doctype_js` | Payment Reconciliation | `public/js/payment_reconciliation.js` |
| `doctype_js` | Sales Invoice | `public/js/sales_invoice.js` |
| `doctype_js` | Stock Entry | `public/js/stock_entry.js` |
| `doctype_list_js` | Sales Invoice | `public/js/sales_invoice_list.js` |
| `doctype_list_js` | Stock Entry | `public/js/stock_entry_list.js` |

## Fixtures

`fixtures` exports, with `bench export-fixtures`, the records that belong to the app:

| DocType | Filter |
|---|---|
| DocType | name is `POS Profile Kitchen Section` |
| Custom Field | module is `hoteli` |
| Property Setter | module is `hoteli` |
| Print Format | module is `hoteli` |
| Salary Component | name is `Staff Account Deduction` |

The exported files are in `hoteli/fixtures/`. They are imported on every migration, so a custom field edited on a site is overwritten by the file unless it is exported again.

## Jinja

`jinja.methods` is `hoteli.hoteli.utils.jinja_methods`. Print formats can call `get_kitchen_orders_data`, `get_breakfast_stock_data`, `get_purchases_stock_data`, `get_shift_detail` and `get_restaurant_session_detail`.

## Permissions

| Hook | DocType | Function |
|---|---|---|
| `permission_query_conditions` | Housekeeping Task | `housekeeping_task.get_permission_query_conditions` |
| `permission_query_conditions` | Hotel Reservation | `hotel_reservation.get_permission_query_conditions` |
| `has_permission` | Housekeeping Task | `housekeeping_task.has_permission` |
| `has_permission` | Hotel Reservation | `hotel_reservation.has_permission` |

These add record-level rules on top of role permissions; they are described in [Roles and permissions](../getting-started/roles-and-permissions.md#record-level-restrictions).

## Controller overrides

`override_doctype_class` replaces the controller class of ERPNext DocTypes:

| DocType | Class | Adds |
|---|---|---|
| Sales Invoice | `overrides.sales_invoice.RestaurantSalesInvoice` | Restaurant order validation, kitchen sections, table status, day multiplier for hotel room items, valuation handling. |
| POS Profile | `overrides.pos_profile.RestaurantPOSProfile` | Restaurant settings validation and defaults; `get_waiter_list`. |
| POS Opening Entry | `overrides.pos_opening_entry.HoteliPOSOpeningEntry` | Validation, period start, session cache (24 hours), real-time `pos_session_started`. |
| POS Closing Entry | `overrides.pos_closing_entry.HoteliPOSClosingEntry` | Validation, GL entries for cash variances, session cleanup and notification. |
| Payment Entry | `overrides.payment_entry.PaymentEntry` | Staff Account Transaction as a reference type for Employee parties. |
| Payment Reconciliation | `overrides.payment_reconciliation.PaymentReconciliation` | Staff variant: receipts against Staff Account Transactions. |

`override_whitelisted_methods` replaces `frappe.utils.print_format.print_by_server` with `hoteli.hoteli.api.print_format.print_by_server` (raw ESC/POS printing).

## Document events

| DocType | Event | Handler |
|---|---|---|
| Item | validate | `events.item.validate_restaurant_item` |
| Sales Invoice | before_insert | `doc_events.sales_invoice.handle_invoice_missing_valuation_rates` |
| Sales Invoice | after_insert | `events.sales_invoice.create_kitchen_order_status` |
| Sales Invoice | before_submit | `events.sales_invoice.validate_merged_invoice` |
| Sales Invoice | on_submit | `events.sales_invoice.update_kitchen_order_status_on_submit` |
| Sales Invoice | on_cancel | `events.sales_invoice.cancel_kitchen_order_status`, `events.sales_invoice.handle_advance_payment_cleanup` |
| POS Opening Entry | validate | `doc_events.pos_opening_entry.validate_previous_session`, `validate_opening_balances`, `calculate_total_opening_amount` |
| POS Opening Entry | before_submit | `doc_events.pos_opening_entry.set_opening_time` |
| POS Opening Entry | on_submit | `doc_events.pos_opening_entry.create_session_cache` |
| POS Opening Entry | on_cancel | `doc_events.pos_opening_entry.handle_cancel` |
| POS Closing Entry | validate | `doc_events.pos_closing_entry.validate_restaurant_fields`, `calculate_session_duration`, `check_variance_limits` |
| POS Closing Entry | on_submit | `doc_events.pos_closing_entry.clear_session_cache`, `notify_restaurant_management` |
| POS Closing Entry | on_update, on_trash | `api.front_desk_shift.invalidate_shift_report_cache` |
| Stock Entry | before_insert | `doc_events.sales_invoice.handle_stock_entry_missing_valuation_rates` |
| Stock Entry | before_submit | `doc_events.stock_entry.normalize_valuation_rates` |
| Stock Entry | on_submit | `doc_events.stock_entry.on_stock_entry_submit` (prints Material Transfer and Material Issue entries) |
| Material Request | on_submit | `doc_events.material_request.on_material_request_submit` (prints to the main store printer) |
| Kitchen Order Status | on_update | `events.sales_invoice.handle_kitchen_order_status_update` |

Module paths are relative to `hoteli.hoteli`. The Hotel Reservation rules (availability, pricing, check-in and check-out) are in the DocType controller, not in `doc_events`.

## Scheduler

| Frequency | Function |
|---|---|
| Cron `0 23 * * *` | `tasks.daily_report.generate_nightly_report` |
| Cron `0 4 * * *` | `tasks.daily_report.send_daily_report_email` |
| Hourly | `tasks.housekeeping.create_daily_housekeeping_tasks` |
| Hourly | `tasks.housekeeping.update_public_area_statuses` |
| Hourly | `api.front_desk_shift.cleanup_orphaned_preview_drafts` |
| Hourly | `tasks.daily_stay_extension.check_and_run_auto_extension` |
| Daily | `tasks.housekeeping.send_verification_reminders` |
| Daily | `api.inventory_api.run_scheduled_stock_take` |

What each job does is in [Scheduled jobs](../administration/scheduled-jobs.md).

## Website routes

| From | To |
|---|---|
| `/Hotel/<path:app_path>` | the `Hotel` page (the web app) |
| `/Hoteli/<path:app_path>` | a page named `Hoteli`; this release ships no such page, so use `/Hotel` |

## Patches

`patches.txt` has no pre-model-sync patches. These run after the schema sync, in order:

| Patch | What it does |
|---|---|
| `add_restaurant_pos_indexes` | Adds database indexes that speed up restaurant POS queries. |
| `v15_0.migrate_pos_to_standard_with_custom_fields` | Converts the former custom POS Opening and POS Closing doctypes to ERPNext's standard doctypes with custom fields, migrating the data. |
| `v1_0.fix_invalid_custom_field_references` | Repoints custom fields that referred to the non-existent DocType *Restaurant Order* to *Kitchen Order Ticket*. |
| `v1_0.cleanup_deprecated_custom_field_files` | Removes the old custom field setup scripts in favour of fixtures. |
| `v1_0.migrate_room_type_rates` | Copies a Room Type's legacy base rate to its *room only* rate when that has no value; never touches rates that are already set. |
| `v1_0.setup_housekeeping_extras` | Installs the housekeeping roles and the `is_housekeeping_item` custom field on existing sites. |
| `v1_0.setup_can_request_item_role` | Installs the *Can Request Item* role. |
| `v1_0.consolidate_invoice_custom_fields` | Replaces duplicate or unused Sales Invoice and Sales Invoice Item custom fields with the canonical ones and regroups the restaurant block. |
| `v1_0.remove_disabled_print_format_backups` | Deletes three disabled Sales Invoice print format backups; enabled formats are never touched. |
| `v1_0.set_petty_cash_replenishment_threshold` | Seeds Hotel Settings *petty_cash_replenishment_threshold* (previously fixed at 5000) once, without overwriting an existing value. |
| `v1_0.delete_room_reservation_doctype` | Deletes the unused Room Reservation DocType; Hotel Reservation is the only reservation model. |

## Related pages

- [Architecture](architecture.md)
- [Extending Hoteli](extending.md)
- [Custom fields](../reference/custom-fields.md)
