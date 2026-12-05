---
title: Architecture
order: 10
---

Hoteli is a Frappe v16 app (Python 3.14 or later) with two user interfaces on one set of DocTypes: the standard Desk forms, and a Vue single-page application, the Hotel web app, served at `/Hotel`. It depends on ERPNext, HRMS and the `tax_integration` app, and reuses ERPNext's Sales Invoice, Payment Entry, POS Opening and Closing Entry, Stock Entry, Item and Customer instead of inventing parallel documents. This page maps the code so you can find where behaviour lives.

## Dependencies

| Package | Version constraint (from `pyproject.toml`) | Why |
|---|---|---|
| Frappe, ERPNext, HRMS | `>=16.5.1,<17.0.0` | Framework, accounting and stock, staff (petty cash and staff accounts use Employee). |
| `tax_integration` | Listed in `required_apps` | KRA eTIMS signing and pricing mode (Tax Inclusive or Exclusive). |
| `pycups` | `~=2.0` | Raw printing of kitchen and bar tickets through CUPS. |
| `frappe_mpsa_payments` | Optional | M-Pesa payment records for reconciliation. |

## Repository layout

```text
hoteli/                         the app repository
├── Hotel/                      Vue web app source (Vite, frappe-ui)
├── hoteli/                     the Python package
│   ├── hooks.py                all integration points, see Hooks and configuration
│   ├── patches.txt             data patches
│   ├── fixtures/               exported Custom Fields, Property Setters, Print Formats
│   ├── api/                    whitelisted functions used by the web app settings screens
│   ├── public/js/              Desk client scripts for ERPNext forms
│   ├── public/Hotel/           built web app (output of yarn build)
│   ├── www/Hotel.py, Hotel.html  the page that serves the web app
│   ├── tests/                  test cases
│   └── hoteli/                 the module (modules.txt: "hoteli")
│       ├── doctype/            DocTypes: JSON schema plus controller and client script
│       ├── report/             script reports
│       ├── print_format/       Daily Operations Report print format
│       ├── workspace/, sidebar/ the Hotel workspace and sidebar
│       ├── custom/             customisations of ERPNext DocTypes (Item, BOM, POS Profile, ...)
│       ├── api/                whitelisted functions, one module per area
│       ├── overrides/          subclasses of ERPNext controllers
│       ├── doc_events/, events/ handlers attached to ERPNext document events
│       ├── tasks/              scheduled jobs
│       ├── utils/              shared helpers
│       ├── setup/install.py    after-install roles and flags
│       └── patches/            patch modules
```

Two `api` packages exist: `hoteli.hoteli.api.*` holds almost every function; `hoteli.api.restaurant_settings` serves the role-to-section mapping that the web app needs on every page load.

## Layers

### DocTypes

The data model: 65 DocTypes, 35 of them stand-alone documents and the rest child tables. Controllers follow the Frappe pattern (`validate`, `on_update`, `on_submit` and so on). The heavy rules live in controllers such as `HotelReservation` (availability, pricing, status changes, check-in and check-out), `HousekeepingTask`, `EventBooking` and `RestaurantSettings`. See the [reference pages](../reference/README.md) for each one.

### API modules

`hoteli/hoteli/api/*.py` are the entry points of the web app: one module per area (reservations, rooms, housekeeping, restaurant, POS, events, inventory, payments, reports). `api/pos/operations.py` holds the POS operations shared by the restaurant screens. Almost every function starts with `require_roles(...)` from `utils/permissions.py`. See the [API reference](api-reference.md).

### Utilities

| Module | Role |
|---|---|
| `utils/permissions.py` | The shared role gate and the role groups `FRONT_DESK`, `MANAGERS`, `FINANCE`, `INVENTORY`, `RESTAURANT`. |
| `utils/reservation_billing.py` | Customers, invoices, taxes and advance payments for a reservation, including `validate_invoices_for_checkout`. |
| `utils/reservation_pricing.py` | Room type lookup (cached) and extra-person rates. |
| `utils/shift.py` | `get_open_shift` and `assert_open_shift`. |
| `utils/tax_helpers.py` | Company, tax template and pricing mode from Tax Integration Settings. |
| `utils/valuation_utils.py`, `stock_utils.py` | Trusted-warehouse valuation rates for stock entries and invoices. |
| `utils/jinja_methods.py` | Data functions for print formats (kitchen orders, shift detail, restaurant session detail). |

