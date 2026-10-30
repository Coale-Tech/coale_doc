---
title: API — Inventory
order: 54
---

Stock management, offline sync, cache management, purchase pricing, and store management. Source files: `stock_entry.py`, `offline_sync.py`, `cache.py`, `purchase_pricing.py`, `store_management.py`.

## stock_entry.py

POS-driven stock adjustments (receive, transfer, write-off) without leaving the cashier screen.

### `get_stock_entry_form_data`
`coale_pos.api.stock_entry.get_stock_entry_form_data(pos_profile) → dict`

Returns the warehouses, stock entry types, and cost centres applicable to the POS Profile — used to populate the stock entry form.

### `search_stock_items`
`coale_pos.api.stock_entry.search_stock_items(search_term, warehouse, limit) → list`

Searches items by name/code for the stock entry screen, returning current bin quantities.

### `get_stock_entries`
`coale_pos.api.stock_entry.get_stock_entries(warehouse, from_date, to_date, limit) → list`

Returns recent Stock Entry documents for the warehouse (for the history view).

### `create_stock_entry`
`coale_pos.api.stock_entry.create_stock_entry(entry_type, items, source_warehouse, target_warehouse, pos_profile, remarks) → dict`

Creates and optionally submits a Stock Entry. Requires `can_manage_inventory`.  
`entry_type`: `Material Receipt`, `Material Transfer`, `Material Issue`, `Stock Reconciliation`.

### `apply_stock_entry_action`
`coale_pos.api.stock_entry.apply_stock_entry_action(entry_name, action) → dict`

Submit or cancel a draft Stock Entry. `action`: `submit` or `cancel`. Requires `can_manage_inventory`.

---

## offline_sync.py

The sync protocol is described in detail in [Offline Architecture](offline-architecture.md). Below is a reference of the 13 whitelisted endpoints.

### `sync_offline_invoices`
`coale_pos.api.offline_sync.sync_offline_invoices(invoices) → dict`

Batch-creates Sales Invoices from a JSON array of offline sale payloads. Each entry must have an `offline_id` for idempotency. Creates `Offline Sync Log` rows for each result.

Permission: Sales Invoice create + `can_process_payment`.

Returns: `{"success": true, "synced": int, "failed": int, "total": int, "results": [...]}`.

### `validate_pending_stock`
`coale_pos.api.offline_sync.validate_pending_stock(pending_sales, warehouse) → dict`

Pre-sync stock check: returns which offline sales would result in negative stock, and which can proceed immediately.

### `approve_negative_stock_sale`
`coale_pos.api.offline_sync.approve_negative_stock_sale(offline_id, warehouse) → dict`

Manager approval for a single negative-stock offline sale. Requires POS Manager.

### `approve_offline_sale_with_negative_stock`
`coale_pos.api.offline_sync.approve_offline_sale_with_negative_stock(offline_ids, warehouse) → dict`

Batch approval for multiple negative-stock offline sales.

### `get_pending_approvals`
`coale_pos.api.offline_sync.get_pending_approvals(pos_profile) → dict`

Returns offline sales that require manager approval before sync.

### `get_sync_status`
`coale_pos.api.offline_sync.get_sync_status(pos_profile) → dict`

Returns counts of Pending, Synced, Failed, and Pending Approval `Offline Sync Log` rows for the profile.

### `retry_failed_sync`
`coale_pos.api.offline_sync.retry_failed_sync(offline_ids) → dict`

Resets `sync_attempts` to 0 for the given `offline_id` values so the hourly task will retry them.

### `log_tax_discrepancy`
`coale_pos.api.offline_sync.log_tax_discrepancy(offline_id, offline_tax, server_tax, invoice_name) → dict`

Records a tax calculation mismatch between the offline estimate and the server-calculated tax. Creates an `Error Log` row for review.

### `get_items_for_offline`
`coale_pos.api.offline_sync.get_items_for_offline(pos_profile, modified_after) → dict`

Returns the item catalogue (items + prices + stock) for the IndexedDB cache. If `modified_after` is provided, returns only items modified since that timestamp (delta sync).

