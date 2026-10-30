---
title: Testing
order: 60
---

Coale POS has two testing layers: Python backend tests using Frappe's test framework, and JavaScript frontend unit tests using Vitest.

## Backend tests

### Test files

All test files live in `coale_pos/api/` alongside the modules they test:

| File | Class | What it tests |
|---|---|---|
| `test_hooks.py` | `TestSessionHooks` | `doc_events` hooks on `POS Opening Entry`, `POS Closing Entry`, and `Sales Invoice` — verifies that `on_submit` and `on_cancel` hooks fire correctly |
| `test_offers.py` | `TestCoalePOSOffer` | Offer engine: `_evaluate_offer`, `_compute_reward`, `apply_offer_to_cart`, `get_offers` — percentage discount, minimum amount gate, free item, buy-X-get-Y |
| `test_offline_integration.py` | (integration) | End-to-end offline sync: creates items/customers/invoices, simulates offline queue, calls `sync_offline_invoices`, validates results |
| `test_performance.py` | (performance) | Query count and response time benchmarks for `get_pos_items` and `create_pos_invoice` |
| `test_session_integration.py` | `TestSessionIntegration` | Full session lifecycle: `get_or_create_opening_entry` → `initialize_pos_session` → create order → `create_pos_closing_entry`. Verifies the closing entry links to the opening entry |
| `test_stock_entry.py` | (stock) | `create_stock_entry` and `apply_stock_entry_action` for Material Receipt and Material Issue types |
| `test_frontend_integration.py` | (integration) | Backend endpoints called by the frontend: `get_pos_profile_details`, `get_payment_methods`, `get_pos_items`, `search_customers`, `create_customer` |

### Test framework

Tests use `frappe.tests.utils.FrappeTestCase` (a `unittest.TestCase` subclass) and `unittest.TestCase` for pure logic. All tests run inside a `frappe.db.begin()` / `frappe.db.rollback()` context automatically managed by `FrappeTestCase`.

### Running backend tests

```bash
cd /Users/mac/ERPNext/<bench>

# Run all coale_pos tests
bench --site <site> run-tests --app coale_pos

# Run a specific test file
bench --site <site> run-tests --app coale_pos --module coale_pos.api.test_hooks

# Run a specific test class or method
bench --site <site> run-tests --app coale_pos \
  --module coale_pos.api.test_session_integration \
  --test TestSessionIntegration.test_session_lifecycle

# With verbose output
bench --site <site> run-tests --app coale_pos -v
```

### Test data setup

Each test class creates its own test records in `setUp` and deletes them in `tearDown`. Common fixtures:

- `test_hooks_user@example.com` (User)
- `Test Hooks Profile` (POS Profile)
- `Test Integration Customer` (Customer)
- `Test Integration Item` (Item, `is_stock_item = 1`, `valuation_rate = 100.0`)

Tests prefix all created records to avoid colliding with existing site data.

### What is NOT tested

The following are not covered by existing tests:

- Biometric auth (WebAuthn requires a real browser)
- Contactless payments (require payment gateway integration)
- eTIMS signing (requires KRA sandbox connectivity)
- The Android client
- Frontend Pinia stores and complex Vue components

---

## Frontend tests

### Test files

Frontend unit tests live alongside the source files they test:

| File | What it tests |
|---|---|
| `src/utils/stockState.test.js` | `stockState.js` — badge level logic (In Stock / Low / Out of Stock) |
| `src/utils/orderStatus.test.js` | `orderStatus.js` — order status label and colour mapping |
| `src/utils/monogram.test.js` | `monogram.js` — customer initials from name |
| `src/utils/errorMessage.test.js` | `errorMessage.js` — API error message extraction from Frappe response |
| `src/utils/catalogColumns.test.js` | `catalogColumns.js` — column preset definitions for the item grid |
| `src/utils/inputClassifier.test.js` | `inputClassifier.js` — keyboard input → barcode vs search-term classifier |
| `src/services/etimsGate.test.js` | `etimsGate.js` — eTIMS signing pre-flight checks |
| `src/services/etimsReprint.test.js` | `etimsReprint.js` — eTIMS receipt reprint helper |

### Test framework

Frontend tests use [Vitest](https://vitest.dev/). Configuration: `frontend/vitest.config.js`.

### Running frontend tests

```bash
cd apps/coale_pos/frontend

# Run all tests
yarn test

# Watch mode (re-runs on file changes)
yarn test --watch

# Coverage report
yarn test --coverage
```

### Coverage gaps

The following are not covered by frontend tests:

- Pinia stores (`pos.js`, `session.js`, `offline.js`, etc.)
- Vue components (`Retail.vue`, `SessionClosingDialog.vue`, etc.)
- `printService.js` and `qzService.js` (require QZ Tray connection)
- `offlineStore.js` (Dexie DB requires IndexedDB environment)

---

## CI

The repository includes a GitHub Actions workflow at `.github/workflows/`. It runs:

1. `bench --site <site> run-tests --app coale_pos` for backend tests.
2. `yarn test` for frontend unit tests.

> **Unverified:** The exact CI configuration was not read. The above is inferred from the `.github/workflows/` directory presence and standard Frappe CI conventions.