### Overrides and document events

Hoteli subclasses ERPNext controllers (`override_doctype_class`) for Sales Invoice (restaurant orders, kitchen sections, table status, day multipliers for room items), POS Profile, POS Opening and Closing Entry, Payment Entry and Payment Reconciliation (staff account transactions as reference type). Smaller concerns are attached as `doc_events` handlers. The full list is in [Hooks and configuration](hooks-and-configuration.md).

### Background jobs

`tasks/daily_report.py`, `tasks/housekeeping.py` and `tasks/daily_stay_extension.py`, plus two functions in `api` (`cleanup_orphaned_preview_drafts` and `run_scheduled_stock_take`). See [Scheduled jobs](../administration/scheduled-jobs.md).

### Real-time

Frappe's socket.io is used for kitchen and bar tickets, table status, POS sessions, refund approvals and stay-extension alerts. The event names are listed in [APIs and integrations](../administration/apis.md#real-time-events).

### Desk client scripts

`public/js/` extends four ERPNext forms (Payment Entry, Payment Reconciliation, Sales Invoice, Stock Entry) and two lists (Sales Invoice, Stock Entry), for example to support staff account references and restaurant sales invoices. DocType client scripts live next to their JSON in each `doctype/<name>/` folder.

## The Hotel web app

- **Stack**: Vue 3 with `frappe-ui` 1.2.0, `vue-router`, `pinia` stores and `socket.io-client`; built with Vite 7. It is installable as a PWA (service worker generated with `autoUpdate`).
- **Entry**: `hoteli/www/Hotel.html` is the built `index.html`. `www/Hotel.py` runs on every request: it adds the session's CSRF token and the default currency to the boot data (`window.csrf_token`), and sets `no_cache`. A website route rule sends every address under `/Hotel/` to that page; Vue Router then handles the path.
- **Routing**: `src/router.js` declares each page with `meta.requiresLogin` and `meta.sections`. The `beforeEach` guard sends a visitor who is not signed in to `/login?redirect-to=/Hotel/...`, and a user without a matching section to the home page.
- **Pages**: `src/pages/<area>/` (reservations, rooms, room-types, rate-plans, guests, housekeeping, restaurant, pos, chef, event-bookings, banquet-halls, invoices, payments, refunds, petty-cash, shifts, reports, settings, staff-management and others).
- **State and helpers**: `src/stores` (front desk shift, restaurant, room types, theme), `src/composables` (shift guard, table real-time updates, currency, toast) and `src/services` (card bridge, payment processor, POS bridge).
- **Data access**: pages call the whitelisted functions with `createResource` or `frappeRequest`; real-time subscriptions use `frappe.realtime`.
- **Development**: from the app root `yarn dev` starts Vite; `yarn build` produces `public/Hotel` and copies the entry page to `www/Hotel.html`.

## Data flow example: a restaurant order

1. The waiter picks a table in Restaurant POS; `restaurant_pos_api` creates a Sales Invoice (class `RestaurantSalesInvoice`), which validates the table and sets each item's kitchen section.
2. The `after_insert` handler `create_kitchen_order_status` writes a **Kitchen Order Status** per section and publishes `new_kitchen_order`; the kitchen and bar screens update.
3. Cooks move the ticket through its statuses; `Kitchen Order Status` `on_update` triggers production and stock workflows.
4. On submit, `RestaurantSalesInvoice` updates the table status and notifies the kitchen; on cancel it frees the table if that was its last order. Both apply to restaurant orders only (`custom_is_restaurant_order`).

## Related pages

- [Hooks and configuration](hooks-and-configuration.md)
- [Extending Hoteli](extending.md)
- [API reference](api-reference.md)
