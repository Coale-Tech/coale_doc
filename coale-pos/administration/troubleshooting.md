---
title: Troubleshooting
order: 60
---

This page lists common symptoms and their most likely causes, derived from the application source. Each entry names the code path responsible and what to check.

![Error Log filtered to POS](../images/administration-troubleshooting-01-error-log.png)
*Error Log list — the first place to look for any server-side POS failure.*

## Blank POS (white screen or spinner that never resolves)

| Cause | How to diagnose | Fix |
|---|---|---|
| **Session cookie expired or user logged out** | Open browser DevTools → Network; look for a 403 or redirect to `/login` on any `/api/method/coale_pos.*` call | Navigate to `/login`, log in, then return to `/coale-pos/pos` |
| **JavaScript bundle not built** | Open DevTools Console; look for `Failed to load resource` errors for `.js` files under `/assets/coale_pos/frontend/` | Run `cd apps/coale_pos/frontend && yarn build && bench build --app coale_pos` on the server |
| **Frappe site not running or bench not started** | HTTP 502 / connection refused in the browser | `bench start` (dev) or `sudo supervisorctl status` (prod) |
| **POS profile not assigned to user** | Network tab shows 403 from `get_pos_profiles`; response body: `"Permission denied"` | Add the user to the POS Profile under **POS Profile → Applicable for Users** |
| **`has_app_permission` returns false** | Open **Desk → Error Log**; look for `Coale POS permission check` errors | Assign **POS Cashier** or **POS Manager** role to the user, or add them to a POS Profile |

## Stale PWA cache (old UI version visible after upgrade)

