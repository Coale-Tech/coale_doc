---
title: Offline Architecture
order: 40
---

Coale POS is designed to continue accepting sales when the network to the Frappe server is unavailable. This page describes the service worker, the IndexedDB schema, the sync protocol, and the conflict-resolution rules.

## Service worker

Source: `frontend/src/sw.js`.

`frontend/src/sw.js`, compiled by `vite-plugin-pwa` with the `injectManifest`
strategy. The compiled SW is deployed at `coale_pos/www/coale-pos-sw.js` (served
at `/coale-pos-sw.js`). It is served from outside `/coale-pos/` because the
`/coale-pos/<path>` route rule renders the SPA page for every path under it. The
registration in `main.js` passes `{ scope: '/coale-pos/' }`; a scope narrower than
the script directory needs no `Service-Worker-Allowed` header. Precache URLs are
prefixed with `/assets/coale_pos/frontend/` at build time (`modifyURLPrefix` in
`vite.config.js`). Frappe caches served `www` files, so run
`bench clear-website-cache` after deploying a new build.

Caching strategies:

| Route / resource type | Workbox strategy | Cache name | TTL |
|---|---|---|---|
| SPA navigation (HTML) | `NetworkFirst` (3 s timeout) | `navigations` | — |
| Coale POS API calls (`/api/method/coale_pos.api*`) | `NetworkFirst` (5 s timeout) | `api-cache` | 24 h, 100 entries |
| Images | `CacheFirst` | `images` | 30 days, 100 entries |
| Fonts | `CacheFirst` | `fonts` | 365 days, 20 entries |
| CSS and JS | `StaleWhileRevalidate` | `static-resources` | — |

Precached assets (all JS/CSS output of the Vite build) are registered via
`precacheAndRoute(self.__WB_MANIFEST)`. The `cleanupOutdatedCaches()` call removes
cache entries from previous build versions, so stale assets are evicted
automatically after an upgrade.

The SW listens for a `SKIP_WAITING` message (sent by the main thread on update) to
activate a new SW immediately without waiting for the old one to release all clients.
API calls (`/api/`) are never matched by navigation or static-asset routes, so the
IndexedDB offline layer remains the authority for all POS data.

## IndexedDB schema (Dexie.js)

Source: `frontend/src/db/offlineStore.js`.

The database is named `CoalePOS`. It has gone through several schema versions to add new object stores:

### Version 2 (base schema)

| Object store | Primary key | Indexes | Purpose |
|---|---|---|---|
| `items` | `item_code` | `item_name`, `item_group`, `custom_barcode`, `custom_barcode_2`, `modified` | Cached item master with price data |
| `customers` | `name` | `customer_name`, `mobile_no`, `modified` | Cached customer records |
| `priceLists` | `name` | `price_list_name` | Available price lists |
| `itemPrices` | `++id` (auto) | `item_code`, `price_list`, `[item_code+price_list]` (compound) | Item prices per price list |
| `currentCart` | `id` | `pos_profile`, `customer`, `created_at`, `modified_at` | Persisted cart header |
| `cartItems` | `++id` (auto) | `cart_id`, `item_code`, `qty`, `rate` | Line items for the persisted cart |
| `pendingSales` | `offline_id` | `status`, `created_at`, `sync_attempts` | Sales created offline, awaiting sync |
| `posSessions` | `session_id` | `pos_profile`, `status`, `opening_time`, `user`, `created_at` | Offline session state |
| `sessionInvoices` | `++id` (auto) | `session_id`, `invoice_name`, `offline_id`, `created_at` | Links invoices to sessions offline |
| `syncMeta` | `key` | — | Sync metadata (last-sync timestamps, etc.) |

### Version 3 additions

Adds two new object stores for Phase 1 & 2 features:

| Object store | Primary key | Indexes | Purpose |
|---|---|---|---|
| `activityLogs` | `offline_id` | `action`, `created_at`, `session_id`, `synced` | Activity log entries queued while offline |
| `pricingRules` | `name` | `modified` | Cached ERPNext Pricing Rule documents for offline cart evaluation |

