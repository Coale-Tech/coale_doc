---
title: Upgrading
order: 50
---

This page describes how to upgrade the `coale_pos` app on a production bench. Follow the steps in order; do not skip the frontend rebuild or the cache-bust step.

## Prerequisites

- You have SSH access to the bench server.
- The bench is on Frappe v16.
- All active POS sessions have been closed before the upgrade window. Warn cashiers at least 30 minutes in advance.
- You have a database backup: `bench --site <site> backup --with-files`.

## Upgrade procedure

### 1. Put the site in maintenance mode

```bash
bench --site <site> set-maintenance-mode on
```

This returns HTTP 503 to all browser clients, preventing new POS sessions from opening during the upgrade.

### 2. Pull the latest app code

```bash
cd /path/to/bench
./env/bin/pip install -e apps/coale_pos  # if dependencies changed
cd apps/coale_pos
git fetch origin
git checkout <new-version-tag>   # e.g. v0.2.5
cd /path/to/bench
```

Or use `bench update --apps coale_pos` if the app is registered in `apps.txt` and has a release on its remote.

### 3. Run database migrations

```bash
bench --site <site> migrate
```

This runs `before_migrate` hooks, syncs DocType schemas, and runs all `post_model_sync` patches listed in `patches.txt`. The bench prints each patch as it runs.

#### Patches in `patches.txt`

Source: `coale_pos/coale_pos/patches.txt`.

| Section | Patch dotted path | What it does |
|---|---|---|
| `post_model_sync` | `coale_pos.patches.backfill_pos_secret_key_hash` | Back-fills the bcrypt hash column on `POS Secret Key` rows that were created before the hash was stored separately from the plaintext PIN |
| `post_model_sync` | `coale_pos.patches.remove_pos_sales_by_profile_chart` | Removes the now-deleted **POS Sales by Profile** Dashboard Chart so it no longer appears as a broken link |
| `post_model_sync` | `coale_pos.patches.refresh_coale_pos_receipt` | Re-builds the **Coale POS Thermal Receipt** print format to pick up any Jinja template changes shipped with the new version |

Patches run **only once** — Frappe records each execution in `tabPatch Log` and skips already-run patches on subsequent migrates.

### 4. Rebuild the frontend

```bash
cd apps/coale_pos/frontend
yarn install          # installs or updates npm dependencies
yarn build            # runs vite build; output goes to ../coale_pos/public/frontend/
cd /path/to/bench
bench build --app coale_pos   # copies built assets to the site's `public/` and clears old files
```

The build writes to `coale_pos/public/frontend/` (configured in `vite.config.js`, `buildConfig.outDir`). The index HTML lands at `coale_pos/www/coale-pos.html`.

> **Note:** The `vite.config.js` uses `frappe-ui/vite` plugin with `emptyOutDir: true`, so the build removes all prior output before writing new files.

### 5. Clear server-side caches

```bash
bench --site <site> clear-cache
bench --site <site> clear-website-cache
```

This removes Redis-cached item catalogues, pricing rules, customer lists, and settings that Coale POS writes via `frappe.cache().set_value`. Stale cache entries can cause cashiers to see old prices or missing items.

Cache keys used by Coale POS follow the prefix `pos_items:`, `pos_pricing:`, `pos_customers:`, `pos_settings:` (see `coale_pos/api/cache.py`). They expire automatically (items: 1 hour, pricing: 30 min by default), but clearing the cache ensures no cashier gets stale data immediately after upgrade.

### 6. Service-worker cache bust

> **Known issue:** The service worker registration is currently **disabled** in `frontend/src/main.js` (line 23: `if (false && ...)`) — the `if (false)` guard prevents the SW from ever registering. This means the browser does not cache the app offline and no cache-bust is needed between upgrades. However, if the SW is re-enabled in a future version, you must append a new cache version to `sw.js` or change the Workbox precache manifest version so that browsers discard the old cache.

If the service worker is ever re-enabled, instruct cashiers after upgrade:

1. Open Chrome on the POS device.
2. Navigate to `chrome://serviceworker-internals/`.
3. Find the entry for `/assets/coale_pos/frontend/sw.js`.
4. Click **Unregister**.
5. Reload the POS URL.

Alternatively, bump the `version` in the Workbox precache manifest to force automatic cache invalidation.

### 7. Restart services

```bash
sudo supervisorctl restart all
# or on a development bench:
bench start
```

### 8. Take the site out of maintenance mode

```bash
bench --site <site> set-maintenance-mode off
```

## Post-upgrade checks

| Check | How to verify |
|---|---|
| App version | `bench version --apps coale_pos` |
| No migration errors | `bench --site <site> doctor` |
| Frontend loads | Open `http://<site>/coale-pos/pos` in a browser; the item grid appears |
| Prices correct | Open a POS session, add an item, check the rate matches the Item Price |
| Scheduled jobs registered | Desk → Scheduled Job Type; filter Method contains `coale_pos`; three entries (daily, hourly, weekly) are present |
| Error Log clean | Desk → Error Log; filter by today's date; no new POS errors |
| Patches applied | `bench --site <site> execute "import frappe; print(frappe.db.get_all('Patch Log', filters={'patch': ['like', 'coale_pos%']}, fields=['patch', 'creation'], order_by='creation desc', limit=10))"` |

## Rollback

If the upgrade fails:

1. Restore the database backup: `bench --site <site> --force restore <backup.sql.gz>`.
2. Restore files if changed: `bench --site <site> --force restore <backup-files.tar>`.
3. Check out the previous git tag: `git -C apps/coale_pos checkout <previous-tag>`.
4. Re-run `bench --site <site> migrate` to apply the previous schema.
5. Rebuild the frontend from the old tag.

Patches that have already run are recorded in `tabPatch Log` and will not re-run even after rollback. If the rollback patch is idempotent, this is safe. If not, restore from the pre-upgrade database backup.
