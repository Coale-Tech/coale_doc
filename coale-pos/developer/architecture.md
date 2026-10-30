---
title: Architecture
order: 10
---

Coale POS is a Frappe custom app (`coale_pos`) that delivers a Vue 3 single-page application served at `/coale-pos` and talks to a set of whitelisted Python API methods. It extends ERPNext by adding its own DocTypes, Frappe fixtures, and document event hooks, while continuing to use standard ERPNext documents (Sales Invoice, POS Opening Entry, Item, Customer) as the source of truth.

## Module map

```
coale_pos/                     Frappe app root
├── coale_pos/                 Python package
│   ├── api/                   189 whitelisted API functions (31 modules)
│   │   ├── pos.py             Item catalogue, invoice creation, customers
│   │   ├── session_management.py  Opening/closing session lifecycle
│   │   ├── offline_sync.py    Batch sync from offline queue
│   │   ├── pricing.py         Global Item Pricing, margin calc
│   │   ├── pricing_rules.py   ERPNext Pricing Rule evaluation for cart
│   │   ├── print.py           Receipt HTML/PDF/thermal; eTIMS print format
│   │   ├── approvals.py       Return and discount approval workflow
│   │   ├── offers.py          Coale POS Offer evaluation
│   │   ├── coupon.py          Coupon Code validate/apply/mark-used
│   │   ├── gift_card.py       Gift Card CRUD and redemption
│   │   ├── store_credit.py    Store Credit issue/balance/redeem
│   │   ├── loyalty.py         Loyalty program enroll/earn/redeem
│   │   ├── order_api.py       Order mode: create/hold/finalize/void orders
│   │   ├── past_orders.py     Past order lookup and return creation
│   │   ├── stock_entry.py     POS-driven stock adjustment
│   │   ├── serial_batch.py    Serial/batch number selection
│   │   ├── bundles.py         Product Bundle expand/stock check
│   │   ├── contactless_payment.py  QR/NFC payment initiation and callback
│   │   ├── biometric_auth.py  WebAuthn registration and authentication
│   │   ├── secret_key_auth_api.py  PIN-based POS authentication
│   │   ├── cache.py           Redis item/pricing/customer/settings cache
│   │   ├── permission.py      Role-based capability model (POS Role Permission)
│   │   ├── activity_log.py    POS audit trail writes and reads
│   │   ├── ai_recommendations.py   Recommendation engine and sales insights
│   │   ├── iot_devices.py     IoT Device registration and heartbeat
│   │   ├── checkout.py        Tax preview and checkout totals
│   │   ├── exchange.py        Product exchange (credit note + new invoice)
│   │   ├── purchase_pricing.py  Purchase Receipt → Global Item Pricing
│   │   ├── settings.py        Coale POS Settings read/write, site info
│   │   ├── store_management.py Store list and summary
│   │   ├── auth.py            CSRF token endpoint
│   │   ├── heartbeat.py       Keepalive ping
│   │   └── boot_session.py    Boot hook — pre-imports whitelist modules
│   ├── coale_pos/             DocTypes and module files
│   │   ├── doctype/           Custom DocTypes (13)
│   │   ├── report/            6 Script Reports
│   │   └── workspace/         POS Dashboard workspace
│   ├── overrides/             ERPNext DocType overrides
│   │   └── pos_opening_entry.py   Fixes self-referential validation bug
│   ├── setup/                 after_install / after_migrate hooks
│   │   └── install.py
│   ├── utils/                 Internal helpers
│   ├── patches/               Idempotent data patches
│   ├── tasks.py               Scheduler entry points (daily/hourly/weekly)
│   ├── hooks.py               Frappe framework integration points
│   └── www/                   Jinja template that serves the Vue SPA
│       └── coale-pos.html
├── frontend/                  Vue 3 SPA
│   ├── src/
│   │   ├── main.js            App bootstrap: Pinia, Router, FrappeUI
│   │   ├── App.vue            Root component
│   │   ├── router.js          vue-router routes and navigation guard
│   │   ├── pages/             Route-level page components
│   │   │   ├── pos/           Retail.vue, SelectProfile.vue, SyncStatus.vue,
│   │   │   │                  Approvals.vue, StockEntry.vue, Settings.vue
│   │   │   ├── KioskMode.vue
│   │   │   └── CustomerDisplay.vue
│   │   ├── components/        Reusable Compose components
│   │   ├── stores/            Pinia stores (pos.js, session.js, offline.js, …)
│   │   ├── services/          printService, qzService, etimsGate, tax
│   │   ├── db/                offlineStore.js (Dexie/IndexedDB schema)
│   │   ├── layouts/           PosRail.vue sidebar, SidebarLayout.vue
│   │   └── utils/             Pure helpers (format, monogram, orderStatus, …)
│   ├── vite.config.js         Build config; output → ../coale_pos/public/frontend/
│   └── package.json
└── android/                   Kotlin/Compose Android companion
```

