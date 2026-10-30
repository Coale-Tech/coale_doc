---
title: Workflows
order: 30
---

This section walks through every user-facing business process in Coale POS from a cashier's perspective. Each page provides numbered, reproducible steps with exact UI labels, background behaviour, verification steps, and known errors.

## Selling

| Page | What it covers |
|------|---------------|
| [Selling at the Counter](selling-at-the-counter.md) | Full cashier screen tour: header badges, product catalogue, grid vs list view, category chips, cart panel, totals, and how to reach the checkout |
| [Item Search and Barcode Scanning](item-search-and-barcode-scanning.md) | Typed search with server-side debounce, hardware scanner burst detection, camera scan via `BarcodeScanner.vue`, serial/batch selection, and barcode-to-item resolution |
| [Customers and Sales People](customers-and-sales-people.md) | Inline customer selector, quick-create form, customer groups and stats, and the sales person dropdown |
| [Manual Discounts](manual-discounts.md) | Percentage and flat-amount cart discounts via `ManualDiscountInput`, validation rules, and how discounts interact with item-level pricing |
| [Payments and Split Tender](payments-and-split-tender.md) | `PaymentDialog` walkthrough: selecting payment methods, number pad, split tender, overpayment credit, change, tip, store credit, gift cards, and contactless / QR payments |
| [Receipts and Printing](receipts-and-printing.md) | Print methods (Browser, QZ Tray, Thermal), auto-print setting, `PrinterSettingsDialog`, email and SMS dispatch, `ReceiptSendDialog`, and the `api/print.py` endpoints |
| [Hold and Resume Orders](hold-and-resume-orders.md) | Creating a pending (draft) order via **Make Order**, the `PendingOrdersList` dialog, resuming, finalising, and voiding held orders |
| [Returns and Exchanges](returns-and-exchanges.md) | Entering return mode, selecting a source invoice, inline return reason, refund vs exchange toggle, `exchange.py` settlement, credit-note creation, and store-credit surplus |
| [Past Orders](past-orders.md) | `PastOrdersPanel` filters (status, date range, search), column layout, per-row actions (Print, Reorder, Return), and paging |
| [Kiosk Mode](kiosk-mode.md) | Self-checkout route `/coale-pos/kiosk`, four-step flow, Call Attendant realtime signal, exit PIN, and inactivity timeout |
| [Customer Display](customer-display.md) | Second-screen route `/coale-pos/customer-display`, `BroadcastChannel` cart sync, idle / active / payment-complete states |

## Promotions and Pricing

| Page | What it covers |
|------|---------------|
| [Offers and Coupons](offers-and-coupons.md) | Applying coupon codes and selecting active offers at checkout |
| [Gift Cards](gift-cards.md) | Issuing, redeeming, and checking the balance of a gift card |
| [Store and Customer Credit](store-and-customer-credit.md) | Store credit issuance, redemption in the payment dialog, and the overpayment credit flow |
| [Loyalty Points](loyalty-points.md) | Earning and redeeming loyalty points at the POS |
| [Global Item Pricing](global-item-pricing.md) | Fixed per-item price overrides that bypass the price list |
| [Pricing Rules and Price Lists](pricing-rules-and-price-lists.md) | How territory price lists and ERPNext pricing rules interact with the POS |

## Operations

| Page | What it covers |
|------|---------------|
| [Opening a Session](opening-a-session.md) | Selecting a POS Profile, starting the opening entry, and the initial sync |
| [Closing a Session](closing-a-session.md) | Counting cash, reconciling expected vs actual, and submitting the closing entry |
| [Stock from the POS](stock-from-the-pos.md) | Creating stock adjustments and transfers from within the POS |
| [Stock Alerts](stock-alerts.md) | Configuring low-stock thresholds and how alerts surface to cashiers |
| [Approvals](approvals.md) | Manager-only approval queue for discounts and other gated actions |
| [Offline Mode and Sync](offline-mode-and-sync.md) | How the POS detects connectivity loss, saves sales to IndexedDB, and syncs when back online |
| [Hardware and IoT Devices](hardware-and-iot-devices.md) | Configuring receipt printers, barcode readers, cash drawers, and payment terminals |
| [Order Mode](order-mode.md) | Using **Make Order** for table service or deferred payment scenarios |
| [AI Recommendations](ai-recommendations.md) | How the ML recommendation engine surfaces related items in the cart |

## eTIMS

| Page | What it covers |
|------|---------------|
| [Enabling eTIMS](enabling-etims.md) | Activating KRA eTIMS signing on a POS Profile |
| [eTIMS Signing at Checkout](etims-signing-at-checkout.md) | What happens between payment and receipt when `custom_enable_etims_signing` is on |
| [eTIMS Receipts and Reprints](etims-receipts-and-reprints.md) | Reading the KRA invoice number, QR code, and how to reprint a signed receipt |
| [eTIMS Troubleshooting](etims-troubleshooting.md) | Common eTIMS signing failures, the provisional reprint queue, and recovery steps |