## How data gets into IndexedDB

The `offline.js` Pinia store orchestrates the initial data download and periodic refresh:

1. **On session start:** calls `coale_pos.api.offline_sync.get_items_for_offline(pos_profile)` and writes all items + prices to `items` and `itemPrices`.
2. **On session start:** calls `coale_pos.api.offline_sync.get_customers_for_offline()` and writes all customers to `customers`.
3. **Periodically (background):** calls `get_items_for_offline` with a `modified_after` timestamp to pull incremental updates. Only items that changed since the last sync are written — delta sync.
4. **Pricing rules:** `coale_pos.api.pricing_rules.get_pricing_rules_for_offline(company)` downloads active rules.

The `syncMeta` store tracks the last successful sync timestamp per data type (`key = 'items_last_sync'`, etc.).

## Offline sale flow

When the device loses connectivity:

1. The `offline.js` store's `isOnline` ref flips to `false` (via the `online`/`offline` window events).
2. The `pos.js` store switches to offline mode: item lookup and price lookup come from IndexedDB instead of the server.
3. The tax service falls back to `tax.js`'s local estimator (`isOfflineEstimate = true`).
4. On checkout, `create_pos_invoice` is **not** called. Instead, the sale is serialised to JSON and stored in `pendingSales` with `status = 'Pending'` and a UUID `offline_id`.

## Sync protocol

When connectivity is restored:

1. The `offline.js` store detects `isOnline` switching to `true`.
2. It calls `coale_pos.api.offline_sync.get_sync_status()` to check how many pending rows exist on the server.
3. It reads all `pendingSales` with `status = 'Pending'` from IndexedDB.
4. It calls `coale_pos.api.offline_sync.sync_offline_invoices(invoices)` with a JSON array of all pending sales.
5. The server processes each invoice via `create_pos_invoice`:
   - Checks for an existing invoice with the same `offline_id` (idempotency).
   - Creates and submits the Sales Invoice.
   - Creates a corresponding `Offline Sync Log` row (`status = 'Synced'` or `'Failed'`).
6. The server returns a result array with per-invoice status.
7. The frontend updates each `pendingSales` row: `status = 'Synced'` or `'Failed'`, increments `sync_attempts` on failure.
8. A `SyncProgressIndicator.vue` component shows real-time progress.

## Session sync

POS sessions (opening entries) created offline are synced via `coale_pos.api.offline_sync.sync_offline_sessions` and `batch_sync_sessions`. The device's `posSessions` store provides the data; the server creates the `POS Opening Entry` documents and returns the server-assigned names.

## Stock validation before sync

Before actually submitting invoices, the server (or the frontend) can call `validate_pending_stock(pending_sales, warehouse)`. This checks whether submitting all pending sales would result in negative stock for any item.

If negative stock is detected:
- Items with sufficient stock are queued for immediate sync.
- Items with insufficient stock generate a **pending approval** row (stored as a draft `POS Approval` or via `Offline Sync Log` with status `Pending Approval`).
- A POS Manager must log in to the Approvals screen, review the negative-stock sales, and call `approve_negative_stock_sale` or `approve_offline_sale_with_negative_stock`.
- On approval, the sale is synced as normal.

## Conflict rules

| Conflict scenario | Resolution |
|---|---|
| Same `offline_id` arrives twice | Second request returns the existing invoice name (idempotent). No duplicate is created. |
| Item price changed between offline sale and sync | The server uses the price in the submitted `invoice_data`; no re-price on sync. The cashier's offline price is honoured. |
| Customer deleted on server before sync | `create_pos_invoice` fails; the row enters `Failed` status with the error message. The manager must resolve manually. |
| Stock went negative | Server calls `validate_pending_stock`; sale enters `Pending Approval` state until a manager approves. |
| Two devices simultaneously sync the same item into negative stock | The first sync succeeds; the second hits stock validation and enters `Pending Approval`. |

## Activity log sync

Offline activity logs are flushed separately via `coale_pos.api.activity_log.sync_offline_activity_logs(logs)`. The server deduplicates by `offline_id` so retried uploads do not create duplicate audit entries.