## Data flow

```mermaid
graph TD
    Browser["Browser (Vue SPA)"] -->|HTTPS| Frappe["Frappe Server"]
    Android["Android App"] -->|HTTPS| Frappe
    Frappe -->|SQL| DB[(MariaDB)]
    Frappe -->|get/set| Redis[(Redis)]

    Browser -->|Dexie (IndexedDB)| LocalDB["Local IndexedDB"]
    Browser -->|sync batch| Frappe
    Frappe -->|"create Sales Invoice"| DB

    Frappe -->|doc_events| Hooks["hooks.py handlers"]
    Hooks -->|"invalidate cache"| Redis
    Hooks -->|"audit row"| DB

    Frappe -->|scheduler| Tasks["tasks.py (daily/hourly/weekly)"]
    Tasks -->|"sendmail"| SMTP["SMTP server"]
    Tasks -->|"Notification Log"| DB
```

## Boot flow: from `/coale-pos` to Vue app

When a browser navigates to any path under `/coale-pos`, the following sequence runs:

1. **Frappe route matching** — `website_route_rules` in `hooks.py` maps `/coale-pos` and `/coale-pos/<path:app_path>` to the `coale-pos` www template.

2. **Jinja template rendered** — `coale_pos/www/coale-pos.html` is rendered by Frappe's web layer. This file includes the `frappe-ui` boot data (injected via the `jinjaBootData: true` Vite plugin) and a `<script>` tag referencing `/assets/coale_pos/frontend/index.js`.

3. **Frappe `boot_session` hook** — `coale_pos.api.boot_session.boot_session(bootinfo)` is called during every Frappe page request (registered implicitly by the `frappe-ui` Vite plugin). It pre-imports the six core API modules (`session_management`, `pos`, `pricing_rules`, `settings`, `bundles`, `permission`) so their `@frappe.whitelist()` decorators are registered before the first frontend API call. Source: `coale_pos/api/boot_session.py`.

4. **Vue app mounts** — `frontend/src/main.js`:
   - Imports `frappeShim.js` (polyfills `frappe.call` / `frappe.db` for the browser).
   - Creates a Pinia store, a Vue Router, and installs `FrappeUI` and `resourcesPlugin`.
   - Mounts the root `App.vue` on `#app`.

5. **Navigation guard** — `router.js` `beforeEach` checks `document.cookie` for `user_id=` (not `Guest`). If the user is not logged in, redirects to `/login?redirect-to=<current-path>`.

6. **Profile selection** — If no POS profile is cached, the router loads `SelectProfile.vue`, which calls `coale_pos.api.pos.get_pos_profiles` and `get_pos_profile_details`.

7. **Session opening** — `SessionOpeningForm.vue` calls `coale_pos.api.session_management.get_or_create_opening_entry` and, if no open session exists, `initialize_pos_session`.

8. **POS grid** — `Retail.vue` (the main POS page) calls `get_pos_items`, `get_payment_methods`, `get_customer_price_list`, and bootstraps the `pos.js` Pinia store.

## Key design decisions

- **Standard Sales Invoice** — Coale POS creates and submits standard ERPNext `Sales Invoice` documents. This ensures full accounting integration (GL entries, stock ledger) without custom posting logic.
- **Redis cache layer** — `cache.py` caches the item catalogue, pricing rules, customers, and settings in Redis to reduce per-request SQL. Cache TTLs: items 3600 s, pricing 1800 s. Invalidated on Item/ItemPrice/PricingRule/Customer/CoalePOSSettings save or delete via `doc_events`.
- **Role-based capability model** — `POS Role Permission` DocType defines granular per-role capabilities (`can_apply_discount`, `max_discount_percent`, `can_process_return`, etc.). The `permission.py` module's `check_permission` function is called by every sensitive API action.
- **Idempotent offline sync** — Every offline transaction carries an `offline_id` (UUID generated on the device). `create_pos_invoice` checks `frappe.db.get_value("Sales Invoice", {"custom_offline_id": offline_id})` before creating, and returns the existing invoice name on a duplicate. A short-lived Redis SETNX lock prevents a race between two concurrent syncs of the same ID.