| Cause | How to diagnose | Fix |
|---|---|---|
| **Browser caches old JS/CSS** | Check the file modification date in DevTools → Sources; it shows an old build timestamp | Hard refresh: `Ctrl+Shift+R` (Windows/Linux) or `Cmd+Shift+R` (macOS). If that does not work, clear site data in DevTools → Application → Clear Storage |
| **Service worker caching** | In DevTools → Application → Service Workers: the SW registration shows an old script hash | Unregister the SW (click **Unregister**), then reload. Note: as of the current version the SW is **disabled** by default (see [upgrading.md](upgrading.md#service-worker-cache-bust)) |
| **CDN or reverse-proxy caching** | The static asset path is cached upstream | Purge the CDN/proxy cache for `/assets/coale_pos/*` |

## Login loop (redirected back to login after entering credentials)

| Cause | How to diagnose | Fix |
|---|---|---|
| **Third-party cookies blocked** | The session cookie is `SameSite=Lax`; if the POS is served from a subdomain with a different apex, cookies may be blocked | Serve Frappe and the POS from the same apex domain. In Chrome, check DevTools → Application → Cookies for the Frappe session cookie. |
| **Clock skew between client and server** | JWT / session tokens expire immediately | Ensure the server and device clocks are in sync (NTP). |
| **Multiple Frappe sites, wrong site name** | The cookie's `Domain` attribute targets a different site | Ensure the user browses to the correct site URL |
| **`user_id=Guest` in cookie** | Router guard in `router.js` (line 72) checks `user_id=Guest` and redirects to login | Server returned a guest session — the login API call failed silently. Check `/api/method/login` response body for an error message |

## Items missing from the POS grid

| Cause | How to diagnose | Fix |
|---|---|---|
| **Item not enabled for POS** | Check the Item's **POS** tab: **Is POS item** must be checked | Enable **Is POS Item** on the Item master |
| **Item group not included in POS Profile** | The profile has an item group allowlist | Open the POS Profile; add the item's group to **Item Groups** |
| **Warehouse has no stock and stock filter is on** | `get_pos_items` passes `include_stock=True`; items with `stock_qty = 0` may be hidden depending on the profile setting **Write Off Account** / hide-zero-stock flags | Check the POS Profile for a zero-stock hide setting; receive stock into the POS warehouse |
| **Redis item cache is stale** | `get_cached_items` returns items from a stale cache | Run `bench --site <site> clear-cache` or call `coale_pos.api.cache.invalidate_pos_cache` from the console |
| **Item barcode not unique** | `validate_barcode_uniqueness` in `item_barcode.py` may have blocked saving | Check the item's **Barcodes** table; remove duplicate barcodes |

## Price mismatches (wrong rate shown or applied)

| Cause | How to diagnose | Fix |
|---|---|---|
| **Wrong price list on POS Profile** | `get_pos_items` reads the price list from the POS Profile `price_list` field | Open the POS Profile; verify **Price List** |
| **Customer-specific price list not applied** | `get_customer_price_list` is called when a customer is selected; if it returns null, the profile's default is used | Check the Customer's **Default Price List** field |
| **Global Item Pricing rule not recalculated** | `save_global_pricing` in `pricing.py` writes margin-adjusted rates to `Item Price`; if the source Purchase Receipt changed, re-run the pricing calculation | Open **Global Item Pricing** and re-save or use the **Recalculate** button |
| **Pricing rule cache stale** | `get_cached_pricing_rules` may return an old rule set | `bench --site <site> clear-cache` or call `coale_pos.api.cache.invalidate_pos_cache` |
| **Territory price list not resolving** | `TerritoryPriceLists` links a territory to a price list; if the customer's territory is not configured, the fallback applies | Open **Territory Price Lists** and configure the customer's territory |

## Printing fails (no receipt printed)

| Cause | How to diagnose | Fix |
|---|---|---|
| **Print format not set on POS Profile** | `get_receipt_html` calls `_resolve_print_format(doc, print_format)` which falls back to the profile's format; if blank, uses a default that may not exist | Set **Print Format** on the POS Profile |
| **QZ Tray not running** | `qzService.js` requires QZ Tray desktop app for raw ESC/POS printing | Start QZ Tray on the cashier's machine; check browser console for QZ connection errors |
| **`get_print_style` AttributeError** | A known bug: `frappe.get_print_style` does not exist in Frappe v16; the `get_receipt_html` endpoint caught this and returned `success: false` (fixed in current source) | Update the app to a version where `get_print_style` is replaced with the correct helper (`frappe.www.printview.get_print_style`) |
| **eTIMS receipt requested before signing** | The POS Profile has eTIMS enabled; the eTIMS-signed print format is requested but the invoice's `custom_cu_invoice_number` is blank | Wait for the eTIMS background sign job to complete (or check eTIMS troubleshooting) before printing |

## Offline sync stuck (pending sales not uploading)

| Cause | How to diagnose | Fix |
|---|---|---|
| **Network not restored** | The Sync Status page shows a spinner indefinitely | Check network connectivity; the sync only runs when online |
| **`sync_attempts >= 3`** | The hourly task skips rows with `sync_attempts >= 3`; the sync status page shows these as **Failed** | Open **Desk → Offline Sync Log**, find the failed row, and inspect `error_message`. Fix the underlying issue (e.g. missing item, closed warehouse), then reset `sync_attempts` to 0 or call `coale_pos.api.offline_sync.retry_failed_sync` |
| **Stock went negative and no manager approved** | `validate_pending_stock` returns a negative-stock error for an item | A POS Manager must open the Approvals screen, review, and approve the negative-stock sale |
| **Duplicate offline_id** | Two devices sent the same `offline_id`; the first creates the invoice, the second receives "Already synced" | This is expected idempotency behaviour. The `already synced` row should show the existing invoice name |
| **Redis lock not released** | A race condition left a Redis SETNX lock on a specific `offline_id` | The lock has a short TTL and expires automatically; wait and retry |

## Session cannot be closed (closing entry fails)

| Cause | How to diagnose | Fix |
|---|---|---|
| **Draft invoices exist** | `validate_pos_closing` checks for unsubmitted invoices linked to the session | Submit or delete the draft invoices before closing |
| **Variance above threshold** | `get_variance_threshold` returns the allowed difference; a larger variance blocks auto-close | Adjust counts or get a manager override |
| **Session already closed** | `check_existing_closing_entry` found a submitted closing entry | Refresh the page; the session should show as Closed |

## Stock adjustment rejected

| Cause | How to diagnose | Fix |
|---|---|---|
| **`can_manage_inventory` permission not granted** | `create_stock_entry` checks this capability via `check_permission` | A POS Manager must grant the permission in **POS Role Permission** for the user's role |
| **Warehouse is a group warehouse** | The stock entry target warehouse is a group (parent), not a leaf warehouse | Specify a leaf warehouse directly in the stock screen |

## AI recommendations not showing

| Cause | How to diagnose | Fix |
|---|---|---|
| **No historical sales data** | `get_ai_enhanced_recommendations` falls back to a heuristic when there is insufficient data | Populate sales history; recommendations improve after several days of sales |
| **Item permission denied** | `get_recommendations` gates on `Item.read` | Ensure the POS user has Item read via their role or POS Profile |
| **Setting disabled** | `Coale POS Settings.enable_ai_recommendations` is off | Enable the setting in **Coale POS Settings** |

## Biometric login not working

| Cause | How to diagnose | Fix |
|---|---|---|
| **Browser does not support WebAuthn** | `check_webauthn_support` returns `supported: false` | Use a modern Chromium-based browser. Chrome 67+ and Safari 14+ support WebAuthn on supported hardware |
| **Platform authenticator absent** | The device has no fingerprint sensor or Windows Hello | Use a device with a built-in authenticator, or fall back to PIN |
| **Challenge expired** | WebAuthn registration/authentication challenges are cached in Redis for 300 seconds | Complete the biometric enrollment in one go; if it times out, start over |

## General diagnostic checklist

1. Open **Desk → Error Log** and filter by today's date.
2. Search for `POS` in the error method or title column.
3. For sync issues, check **Desk → Offline Sync Log**.
4. For permission issues, call `coale_pos.api.permission.get_user_pos_permissions` (System Manager or POS Manager) to inspect what the user is allowed to do.
5. For cache issues, run `bench --site <site> clear-cache` and ask the cashier to hard-refresh.
6. Check the Frappe worker logs: `supervisor` output at `/var/log/supervisor/` or `bench logs --all`.
