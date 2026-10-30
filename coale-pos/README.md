---
title: Coale POS
order: 10
---

Coale POS is an offline-first point-of-sale application for Frappe/ERPNext. It runs as a Progressive Web App (PWA) in the browser, keeps selling when connectivity drops, and syncs automatically when it returns. A companion Android client mirrors the same experience on tablets and phones.

The application has two surfaces: the **cashier UI** (a Vue SPA at `/coale-pos/pos`) and the **Desk side** (standard Frappe forms for configuration, reports and monitoring). Both surfaces share the same ERPNext database; the cashier UI talks to the server through a whitelisted REST API and maintains a local IndexedDB mirror for offline use.

## Who this is for

| User | Primary surface | Typical tasks |
|---|---|---|
| **Cashier** | Cashier UI (`/coale-pos/pos`) | Ring sales, accept payments, print receipts, process returns |
| **Sales person** | Cashier UI | Create orders, apply promotions, look up customers |
| **Store manager** | Cashier UI + Desk | Open/close sessions, approve discounts and returns, view reports |
| **Back-office / sysadmin** | Desk | Configure POS profiles, create offers, manage users and permissions |

## Architecture at a glance

```
Browser / Android client
  └── Vue 3 SPA (Vite build, frappe-ui components)
        ├── Pinia stores (pos.js, session.js, offline.js, pricing.js, loyalty.js …)
        ├── IndexedDB (offlineStore.js) — item catalogue, cart, sync queue
        └── Service Worker (sw.js) — background sync, cache
              │
              │  HTTPS / WebSocket
              ▼
Frappe backend (Python)
  ├── coale_pos.api.*  — whitelisted endpoints for checkout, sync, auth, settings
  ├── coale_pos.coale_pos.doctype.*  — DocTypes: POS Store, POS Section,
  │     POS Role Permission, POS Secret Key, POS Auth Log, Coale POS Settings,
  │     Global Item Pricing, Gift Card, Store Credit, Coale POS Offer, …
  └── ERPNext DocTypes — Sales Invoice, POS Opening/Closing Entry, Item, Customer …
```

The frontend is built once (`yarn build` in `apps/coale_pos/frontend`) and served as static assets. It uses the standard Frappe session cookie for authentication; no separate token is needed.

## Feature matrix

| Feature | Configurable | Built-in default |
|---|---|---|
| Offline selling with auto-sync | Enabled/disabled per POS Profile and globally | On |
| Barcode scanning (keyboard wedge) | Enabled/disabled in Coale POS Settings and per POS Profile | On |
| Camera barcode scanner | Enabled/disabled | On |
| Thermal / QZ Tray printing | Per POS Profile | Browser print |
| eTIMS invoice signing (Kenya) | Enabled in Coale POS Settings + per POS Profile | Off |
| AI product recommendations | API key + model selection | Off |
| Cashier PIN authentication | Enabled globally; per-operation granularity | Off |
| Biometric (WebAuthn) authentication | Per POS Secret Key record | Off |
| Global Item Pricing (cost-based price calculation) | Enabled globally; price lists configured | On |
| Territory-based price lists | Child table on Territory DocType | None |
| Order mode (create before payment) | Enabled globally; roles configured | Off |
| Gift cards | Issuing, redemption, top-up | Available; no extra config |
| Store credit | Issue on return, redeem as payment | Available |
| Loyalty points | Linked to ERPNext Loyalty Program | Depends on profile |
| POS Offers (promotions) | Fully configurable per Coale POS Offer | None by default |
| Kiosk / self-checkout mode | Route `/coale-pos/kiosk` | Available |
| Customer display (second screen) | Route `/coale-pos/customer-display` | Available |
| Returns and exchanges | Via past orders panel | Always available |
| Hold/resume orders | Via draft orders | Always available |
| Stock alerts | Configured per item/warehouse | Always available |
| Stock entry from POS | Route `/coale-pos/pos/stock` | Available to managers |
| Approval workflow (discount / return) | Frappe Workflow on Sales Invoice | Bundled |

## Page map

### Getting started

- [Overview and concepts](./getting-started/overview-and-concepts.md) — key terms, data flow, offline model
- [Installation](./getting-started/installation.md) — bench install, frontend build, PWA install, Android client
- [First-run checklist](./getting-started/first-run-checklist.md) — everything to verify before going live
- [Roles and permissions](./getting-started/roles-and-permissions.md) — POS Cashier, POS Sales Person, POS Manager, POS Role Permission, `has_app_permission`
- [POS Profiles and Stores](./getting-started/pos-profiles-and-stores.md) — POS Profile custom fields, POS Store, POS Section, profile selection screen
- [Cashier authentication](./getting-started/cashier-authentication.md) — Frappe login, PIN pad, biometric, auth timeout, POS Auth Log

