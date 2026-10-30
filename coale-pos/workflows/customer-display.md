---
title: Customer Display
order: 110
---

The Customer Display is a second-screen page (`/coale-pos/customer-display`) that shows the customer what is in the cart during checkout. It runs in its own browser tab or window (typically on a second monitor or a small screen mounted at the counter facing the customer).

![Customer Display idle welcome screen](../images/customer-display-01-idle.png)

## How it works

The Customer Display receives cart updates via the **Web `BroadcastChannel` API** (`BroadcastChannel('coale-pos-customer-display')`). Both the Retail POS tab and the Customer Display tab must be open in the same browser on the same device (or in two windows on the same profile). Cross-device sync is not supported — the `BroadcastChannel` is a local browser API.

The Retail POS sends messages to the channel on every cart change. The Customer Display listens and updates its UI in real time.

---

## States

### Idle (no items in cart)

```
idle = cartItems.length === 0 && paymentStatus === ''
```

Displayed as a full-screen gradient background with:
- A large shopping-bag icon.
- **Welcome** heading.
- Store name (or "Coale POS" if not set).
- Current time.
- "Your items will appear here during checkout."

### Active (cart has items)

The idle screen is replaced by:
- **Header**: store name, item count.
- **Cart items list**: each item shows its image (or a package icon), name, unit price × quantity, and line total. New items flash with a blue ring animation for 1.5 seconds.
- **Footer totals**: discount (if any), tax (if any), and the **Grand Total** in large `text-5xl-bold text-ink-blue-6`.

### Payment processing

When the cashier opens the payment dialog, the Retail POS sends `{ type: 'payment-processing' }`. A dark overlay appears:

```
⟳  Processing Payment...
   Please wait
```

### Payment complete

After the invoice is submitted, the Retail POS sends `{ type: 'payment-complete' }`. A success overlay appears for 5 seconds:

```
✓  Thank You!
   Your payment was successful
```

The cart then clears and the display returns to idle.

---

## Message protocol

All messages use `BroadcastChannel.postMessage({ type, data })`.

| `type` | `data` | Effect |
|--------|--------|--------|
| `cart-update` | `{ items: [], totals: { grandTotal, subtotal, tax, discount, totalItems, currency } }` | Updates item list and totals; marks new items for highlight animation |
| `cart-clear` | — | Clears items and resets totals to zero |
| `payment-processing` | — | Shows "Processing Payment" overlay |
| `payment-complete` | — | Shows "Thank You" overlay; clears cart after 5 s |
| `store-info` | `{ name, currency }` | Sets the store name and display currency |

The `store-info` message is sent by the Retail POS on mount so the display shows the correct company name immediately.

---

## Setting up the second screen

1. Connect a second monitor to the cashier workstation.
2. Open a new browser window and move it to the second screen.
3. Navigate to `http://<your-site>/coale-pos/customer-display`.
4. Log in (or use the same browser profile that is already logged in).
5. The display shows the idle "Welcome" screen.

Switch to the first screen. Open the Retail POS (`/coale-pos/pos`) and start a session. Add items to the cart — the Customer Display updates automatically.

**Full-screen tip**: Press F11 in the Customer Display window to hide the browser chrome and show only the display UI.

---

## Background behaviour

- `initBroadcastChannel()` is called in `onMounted`. It attaches `channel.onmessage` and handles the four message types.
- New items are identified by comparing `item_code` values between the previous and incoming cart arrays. New codes have `_isNew: true` for 1.5 seconds.
- The clock (`currentTime`) updates every second via `setInterval`.
- On `onUnmounted`, the interval is cleared and `channel.close()` is called.

---

## Limitations

| Limitation | Notes |
|-----------|-------|
| Same browser / device only | `BroadcastChannel` does not cross device boundaries. For cross-device display, a WebSocket-based push would be required (not implemented). |
| No authentication check | The Customer Display page renders if any user is logged in, or even if the session is expired (the cart simply stays empty). |
| No offline state | The display shows whatever was last broadcast; it does not independently contact the server. |

---

## Common errors

| Error | Cause | Fix |
|-------|-------|-----|
| Display stays on idle even after adding items | The POS tab and Customer Display tab are not in the same browser profile | Move both tabs to the same Chrome profile |
| Store name shows "Coale POS" instead of the company | `store-info` message not sent | Reload both tabs; the Retail POS sends `store-info` on mount |
| Time is wrong | Browser time zone mismatch | Correct the OS time zone; the display uses `toLocaleTimeString` with the local system clock |

---

## Related pages

- [Selling at the Counter](selling-at-the-counter.md)
- [Kiosk Mode](kiosk-mode.md)
- [Opening a Session](opening-a-session.md)
