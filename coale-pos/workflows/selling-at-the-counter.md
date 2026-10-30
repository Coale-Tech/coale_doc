---
title: Selling at the Counter
order: 10
---

The Retail POS screen is the primary workspace for a cashier. It opens automatically after a session is started and stays open for the duration of the shift. This page tours every region of the screen and explains how to move from an empty cart to a ready-to-pay order.

![Retail POS main screen with cart items](../images/selling-at-counter-05-with-cart.png)

## Prerequisites

- A POS Session must be open. See [Opening a Session](opening-a-session.md).
- The user must hold the **POS Cashier** or **System Manager** role.

---

## Screen layout

The screen is divided into three columns on desktop (≥ 1024 px wide). On tablet or phone the cart moves into a bottom sheet.

| Column | CSS selector | Purpose |
|--------|-------------|---------|
| Products (left, flexible) | `pos-col-products` | Catalogue, search bar, category chips |
| Cart (right, 33 vw, min 360 px) | `pos-col-cart` | Customer, items, totals, checkout |
| Pricing panel (optional) | `pos-col-pricing` | Live price matrix, enabled by the `$` button in the header |

---

## Header

![Topbar with all action buttons](../images/selling-at-counter-06-topbar.png)

The header bar (`data-pos="topbar"`) is always visible and changes with the current mode.

| Element | Visible when | Action |
|---------|-------------|--------|
| **Retail POS** title | Always | Changes to **Return POS** or **Exchange POS** in return/exchange flows |
| Profile badge (e.g. `Smoketest POS Profile`) | Session open | Read-only; shows the active POS Profile |
| **Session Active** green badge | Session open | Pulses to confirm the opening entry is live |
| **Return Mode** / **Exchange Mode** badge | In return or exchange flow | Red (return) or blue (exchange) |
| Clock icon + count badge | Cashier role AND pending orders exist | Opens the [Pending Orders](hold-and-resume-orders.md) dialog |
| History icon | `can_view_past_orders` permission | Opens the [Past Orders](past-orders.md) panel |
| Rotate-CCW icon | `can_process_return` permission | Toggles return mode on/off |
| `$` icon | `show_pricing_panel` setting AND desktop | Toggles the pricing panel column |
| `⋯` (more) menu | Always | Sync status, Refresh items, Settings, mobile nav items, Close session |

The **Close session** item in the `⋯` menu is only visible to users with the `can_close_session` permission.

---

## Products section

### Search and barcode input

```
┌──────────────────────────────────────────┬──────────┬────┐
│ 🔍 Scan barcode or search products…      │ Search   │ 📷 │
└──────────────────────────────────────────┴──────────┴────┘
                                            Filters  🔄  ▦ ≡
```

The search bar is `BarcodeScanner.vue`. It serves both human typing and hardware barcode scanners in the same field. See [Item Search and Barcode Scanning](item-search-and-barcode-scanning.md) for full details.

- **Search button**: forces a server-side search for the current text.
- **Camera (📷) button**: opens the `html5-qrcode` camera scanner overlay. Hidden when `enable_camera_scanner` is `false` in Coale POS Settings.
- **Filters button**: expands the `POSListView` filter panel (min price, max price, category, availability).
- **Refresh (🔄) button**: clears and reloads the item list from the server.
- **Grid (▦) / List (≡) toggle**: switches between grid cards and the dense table view. The selection is remembered per device.

### Category chips

Below the search bar is a horizontally scrollable row of chip buttons (`data-pos="chip-row"`). The first chip is always **All Items**; the remaining chips come from `posStore.itemGroups`.

Clicking a chip sets `selectedGroup`, which filters `filteredItems` on the client. The server-side group filter (`item_group` parameter in `coale_pos.api.pos.get_pos_items`) is applied only when loading the full item list, not during a search.

![Category chips with Groceries selected](../images/selling-at-counter-04-category-filter.png)

### List view

The default view (`catalog-table`) is a virtualised table rendered by `POSListView.vue`. Columns depend on the `catalogColumns` store setting. Default columns visible at 1440 px:

| Column | Key | Notes |
|--------|-----|-------|
| Item Code | `item_code` | Hidden on mobile |
| Item Name | `item_name` | Always visible |
| Warehouse | `warehouse` | Multi-warehouse items show a layers icon and count |
| Stock | `stock` | `StockBadge` component: In stock / Low stock / Out of stock |
| Price | `price` | Formatted with the POS currency |