### Workflows — Selling

- [Selling at the counter](./workflows/selling-at-the-counter.md)
- [Item search and barcode scanning](./workflows/item-search-and-barcode-scanning.md)
- [Customers and sales people](./workflows/customers-and-sales-people.md)
- [Manual discounts](./workflows/manual-discounts.md)
- [Payments and split tender](./workflows/payments-and-split-tender.md)
- [Receipts and printing](./workflows/receipts-and-printing.md)
- [Hold and resume orders](./workflows/hold-and-resume-orders.md)
- [Returns and exchanges](./workflows/returns-and-exchanges.md)
- [Past orders](./workflows/past-orders.md)
- [Kiosk mode](./workflows/kiosk-mode.md)
- [Customer display](./workflows/customer-display.md)

### Workflows — Promotions

- [Offers and coupons](./workflows/offers-and-coupons.md)
- [Gift cards](./workflows/gift-cards.md)
- [Store and customer credit](./workflows/store-and-customer-credit.md)
- [Loyalty points](./workflows/loyalty-points.md)
- [Global item pricing](./workflows/global-item-pricing.md)
- [Pricing rules and price lists](./workflows/pricing-rules-and-price-lists.md)

### Workflows — Operations

- [Opening a session](./workflows/opening-a-session.md)
- [Closing a session](./workflows/closing-a-session.md)
- [Stock from the POS](./workflows/stock-from-the-pos.md)
- [Stock alerts](./workflows/stock-alerts.md)
- [Approvals](./workflows/approvals.md)
- [Offline mode and sync](./workflows/offline-mode-and-sync.md)
- [Hardware and IoT devices](./workflows/hardware-and-iot-devices.md)
- [Order mode](./workflows/order-mode.md)
- [AI recommendations](./workflows/ai-recommendations.md)

### Workflows — eTIMS (Kenya)

- [Enabling eTIMS](./workflows/enabling-etims.md)
- [eTIMS signing at checkout](./workflows/etims-signing-at-checkout.md)
- [eTIMS receipts and reprints](./workflows/etims-receipts-and-reprints.md)
- [eTIMS troubleshooting](./workflows/etims-troubleshooting.md)

### Reference

- [Reference index](./reference/README.md)
- [Coale POS Settings](./reference/coale-pos-settings.md) — global settings, all fields
- [POS Store](./reference/pos-store.md)
- [POS Section](./reference/pos-section.md)
- [POS Role Permission](./reference/pos-role-permission.md)
- [POS Secret Key](./reference/pos-secret-key.md)
- [POS Auth Log](./reference/pos-auth-log.md)
- [Territory Price Lists](./reference/territory-price-lists.md)
- [Custom fields on stock DocTypes](./reference/custom-fields-on-stock-doctypes.md)
- [Coale POS Offer](./reference/coale-pos-offer.md)
- [Gift Card](./reference/gift-card.md)
- [Gift Card Transaction](./reference/gift-card-transaction.md)
- [Store Credit](./reference/store-credit.md)
- [Global Item Pricing](./reference/global-item-pricing.md)
- [Offline Sync Log](./reference/offline-sync-log.md)
- [Stock Alert](./reference/stock-alert.md)
- [IoT Device](./reference/iot-device.md)
- [eTIMS fields](./reference/etims-fields.md)

### Reports

- [Reports index](./reports/README.md)
- [POS Daily Sales Summary](./reports/pos-daily-sales-summary.md)
- [POS Hourly Trends](./reports/pos-hourly-trends.md)
- [POS Item Sales](./reports/pos-item-sales.md)
- [POS Payment Analysis](./reports/pos-payment-analysis.md)
- [POS Sales by Profile](./reports/pos-sales-by-profile.md)
- [POS Session Reconciliation](./reports/pos-session-reconciliation.md)

### Administration

- [Administration index](./administration/README.md)
- [Scheduled jobs](./administration/scheduled-jobs.md)
- [Notifications](./administration/notifications.md)
- [Activity log](./administration/activity-log.md)
- [Android client](./administration/android-client.md)
- [Upgrading](./administration/upgrading.md)
- [Troubleshooting](./administration/troubleshooting.md)

### Developer

- [Developer index](./developer/README.md)
- [Architecture](./developer/architecture.md)
- [Hooks](./developer/hooks.md)
- [Frontend](./developer/frontend.md)
- [Offline architecture](./developer/offline-architecture.md)
- [API reference](./developer/api-reference.md)
- [Testing](./developer/testing.md)
- [Extending](./developer/extending.md)

## License

GNU General Public License v3.0. See `license.txt` in the app repository.