### `get_customers_for_offline`
`coale_pos.api.offline_sync.get_customers_for_offline(modified_after) → dict`

Returns all customer records for the IndexedDB cache (with delta sync support).

### `sync_offline_sessions`
`coale_pos.api.offline_sync.sync_offline_sessions(sessions) → dict`

Creates `POS Opening Entry` documents on the server from offline session data.

### `batch_sync_sessions`
`coale_pos.api.offline_sync.batch_sync_sessions(sessions) → dict`

Batch version of `sync_offline_sessions` with per-session result reporting.

### `get_session_sync_status`
`coale_pos.api.offline_sync.get_session_sync_status(session_id) → dict`

Returns whether an offline session has been successfully synced to the server.

### `retry_failed_session_sync`
`coale_pos.api.offline_sync.retry_failed_session_sync(session_ids) → dict`

Retries failed session sync entries.

---

## cache.py

Redis-backed cache layer for the POS item catalogue, pricing rules, customers, and settings.

Cache TTLs (from `cache.py` constants):
- Items: 3600 s (1 hour)
- Pricing rules: 1800 s (30 minutes)
- Customers: 3600 s
- Settings: 3600 s

Cache keys follow the pattern `pos_items:<pos_profile>`, `pos_pricing:<company>`, `pos_customers:`, `pos_settings:`.

### `get_cached_items`
`coale_pos.api.cache.get_cached_items(pos_profile, force_refresh) → dict`

Returns items from cache or fetches fresh. `force_refresh=True` bypasses the cache.

Permission: Item read.

### `get_cached_pricing_rules`
`coale_pos.api.cache.get_cached_pricing_rules(force_refresh, company) → dict`

Returns pricing rules from cache. Permission: Pricing Rule read.

### `get_cached_customers`
`coale_pos.api.cache.get_cached_customers(force_refresh) → dict`

Returns customers from cache. Permission: Customer read.

### `get_cached_pos_settings`
`coale_pos.api.cache.get_cached_pos_settings(force_refresh) → dict`

Returns `Coale POS Settings` from cache.

### `invalidate_pos_cache`
`coale_pos.api.cache.invalidate_pos_cache(cache_type) → dict`

Explicitly invalidates one or all cache keys. `cache_type`: `items`, `pricing`, `customers`, `settings`, or `all`. Requires System Manager or POS Manager.

### `get_cache_stats`
`coale_pos.api.cache.get_cache_stats() → dict`

Returns hit/miss counts and memory usage for POS cache keys. Requires System Manager or POS Manager.

---

## purchase_pricing.py

Links Purchase Receipts to the Global Item Pricing workflow.

### `get_pricing_draft_for_receipt`
`coale_pos.api.purchase_pricing.get_pricing_draft_for_receipt(receipt_name) → dict`

Returns or creates a `Global Item Pricing` draft pre-populated with items and buying prices from the Purchase Receipt. Called by the Desk client script on the Purchase Receipt form.

(The `on_purchase_receipt_submit` and `on_landed_cost_voucher_change` functions are document-event handlers, not whitelisted — called via `doc_events` in `hooks.py`.)

---

## store_management.py

Multi-store queries (a "store" corresponds to a `POS Store` DocType record or is inferred from the POS Profile).

### `get_stores`
`coale_pos.api.store_management.get_stores() → list`

Returns all `POS Store` records the current user has access to.

### `get_store_details`
`coale_pos.api.store_management.get_store_details(store_name) → dict`

Returns a single store's configuration: warehouse, default POS Profile, address.

### `get_store_summary`
`coale_pos.api.store_management.get_store_summary(store_name, from_date, to_date) → dict`

Returns today's or period sales summary for the store.

### `get_store_stock_summary`
`coale_pos.api.store_management.get_store_stock_summary(store_name, item_groups) → list`

Returns bin quantities for all items in the store's warehouse, optionally filtered by item group.

### `switch_store`
`coale_pos.api.store_management.switch_store(store_name) → dict`

Switches the current user's active store context. Used for multi-store cashiers.
