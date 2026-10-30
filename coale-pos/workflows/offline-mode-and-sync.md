---
title: Offline Mode and Sync
order: 270
---

Coale POS is designed to keep selling when the internet goes down. Sales, customer lookups, and price calculations all work from data cached in the browser's IndexedDB. When connectivity returns, the sync engine replays the queued transactions against the ERPNext server in batches.

## How offline mode works

### Connectivity detection

The app uses two signals together:

1. **`navigator.onLine`** — the browser's built-in network flag (detects link-layer connectivity, not server reachability).
2. **`coale_pos.api.heartbeat.ping`** — a lightweight GET endpoint (`heartbeat.py`) that returns the server's current time. The POS calls this every 15 seconds (configurable via `sync_interval_minutes` in [Coale POS Settings](../reference/coale-pos-settings.md)); if it times out the app considers the server unreachable even when `navigator.onLine` is true.

The `OfflineStatusBar` component (`frontend/src/components/pos/OfflineStatusBar.vue`) appears at the top of every POS page when offline or when pending sales exist:

| Bar colour | State |
|---|---|
| Yellow | Offline — connection just lost. |
| Orange | Warning threshold reached (`warning_offline_days` exceeded). |
| Red (critical) | Maximum offline days exceeded (`max_offline_days`). |
| Amber | Online but pending sales exist in the queue. |

### What is cached in IndexedDB

The Dexie.js database (`CoalePOS`, `frontend/src/db/offlineStore.js`) stores:

| Store | Content | Populated by |
|---|---|---|
| `items` | Item master — code, name, UOM, barcode, price, stock | `get_items_for_offline` |
| `customers` | Customer master | `get_customers_for_offline` |
| `priceLists` | Price list headers | API |
| `itemPrices` | Item price entries | API |
| `currentCart` | Active cart per session | Local |
| `cartItems` | Line items in the active cart | Local |
| `pendingSales` | Invoices queued for sync | Local on checkout |
| `posSessions` | Opening/closing session data for offline sync | Local |
| `sessionInvoices` | Invoice-to-session links | Local |
| `syncMeta` | Timestamps (last sync, etc.) | Local |
| `activityLogs` | Cashier activity for upload | Local |
| `pricingRules` | ERPNext Pricing Rules | `get_pricing_rules_for_offline` |
| `taxSettings` | Tax templates | API |

The database has a schema migration path from version 2 through 4; `offlineStore.js` registers each version's `.stores()` call with Dexie.

### Offline checkout flow

1. The cashier adds items from the locally cached catalog and selects a customer.
2. On payment the app generates a UUID (`offline_id`) for the transaction and saves it to the `pendingSales` store in IndexedDB.
3. A local receipt is shown immediately.
4. The `OfflineStatusBar` shows the pending count ("N pending").

## The Sync Status page

Navigate to `/coale-pos/pos/sync`.

![Sync Status page](../images/offline-mode-and-sync-01-sync-page.png)

The `SyncStatus` page (`frontend/src/pages/pos/SyncStatus.vue`) shows:

- **Statistics panel**: Total pending, synced, failed, and "needs approval" counts from `get_sync_status`.
- **Quick Actions**: Filter by status, search by transaction ID, buttons to retry failed or sync all pending.
- **Pending Transactions** list: each row shows the `offline_id`, status, sync attempts, and the synced invoice name when done.

## Syncing

### Automatic sync

The app periodically calls `sync_offline_invoices` when it detects it is back online. The interval is controlled by `sync_interval_minutes` in Coale POS Settings (default 15 minutes).

### Manual sync

Click **Sync Now** in the `OfflineStatusBar` (calls `offlineStore.syncPendingSales()`) or click **Sync All** on the Sync Status page.

### What `sync_offline_invoices` does

`offline_sync.py`, `sync_offline_invoices(invoices)`:

1. Accepts a JSON list of sale data objects from the browser.
2. For each sale:
   a. Checks `validate_pending_stock` — if the sale would drive any item negative and the profile disallows negative stock, the entry is moved to **Needs Approval** in the `Offline Sync Log` and skipped.
   b. Creates a Sales Invoice using the cached data. Sets `custom_offline_transaction_id = offline_id` to detect duplicates.
   c. Submits the invoice.
   d. Calls `create_sync_log` to update the [Offline Sync Log](../reference/offline-sync-log.md) entry with status **Synced** and the real invoice name.
3. Returns a summary `{"synced": N, "failed": M, "needs_approval": P}`.

### `SyncProgressIndicator`

When a sync is in progress the `SyncProgressIndicator` component (`frontend/src/components/SyncProgressIndicator.vue`) appears as a fixed panel at the bottom of the screen:

- A green progress bar fills as transactions complete.
- "Batch X of Y" and counts of synced/failed are shown.
- If any transaction failed a warning banner appears: "Some transactions failed. They will be retried on next sync."

## Conflict handling

### Stock conflict (negative stock)

When `validate_pending_stock` detects that a pending sale would make a warehouse bin negative:

1. The sale's `Offline Sync Log` entry is set to **Needs Approval**.
2. The entry appears in the **Stock Conflicts** tab of the [Approvals page](./approvals.md).
3. A manager can approve (force-sync) or reject (discard the sale).

### Duplicate detection

Before creating a Sales Invoice the sync API queries for an existing invoice with `custom_offline_transaction_id = offline_id`. If one exists the sale is marked **Synced** without re-creating it.

### Tax discrepancy

If the server-computed tax differs from the offline-calculated tax, `log_tax_discrepancy` creates a note on the `Offline Sync Log` entry. The invoice is still posted; the discrepancy is for audit review.

## Session synchronisation

If a session was opened offline (opening entry created locally), the browser also calls `sync_offline_sessions(sessions_data)` which calls `sync_opening_entry` or `sync_closing_entry` to create the Frappe documents for the offline session.

Retry for failed session syncs is available via `retry_failed_session_sync(offline_id)`.

## Offline Sync Log

Every sync attempt (invoice or session) creates an [Offline Sync Log](../reference/offline-sync-log.md) record. Managers can view these at **Desk → Offline Sync Log** to audit which transactions synced, which failed, and why.

![Offline Sync Log list](../images/offline-mode-and-sync-02-sync-log-list.png)

## Settings that control offline behaviour

| Setting (Coale POS Settings) | Default | Effect |
|---|---|---|
| `offline_mode_enabled` | Enabled | Master switch; disabling forces online-only checkout. |
| `max_offline_days` | 7 | Bar turns red after this many days without a successful sync. |
| `warning_offline_days` | 5 | Bar turns orange after this many days. |
| `sync_interval_minutes` | 15 | How often the app auto-syncs when online. |
| `allow_negative_stock_approval` | Enabled | Whether managers can approve stock-conflict sales. |

## Common issues

| Issue | Fix |
|---|---|
| Sales stuck in "Pending" forever | Check `get_sync_status` for error messages; use the retry button on the Sync Status page. |
| "Needs Approval" transactions not appearing in Approvals | Confirm the manager is in the POS Profile's Applicable User list. |
| Tax discrepancy note on synced invoice | The offline fallback tax rate differed from the server template; review the `Offline Sync Log` entry. |
| Sync fails with "offline_id already exists" | A duplicate sync was attempted; the entry is actually already synced — check the `Offline Sync Log`. |
