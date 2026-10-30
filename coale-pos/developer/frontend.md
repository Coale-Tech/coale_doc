---
title: Frontend
order: 30
---

The Coale POS user interface is a Vue 3 single-page application built with Vite. It is served by Frappe's www layer at `/coale-pos` and communicates with the backend entirely via Frappe's `@frappe.whitelist` RPC mechanism using the `frappe-ui` `call` / `createResource` helpers.

## Technology stack

| Tool | Version / notes |
|---|---|
| Vue 3 | Composition API throughout |
| Pinia | State management (replaces Vuex) |
| Vue Router 4 | `createWebHistory('/coale-pos')` |
| frappe-ui | `frappeRequest`, `createResource`, `resourcesPlugin` |
| Dexie.js | IndexedDB wrapper for offline data |
| html5-qrcode | QR / barcode scanning |
| Vite | Build tool; `@vitejs/plugin-vue` + `frappe-ui/vite` |
| Tailwind CSS | Utility-first CSS; configured in `tailwind.config.js` |
| PostCSS | Configured in `postcss.config.js` |

## Directory layout

```
frontend/src/
├── main.js                  App bootstrap
├── App.vue                  Root component (mounts router-view)
├── router.js                Route definitions and navigation guard
├── index.css                Global styles (Tailwind + custom)
├── pages/
│   ├── pos/
│   │   ├── Retail.vue       Main POS screen (58 KB)
│   │   ├── SelectProfile.vue  Profile picker on first load
│   │   ├── SyncStatus.vue   Offline sync dashboard
│   │   ├── Approvals.vue    Manager approval queue
│   │   ├── StockEntry.vue   POS stock adjustment
│   │   └── Settings.vue     POS settings screen
│   ├── KioskMode.vue        Self-service kiosk
│   └── CustomerDisplay.vue  Second-screen customer display
├── components/
│   ├── pos/                 Sale-specific components
│   ├── common/              Shared UI primitives
│   ├── SyncProgressIndicator.vue
│   ├── SwipeableCartItem.vue
│   ├── SessionOpeningForm.vue
│   ├── SessionOpeningDialog.vue
│   ├── SessionClosingDialog.vue
│   └── FeatherIcon.vue
├── stores/
│   ├── pos.js               Main cart/session/items store (2201 lines)
│   ├── session.js           POS Opening Entry state
│   ├── offline.js           Offline queue and sync state
│   ├── pricing.js           Pricing rules and offers state
│   ├── loyalty.js           Loyalty program state
│   ├── activity.js          Activity log state
│   ├── catalogColumns.js    Item grid column config
│   └── theme.js             Light/dark theme toggle
├── services/
│   ├── printService.js      Receipt printing orchestration
│   ├── qzService.js         QZ Tray connection for thermal printing
│   ├── etimsGate.js         eTIMS signing pre-flight checks
│   ├── etimsReprint.js      eTIMS receipt reprint helper
│   └── tax.js               Offline tax estimation service
├── db/
│   └── offlineStore.js      Dexie.js schema and DB helpers
├── layouts/
│   ├── PosRail.vue          Left sidebar navigation rail
│   ├── SidebarLayout.vue    Layout wrapper with rail
│   └── usePosNav.js         Navigation composable
└── utils/
    ├── format.js            Currency, date, number formatters
    ├── monogram.js          Customer avatar initials
    ├── orderStatus.js       Order status label/colour
    ├── stockState.js        Stock level badge helpers
    ├── inputClassifier.js   Keyboard input → barcode/search classifier
    ├── frappeShim.js        Polyfills frappe.call / frappe.db in browser
    ├── catalogColumns.js    Column preset definitions
    └── errorMessage.js      API error message extractor
```

## Vue Router

Source: `frontend/src/router.js`.

The router uses `createWebHistory('/coale-pos')` so all routes are relative to the `/coale-pos` base:

| Vue path | Full URL | Page | Auth required |
|---|---|---|---|
| `/` | `/coale-pos/` | Redirects to `/pos` | — |
| `/pos` | `/coale-pos/pos` | `Retail.vue` (main POS) | Yes (sidebar) |
| `/pos/select-profile` | `/coale-pos/pos/select-profile` | `SelectProfile.vue` | Yes (no sidebar) |
| `/pos/sync` | `/coale-pos/pos/sync` | `SyncStatus.vue` | Yes (sidebar) |
| `/pos/approvals` | `/coale-pos/pos/approvals` | `Approvals.vue` | Yes (sidebar) |
| `/pos/stock` | `/coale-pos/pos/stock` | `StockEntry.vue` | Yes (sidebar) |
| `/pos/settings` | `/coale-pos/pos/settings` | `Settings.vue` | Yes (sidebar) |
| `/kiosk` | `/coale-pos/kiosk` | `KioskMode.vue` | Yes (no sidebar) |
| `/customer-display` | `/coale-pos/customer-display` | `CustomerDisplay.vue` | Yes (no sidebar) |
| `/:pathMatch(.*)` | anything else | Redirects to `/pos` | — |

**Navigation guard** (lines 69–80): Checks `document.cookie` for `user_id=` not containing `Guest`. On failure, redirects to `/login?redirect-to=<encoded-path>`.

## Pinia stores

### `pos.js` (main store)

The largest store (2201 lines). Key state slices:

