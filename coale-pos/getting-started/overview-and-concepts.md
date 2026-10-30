---
title: Overview and concepts
order: 30
---

Coale POS turns a web browser or Android tablet into a retail checkout terminal that continues to work when the internet connection drops. This page explains the terminology and mental model you need before configuring or operating the application.

## Key terms

| Term | Meaning |
|---|---|
| **POS Profile** | An ERPNext record that defines one checkout lane: which warehouse, price list, payment modes, taxes and cashiers belong to it. One profile = one "till". |
| **POS Store** | A Coale POS record that groups one or more POS Profiles under a physical retail location (warehouse, territory, manager, opening/closing times). |
| **POS Section** | A named area within a store (e.g. "Front Counter", "Restaurant", "Drive-Through") that can be assigned to a session for reporting. |
| **POS Session** | An ERPNext `POS Opening Entry` submitted when a cashier starts a shift. All invoices ring against the session. Closed with a `POS Closing Entry`. |
| **POS Role Permission** | A Coale POS record that grants fine-grained cashier-UI permissions to a Frappe role (discounts, returns, gift cards, etc.). |
| **POS Secret Key** | A PIN credential stored for a named POS identity (e.g. "Baraka PIN"). Used on shared terminals to identify which staff member performed a sensitive action. Not the same as the Frappe login password. |
| **Offline sync queue** | An IndexedDB queue of changes made while offline (invoices, opening entries). The service worker drains the queue when connectivity returns. |
| **Global Item Pricing** | A Coale POS feature that calculates minimum, retail and optional maximum selling prices from a purchase cost plus margin rules, then writes the results to ERPNext Item Price records. |
| **Coale POS Offer** | A promotion record that the cart engine evaluates on every change: free item, percentage discount, fixed discount, loyalty points, etc. |
| **KRA eTIMS** | Kenya Revenue Authority Electronic Tax Invoice Management System. When enabled, submitted Sales Invoices are signed by the `kenya_etims_compliance` app before the receipt is printed. |

## The offline model

The cashier UI is built as an offline-first application. On first load (or after a sync) it downloads a snapshot of the item catalogue, customer list, price lists, open session state, and global settings into IndexedDB. Sales are created in IndexedDB first and then queued for upload.

```
Online: IndexedDB ← server snapshot (items, prices, customers, settings)
         │
         └── Cart operations write to IndexedDB
                │
                └── Sync queue → POST to coale_pos.api.offline_sync  (when online)
                                         │
                                         └── Creates Sales Invoice in ERPNext
```

Sync runs automatically every N minutes (configured in **Coale POS Settings → Auto-Sync Interval**) when online, and also on demand from the **Sync** sidebar button. If sync is delayed beyond **Warning After Days**, the UI shows a yellow warning. Beyond **Maximum Offline Days**, a hard stop prevents new sales until connectivity is restored and sync completes.

## The session lifecycle

```
Cashier opens /coale-pos/pos
  └── SelectProfile.vue: choose POS Profile
        └── SessionOpeningDialog.vue: enter opening cash
              └── POS Opening Entry submitted (status: Open)
                    │
                    ├── Ring sales → Sales Invoice (submitted, linked to opening entry)
                    │
                    └── Close session → SessionClosingDialog.vue: count cash, reconcile
                          └── POS Closing Entry submitted
                                └── Opening Entry status: Closed
```

The `validate` hook in `coale_pos.api.session_management.link_invoice_to_session` writes `custom_pos_opening_entry` and `custom_pos_session_id` on every submitted Sales Invoice, linking it to the active session.

## Dual-surface architecture

| Surface | Path | Tech |
|---|---|---|
| Cashier UI | `/coale-pos/*` | Vue 3, Pinia, Vite, frappe-ui, Tailwind |
| Desk | `/app/*` | Standard Frappe Desk |
| Android client | Standalone APK | Kotlin, same API |

The Vue SPA is served from the Frappe `www/` route defined in `coale_pos/www/coale-pos.html`. All three surfaces call the same whitelisted Python API endpoints under `coale_pos.api.*`.

## Payment methods

The cashier UI supports: Cash, Card, M-Pesa, QR/NFC, Gift Card, Store Credit, Customer Credit, and Loyalty Points redemption. Multiple payment modes can be combined in one transaction (split tender). The payment methods visible in the UI come from the **Mode of Payment** entries linked on the active POS Profile.
