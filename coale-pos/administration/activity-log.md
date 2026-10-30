---
title: Activity Log
order: 30
---

Coale POS maintains an audit trail of cashier actions by writing records to Frappe's standard `tabActivity Log` table. Every significant action — from opening a session to voiding an item, applying a discount, and completing a payment — generates a row that links back to the relevant document.

## What is recorded

The action type taxonomy is defined in `coale_pos/api/activity_log.py` lines 20–42:

| Action type key | Human label | Trigger |
|---|---|---|
| `invoice_created` | Invoice Created | `create_pos_invoice` in `pos.py` |
| `invoice_submitted` | Invoice Submitted | `doc_events.Sales Invoice.on_submit` → `log_invoice_submit` |
| `invoice_cancelled` | Invoice Cancelled | `doc_events.Sales Invoice.on_cancel` → `log_invoice_cancel` |
| `return_created` | Return Created | Return invoice creation flow |
| `return_approved` | Return Approved | Approval workflow action |
| `return_rejected` | Return Rejected | Approval workflow action |
| `discount_applied` | Discount Applied | Manual discount or coupon applied |
| `discount_approved` | Discount Approved | Manager approves over-threshold discount |
| `discount_rejected` | Discount Rejected | Manager rejects discount request |
| `payment_received` | Payment Received | Payment recorded on a POS invoice |
| `session_opened` | Session Opened | `on_pos_opening_submit` |
| `session_closed` | Session Closed | `on_pos_closing_submit` |
| `item_voided` | Item Voided | Item removed from cart after already logged |
| `price_override` | Price Override | Cashier manually edits a line rate |
| `customer_created` | Customer Created | New customer created from POS |
| `stock_adjusted` | Stock Adjusted | Stock entry submitted from POS stock screen |
| `negative_stock_approved` | Negative Stock Approved | Manager approves a below-zero sale |
| `offline_sync` | Offline Sync | Offline invoices synchronised by `sync_offline_invoices` |
| `coupon_applied` | Coupon Applied | Coupon validated and applied to cart |
| `loyalty_redeemed` | Loyalty Points Redeemed | Loyalty redemption recorded |
| `session_initialized` | Session Initialized | POS session bootstrap completed |

## How logs are written

### Server-side hooks (automatic)

Two `doc_events` hooks write to the log automatically on document submit/cancel without requiring the frontend to call anything:

- `coale_pos.api.activity_log.log_invoice_submit` — called on `Sales Invoice.on_submit`. Writes an `invoice_submitted` row with details including `grand_total`, payment breakdown, and POS profile.
- `coale_pos.api.activity_log.log_invoice_cancel` — called on `Sales Invoice.on_cancel`. Writes an `invoice_cancelled` row.

Both call the internal `_log_pos_activity()` function, which bypasses the public permission gate (no permission check needed since the hook is triggered by an already-authorized document operation).

### Client-side calls (frontend)

The Vue app calls `coale_pos.api.activity_log.log_pos_activity` (whitelisted) for actions that occur purely in the frontend: discounts applied, items voided, coupon applied, loyalty redeemed, etc.

The permission check in the whitelisted function gates on `frappe.has_permission(reference_doctype, "read", doc=reference_name)` for standard DocTypes, or on `require_pos_access` for POS session DocTypes. This prevents a POS user from writing audit entries against documents they cannot read.

### Offline sync

When the device has been offline, the app queues activity logs locally and flushes them on reconnect via `coale_pos.api.activity_log.sync_offline_activity_logs` (whitelisted). The server deduplicates by `offline_id` to avoid double-writing on retry.

## Retention

The daily scheduler task `cleanup_old_activity_logs(days_old=90)` deletes rows older than 90 days for the following `reference_doctype` values: `Sales Invoice`, `POS Opening Entry`, `POS Closing Entry`. Logs for other reference doctypes are not cleaned.

Source: `coale_pos/tasks.py` lines 71–91.

## Where to view the log

### Desk (managers)

The `get_pos_activity_log` API endpoint is restricted to **System Manager** and **POS Manager** roles (`frappe.only_for(["System Manager", "POS Manager"])`).

To view logs in Desk:

1. Go to **Desk → Activity Log**.
2. Filter by:
   - `reference_doctype` = `Sales Invoice` (or `POS Opening Entry`) to see POS actions.
   - `user` to filter by cashier.
   - `creation` date range.

The `subject` column in Activity Log shows the action type label. The `content` column contains a JSON blob with detail fields (amount, discount, payment mode, etc.).

### Via API (for custom dashboards)

```
POST /api/method/coale_pos.api.activity_log.get_pos_activity_log
```

Parameters:

| Parameter | Type | Default | Description |
|---|---|---|---|
| `filters` | dict | `{}` | Keys: `user`, `from_date`, `to_date`, `action`, `reference_doctype`, `pos_profile`, `session_id` |
| `limit` | int | 100 | Max rows returned |
| `offset` | int | 0 | Pagination offset |
| `order_by` | str | `creation desc` | Allowed values: `creation desc/asc`, `modified desc/asc`, `name desc/asc` |

Returns `{"logs": [...], "total": int}`.

### Per-user summary

```
POST /api/method/coale_pos.api.activity_log.get_user_activity_summary
```

Returns a summary per cashier: invoice count, total sales, session count, etc. Restricted to System Manager and POS Manager.

## Whitelisted endpoints in this module

Source: `coale_pos/api/activity_log.py`.

| Function | Line | Permission | Description |
|---|---|---|---|
| `log_pos_activity` | 46 | Authenticated; reads reference doc | Write one activity log entry |
| `get_pos_activity_log` | 169 | System Manager or POS Manager | Fetch log with filters and pagination |
| `get_user_activity_summary` | 283 | System Manager or POS Manager | Per-cashier summary |
| `log_session_activity` | 445 | Authenticated | Log a session-level action |
| `get_action_types` | 499 | Authenticated | Return the `ACTION_TYPES` dict |
| `sync_offline_activity_logs` | 517 | Authenticated | Flush queued offline log entries |
