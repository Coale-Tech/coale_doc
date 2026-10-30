---
title: Kiosk Mode
order: 100
---

Kiosk Mode is a customer-facing self-checkout interface. It presents a simplified four-step flow (Scan, Review, Pay, Done) designed to run unattended on a touchscreen terminal. The route is `/coale-pos/kiosk`.

![Kiosk mode main screen showing step indicators and product browse](../images/kiosk-01-main.png)

## Prerequisites

- A POS Session must already be open from the Retail POS (the kiosk shares the same `posStore` state).
- The kiosk page uses the `useRouter` Vue navigation. Navigate to it by using the in-app URL `/coale-pos/kiosk` — either via the POS Rail sidebar or by opening the full URL directly.
- The device should be dedicated to kiosk use: set the browser to full-screen kiosk mode (F11 or browser kiosk flag) and configure the operating system to prevent the customer from closing the browser.

---

## Header

The kiosk header (`bg-surface-base`) is always visible and shows:

| Element | Purpose |
|---------|---------|
| Cart icon + **Self-Checkout** title | Identity |
| **Call Attendant** button (amber) | Sends a realtime alert to cashiers |
| Lock icon | Opens the staff exit prompt |

---

## Step 1: Scan and Browse

The initial step (`currentStep = 'scan'`) shows:
- A `BarcodeScanner.vue` input at the top for scanning items.
- A horizontally scrollable **All Categories / item group** chip row.
- A grid or list product catalogue (same data as the Retail POS, loaded from `posStore`).

### Adding items

- Scan a barcode → item is added to the cart immediately.
- Tap a product card → item is added.

Items are displayed with their image, name, stock UOM, and price. Tapping an item with serialised or batched stock opens the same `SerialBatchSelector.vue` as the retail screen.

---

## Step 2: Review Cart

Click **Review Cart** in the step indicator (or when the cart is non-empty the next button progresses to this step).

The review screen shows:
- The full cart in a list layout.
- Quantity steppers per line item.
- Subtotal, tax, discount, and **Grand Total**.
- **Back to Browse** and **Proceed to Payment** buttons.

---

## Step 3: Payment

The payment step shows the supported payment methods from the POS Profile. The customer selects a method and either:
- Pays by card via a connected payment terminal (NFC / contactless).
- Pays by QR code (scanned with their phone).
- If cash is enabled, a "Call Attendant" prompt is shown because the kiosk cannot handle cash by itself.

On successful payment the kiosk calls `coale_pos.api.pos.submit_pos_invoice` (the same endpoint as the retail flow) and advances to the Done step.

---

## Step 4: Complete (Done)

A success message is displayed with the invoice number and total. A countdown (`resetCountdown`) from 15 seconds resets the kiosk to Step 1 automatically. The customer can also tap **Start Over** to reset immediately.

---

## Call Attendant

The **Call Attendant** button calls `coale_pos.api.order_api.call_attendant(pos_profile)`:
- Emits the `pos_attendant_called` realtime event to all users in the `cashier_role` configured in Coale POS Settings (default: `POS Cashier`).
- Cashiers see a notification in the Retail POS.
- `attendantCalled.value` is set to `true` and the button shows "Attendant Called" for 3 seconds to prevent double-taps.

---

## Inactivity timeout

If the customer does not interact for 2 minutes (`INACTIVITY_TIMEOUT_MS = 120000 ms`), the kiosk resets:
- Cart is cleared.
- Step reverts to `scan`.
- A warning countdown is shown in the final 30 seconds.

Activity events that reset the timer: `touchstart`, `click`, `keydown`, `mousemove`.

---

## Exit kiosk (staff only)

Click the lock icon (🔒) in the header to open the staff exit prompt. The cashier enters a PIN. The PIN is validated against the [POS Secret Key](../reference/pos-secret-key.md) for the active POS Profile. On success the Vue router navigates to the Retail POS (`/pos`).

---

## Offline behaviour

The kiosk shows a calm offline indicator (not the technical `OfflineStatusBar` from the retail screen):
- **No connection**: amber banner — "You're offline. You can still shop — purchases will sync automatically."
- **Pending syncs while online**: blue banner — "Syncing N pending sales…"

Sales made while offline are stored in IndexedDB and synced on reconnection, the same as the retail POS. See [Offline Mode and Sync](offline-mode-and-sync.md).

---

## Putting it on a dedicated screen

1. On the cashier's workstation, open a new browser window (separate Chrome profile recommended).
2. Navigate to `http://<your-site>/coale-pos/kiosk`.
3. Log in as a dedicated kiosk user (must have POS Cashier role and be listed on the POS Profile).
4. Press **F11** or use `--kiosk` Chrome flag to enter full-screen.
5. Point the display at a wall-mounted or counter-mounted touchscreen.

> The kiosk does **not** open its own POS session — it shares the session opened by the Retail POS on the same browser profile. Open the session from the Retail POS first, then navigate to `/kiosk`.

---

## Background behaviour

- `KioskMode.vue` imports `usePosStore` and `useSessionStore` — the same stores as the Retail POS.
- Items load from `posStore` (already cached); no separate item fetch.
- The cart is `posStore.cartItems` — modifications in kiosk mode affect the shared store.
- `resetCountdown` is a 1-second interval; when it hits 0, `resetKiosk()` clears the cart and resets the step.

---

## Common errors

| Error | Cause | Fix |
|-------|-------|-----|
| Kiosk redirects to Select Profile | No POS session is open | Open a session from the Retail POS first |
| Product catalogue is empty | Items failed to load or no items in the POS Profile's price list | Reload from Retail POS; check POS Profile warehouse and price list |
| Exit PIN rejected | Secret key is not configured or does not match | Configure a [POS Secret Key](../reference/pos-secret-key.md) in Desk |
| Inactivity reset fires too quickly | Default is 120 s; user stayed idle | Expected behaviour; adjust `INACTIVITY_TIMEOUT_MS` in source if needed |

---

## Related pages

- [Opening a Session](opening-a-session.md)
- [Offline Mode and Sync](offline-mode-and-sync.md)
- [POS Secret Key](../reference/pos-secret-key.md)
- [Customer Display](customer-display.md)