| Slice | Type | Description |
|---|---|---|
| `posProfile` | `ref(null)` | Active POS Profile name |
| `posProfileDetails` | `ref(null)` | Full POS Profile document |
| `customer` | `ref(null)` | Selected customer name |
| `cartItems` | `ref([])` | Line items in the cart |
| `paymentMethods` | `ref([])` | Available payment methods |
| `itemGroups` | `ref([])` | Item group list for filter tabs |
| `couponCode` | `ref(null)` | Applied coupon code |
| `couponDiscount` | `ref({...})` | Coupon discount amount/type |
| `appliedPricingRules` | `ref([])` | Active ERPNext pricing rules |
| `freeItems` | `ref([])` | Free items from pricing rules |
| `manualDiscount` | `ref({...})` | Cashier-entered manual discount |
| `loyaltyRedemption` | `ref({...})` | Points and monetary value to redeem |
| `checkoutTotals` | `ref(null)` | Tax breakdown from API or offline estimate |
| `outstandingInvoices` | `ref([])` | Invoices with unpaid amounts |
| `finalizationOrder` | `ref(null)` | Order loaded from order mode for checkout |
| `savingOrderWithPayments` | `ref(false)` | Flag for order-with-payments mode |
| `salesPersons` / `selectedSalesPerson` | refs | Sales team assignment |
| `customerAddresses` / `selectedAddress` | refs | Billing/shipping address |
| `posCustomFields` | `ref({})` | Custom fields defined on the POS Profile |

### `session.js`

Manages the POS Opening Entry: `sessionName`, `sessionStatus`, `openingAmounts`. Calls `get_or_create_opening_entry`, `initialize_pos_session`, `create_pos_closing_entry`.

### `offline.js`

Tracks online/offline status, the pending sync queue length, and sync progress. Calls `sync_offline_invoices`, `get_sync_status`, `retry_failed_sync`.

### `pricing.js`

Active Coale POS Offers, coupon validity, and `apply_offer_to_cart` calls.

### `loyalty.js`

Customer loyalty points, redemption value, loyalty program details.

## Services

### `printService.js`

Orchestrates printing. Tries QZ Tray first (via `qzService.js`) for raw ESC/POS output to thermal printers. Falls back to browser `window.print()` using the HTML returned by `coale_pos.api.print.get_receipt_html`.

### `qzService.js`

Wraps the [QZ Tray](https://qz.io) desktop app's JavaScript API. Connects via WebSocket (`ws://localhost:8282` by default). Formats ESC/POS byte streams for common thermal printer command sets.

### `etimsGate.js`

Pre-flight check before completing a POS sale on a profile with `custom_enable_etims_signing = 1`. Tests: (1) the sale's items all have the required eTIMS item codes, (2) the customer PIN is present if required by the invoice type.

### `tax.js`

Offline tax estimation used when the device is offline. Reads cached tax template data from IndexedDB and applies the rates locally. The result is marked with `isOfflineEstimate = true` in the `pos.js` store so the UI can show a warning.

## Building

### Development server

```bash
cd apps/coale_pos/frontend
yarn install
yarn dev
```

The Vite dev server proxies Frappe API requests to `http://127.0.0.1:8069` (configured by `frappe-ui/vite` plugin's `frappeProxy: true`). Hot module replacement is active.

Navigate to `http://localhost:5173/coale-pos/pos`.

### Production build

```bash
cd apps/coale_pos/frontend
yarn build
```

Output:
- JS/CSS/assets → `coale_pos/public/frontend/`
- Index HTML → `coale_pos/www/coale-pos.html` (Jinja template served by Frappe at `/coale-pos`)
- Service worker → `coale_pos/public/frontend/sw.js` (compiled bundle) and `coale_pos/www/coale-pos-sw.js` (served at `/coale-pos-sw.js`)
- Source maps included (`sourcemap: true`)

After building, run `bench build --app coale_pos` to copy assets to the site's public directory.

### Build configuration

Key `vite.config.js` options:

| Option | Value | Effect |
|---|---|---|
| `frappeProxy: true` | frappe-ui plugin option | Dev proxy to Frappe backend |
| `jinjaBootData: true` | frappe-ui plugin option | Injects `frappe.boot` data into the www template |
| `indexHtmlPath` | `../coale_pos/www/coale-pos.html` | Output location for the HTML entry point |
| `emptyOutDir: true` | Build config | Cleans output dir before build |
| `sourcemap: true` | Build config | Source maps for production debugging |
| `target: "es2015"` | Build config | Broad browser compatibility |
| `chunkSizeWarningLimit: 1500` | Build config | Silences large chunk warnings for the full POS store |
| `VitePWA(strategies: 'injectManifest')` | vite-plugin-pwa | Compiles `src/sw.js` with Workbox and injects precache manifest |

## Adding a new page

1. Create `frontend/src/pages/pos/MyPage.vue`.
2. Add a route to `router.js`:
   ```js
   { path: '/pos/my-page', name: 'MyPage',
     component: () => import('@/pages/pos/MyPage.vue'),
     meta: { requiresAuth: true, useSidebar: true } }
   ```
3. Optionally add a navigation item to `PosRail.vue`.
4. Rebuild with `yarn build`.

## Unit tests

Frontend unit tests are in `frontend/src/**/*.test.js` and run with Vitest:

```bash
cd apps/coale_pos/frontend
yarn test
```

Tested utilities: `stockState`, `orderStatus`, `monogram`, `errorMessage`, `catalogColumns`. See [testing.md](testing.md) for the full picture.