Click (or press Enter/Space) on any row to add one unit to the cart. Out-of-stock items are dimmed (`opacity-50`) but still clickable (behaviour is controlled by the **Allow Negative Stock** setting on the POS Profile's warehouse).

### Grid view

Click the `▦` toggle to switch to the grid card layout. Each card shows an item image (if set), name, and price. The same click-to-add behaviour applies.

![Grid view of product catalogue](../images/selling-at-counter-03-grid-view.png)

### Item loading and pagination

Items load in pages of 50 (`PAGE_SIZE`) via `coale_pos.api.pos.get_pos_items`. A "load more" trigger fires when the user scrolls to the bottom of the virtualised list. Results are cached in IndexedDB for offline use via `dbHelpers.cacheItems`.

---

## Cart panel

![Cart panel with items, customer, and totals](../images/selling-at-counter-07-cart-panel.png)

The cart panel (`data-pos="cart-panel"`) occupies the right third of the screen. It is always visible on desktop; on mobile it opens as a bottom sheet.

### Customer and Sold by row

Below the cart header, a two-column row holds:
- **Customer** (2/3 width): `CustomerSelectorInline.vue` — see [Customers and Sales People](customers-and-sales-people.md).
- **Sold by** (1/3 width): `SalesPersonSelector.vue` — dropdown populated from `posStore.salesPersons`.

### Cart items

Each item is wrapped in `SwipeableCartItem.vue` (swipe left on touch to delete) and renders `CartItem.vue`. The `CartItem` exposes:
- Quantity stepper (− / +) or a direct number input.
- Item-level discount input.
- Remove button.

The header shows the total item count. A **Clear** button on the right empties the entire cart (requires confirmation via `frappe.confirm`).

### Return mode inline panel

When return mode is active, an orange panel appears at the top of the cart. It shows:
- The source invoice reference (e.g. `ACC-SINV-2026-00031`).
- A **Refund / Exchange** toggle (only after a source invoice is linked).
- A policy warning if the return window has passed.
- A text field for the return reason (required before the checkout button becomes active).

### Totals area

| Line | Shown when |
|------|-----------|
| Subtotal | Always (when items present) |
| Discount | Manual discount is applied |
| Original Discount | In return flow, mirrors the source invoice discount |
| Tax | `posStore.taxAmount > 0` |
| **Total** | Always |

The total font is 3xl/semibold to be readable from a distance.

### Action buttons

- **Make Order**: visible when `enable_order_mode` is on. Creates a draft Sales Invoice (custom `custom_is_pos_order = 1`) via `coale_pos.api.order_api.create_pos_order`. The button is the primary action when `canDirectCheckout` is false.
- **Checkout** / **Direct Checkout**: opens the `PaymentDialog`. Disabled when the cart is empty or (in return flow) no return reason is entered.
- **Process Return** / **Process Exchange**: label changes based on the active flow.

### Link row

Below the action buttons a row of ghost-blue buttons toggles expandable panels inside the cart:

| Button | Panel | Component |
|--------|-------|-----------|
| **Discount** | Manual discount input | `ManualDiscountInput.vue` |
| **Coupon** | Coupon code + active offers | `CouponInput.vue` + `OfferSelector.vue` |
| **Loyalty** | Loyalty points panel | `LoyaltyPanel.vue` |
| **Details** | Custom invoice fields | `CustomFieldsPanel.vue` |

The **Loyalty** and **Details** buttons appear only when the corresponding features are enabled in [Coale POS Settings](../reference/coale-pos-settings.md).

---

## Opening checkout

Click **Checkout** (or **Direct Checkout**). The `PaymentDialog` opens. At this point no Sales Invoice has been submitted; the cart is still editable if you close the dialog. See [Payments and Split Tender](payments-and-split-tender.md) for the full payment flow.

---

## Background behaviour

- `loadItems()` is called on mount, on group change, and when **Refresh items** is clicked. Results are stored in `items.value` and also written to IndexedDB.
- When offline (`offlineStore.isOnline === false`), items come from `dbHelpers.getItems()` (IndexedDB).
- `posStore.cartItems` is the reactive source of truth for the cart. Adding an item calls `posStore.addToCart(item)`.
- The `BroadcastChannel('coale-pos-customer-display')` is written to on every cart change so the [Customer Display](customer-display.md) stays in sync.
- Authentication expiry (`auth_timeout_minutes` setting) is checked via a reactive 1-second interval clock (`nowTick`). When the secret-key authentication expires, `authenticatedUser` is cleared automatically.

---

## Verifying it works

1. Add an item — the cart total updates immediately.
2. Remove the item — the cart empties and the **Checkout** button disables.
3. Navigate away (e.g. to **Sync**) and back — the cart is preserved in `posStore` (Pinia state, not persisted across full page reloads).

---

## Common errors

| Error | Cause | Fix |
|-------|-------|-----|
| "No items found" in catalogue | No items match the active group/search, or item list failed to load | Click **Refresh items** or check the POS Profile's warehouse and price list |
| Checkout button disabled with items in cart | In return flow and return reason is blank | Enter a return reason in the orange panel |
| "Failed to load items" toast | Server error or network loss | Check bench logs; in offline mode, cached items will load instead |

---

## Related pages

- [Item Search and Barcode Scanning](item-search-and-barcode-scanning.md)
- [Customers and Sales People](customers-and-sales-people.md)
- [Payments and Split Tender](payments-and-split-tender.md)
- [Opening a Session](opening-a-session.md)
- [Coale POS Settings](../reference/coale-pos-settings.md)
