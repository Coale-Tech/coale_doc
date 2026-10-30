---
title: Hold and Resume Orders
order: 70
---

Order Mode lets a sales person build a cart and park it as a draft **Sales Invoice** without collecting payment. A cashier later resumes the order, completes payment, and submits. This is useful for table service, deferred payment, or multi-step service counters.

Order Mode must be enabled (`enable_order_mode = true` in [Coale POS Settings](../reference/coale-pos-settings.md)) before the **Make Order** button appears.

## Creating a pending (held) order

1. Add items to the cart.
2. Optionally select a customer and sales person.
3. Click **Make Order** (visible when `enable_order_mode` is on and the cart has items).

Behind the scenes: `Retail.vue` calls `openMakeOrder()` → `posStore.makeOrder()` → `coale_pos.api.order_api.create_pos_order`. The API:

- Creates a draft `Sales Invoice` with `custom_is_pos_order = 1`, `is_pos = 1`, and `docstatus = 0`.
- Sets `custom_order_created_at` to the current timestamp.
- Saves the optional payment data (if `Allow taking payments when making order` is on).
- Emits a `pos_new_order` realtime event to cashiers with the **POS Cashier** role so the pending orders badge updates without polling.

Permission: `can_create_order` is checked via `coale_pos.api.permission.check_permission`. The user must also have `Sales Invoice` create permission.

---

## Viewing pending orders

When there are outstanding pending orders the clock (⏱) icon in the header shows an amber badge with the count. Click it to open `PendingOrdersList`.

The dialog has two tabs:

### Pending Orders tab

Lists all `custom_is_pos_order = 1` draft invoices for the active POS Profile. Columns:

| Column | Field |
|--------|-------|
| Order name | `name` |
| Customer | `customer_name` |
| Created | `custom_order_created_at` or `creation` |
| Sales person | `custom_created_by_sales_person` (user full name) |
| Amount | `grand_total` |
| Item count | `item_count` |

Each row has three actions: **Edit**, **Finalize**, and **Void**.

### Outstanding tab

Lists submitted `Sales Invoice` records with `outstanding_amount > 0` for the active POS Profile (fetched via `coale_pos.api.pos.get_outstanding_invoices`). Each row shows:
- Amount
- Paid amount
- Outstanding amount

Action: **Complete Payment** opens the payment dialog pre-populated with the outstanding invoice reference.

---

## Resuming (editing) an order

1. Open the Pending Orders dialog (click the clock icon).
2. Find the order. Use the search field to filter by name, customer, or sales person.
3. Click **Edit**. The system:
   - Loads the draft invoice's items back into `posStore.cartItems`.
   - Sets `posStore.customer` from the invoice's customer.
   - Closes the dialog and returns to the retail screen with the cart populated.
4. Modify the cart as needed (add/remove items, change quantities).
5. Click **Checkout** or **Finalize** to complete.

---

## Finalising an order

Click **Finalize** on a pending order row. The Finalize action calls `coale_pos.api.order_api.finalize_order(order_name, payment_data, ...)`. This:

1. Applies tax and validates the draft invoice.
2. Applies any pre-captured payments from the order.
3. Submits the `Sales Invoice` (`docstatus = 1`).
4. Removes the order from the pending list.
5. Opens the receipt/print flow.

If `payment_data` is missing (no prior payment captured) the cashier is taken to the payment dialog first.

---

## Voiding an order

Click **Void** on a pending order row. A confirmation dialog appears:

```
Are you sure you want to void order <name>?
```

Optionally enter a reason. The system calls `coale_pos.api.order_api.void_order(order_name, reason, user)`, which cancels the draft invoice (sets `docstatus = 2` after deleting or crediting). The order disappears from the pending list.

> **Known issue:** The `PendingOrdersList.vue` catches void success by splicing the order from the local `orders.value` array. If the void API call fails due to a server error, the row may disappear from the list while the server record remains. Refresh the dialog (click the 🔄 icon) to re-sync.

---

## Real-time updates

`PendingOrdersList` subscribes to the `pos_new_order` and `pos_order_voided` realtime events via the Frappe WebSocket channel. When another user creates or voids an order, the list updates automatically without requiring a manual refresh. The connection status is shown in the footer: `Connected — updates in real time`.

---

## Permission requirements

| Action | Permission key |
|--------|---------------|
| Create a pending order | `can_create_order` |
| View pending orders | `Sales Invoice` read |
| Finalize an order | `Sales Invoice` write / submit |
| Void an order | Confirmation required; no separate POS permission checked beyond `Sales Invoice` cancel |

---

## Background behaviour

- The pending orders count badge (`pendingOrdersCount`) is loaded in `Retail.vue` via `coale_pos.api.order_api.get_pending_orders` on mount and updated on each `pos_new_order` realtime event.
- Folio-posted orders (with `custom_posted_to_folio` set) are excluded from the pending list to prevent double-finalization.
- The "Edit" flow sets `posStore.returnAgainst = null` to ensure the cart is in normal sale mode (not return mode).

---

## Common errors

| Error | Cause | Fix |
|-------|-------|-----|
| **Make Order** button not visible | `enable_order_mode` is off | Enable in Coale POS Settings |
| "Permission denied" on Make Order | User lacks `can_create_order` or `Sales Invoice` create | Update [POS Role Permission](../reference/pos-role-permission.md) or User Permissions |
| Order not appearing in pending list | Order was created on a different POS Profile | Filter by profile; or check `pos_profile` on the Sales Invoice |
| Void fails silently | Server-side error logged in bench | Check `frappe.log_error` entries; typically a validation failure on the draft |

---

## Related pages

- [Selling at the Counter](selling-at-the-counter.md)
- [Past Orders](past-orders.md)
- [Payments and Split Tender](payments-and-split-tender.md)
- [POS Role Permission](../reference/pos-role-permission.md)
- [Order Mode](order-mode.md)
