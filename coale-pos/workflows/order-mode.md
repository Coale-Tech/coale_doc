---
title: Order Mode
order: 290
---

Order Mode separates the act of taking a customer's order from the act of collecting payment. It is designed for venues where a sales person builds the cart and a cashier finalises it: restaurants, service desks, hotel front desks, and similar environments.

When Order Mode is off the POS works in the traditional way: build the cart, pay, done. When Order Mode is on, an additional step — **create order** — inserts a draft Sales Invoice ("POS order") that a cashier picks up and finalises later.

## Enabling Order Mode

1. Go to **Desk → Coale POS Settings**.
2. In the **Order Management Settings** section set **Enable Order Mode** to checked.
3. Save.

![Coale POS Settings — Order Management section](../images/order-mode-01-settings.png)

The full field list for this section:

| Field | Default | Description |
|---|---|---|
| `enable_order_mode` | Off | Master switch. When on, the POS shows an **Order** button alongside (or instead of) the checkout button. |
| `sales_person_role` | `POS Sales Person` | Frappe Role that may create orders (`can_create_order` capability check). |
| `cashier_role` | `POS Cashier` | Frappe Role that may finalise orders. |
| `enable_order_notifications` | On | When an order is created, fire a `pos_new_order` realtime event to all users holding `cashier_role`. |
| `allow_payment_on_order` | Off | Open the payment dialog when creating an order so mode-of-payment and amount are pre-captured on the draft. |
| `auto_print_receipt_on_submit` | On | Print the receipt automatically when the invoice is submitted. |
| `enable_order_printing` | On | Print an order ticket when an order is created (visible only when Order Mode is on). |
| `order_print_format` | — | Print Format to use for the order ticket. |

> These fields are visible only when `enable_order_mode` is checked (`depends_on` rules on the Settings DocType).

## How Order Mode changes the POS UI

When `enable_order_mode = 1` the main Retail screen shows an **Order** button (in addition to the standard **Pay** button). The **Past Orders** panel lists open draft orders.

## Creating an order

A sales person builds the cart normally (add items, select customer, apply discounts), then clicks **Order** instead of **Pay**.

The front-end calls `coale_pos.api.order_api.create_pos_order`:

```python
create_pos_order(customer, items, pos_profile, pos_opening_entry, sales_person, print_order, payment_data, custom_fields)
```

**Back-end flow** (`order_api.py`):

1. `frappe.has_permission("Sales Invoice", "create", throw=True)` — standard doctype permission gate.
2. `require_pos_access(pos_profile)` and `check_permission("can_create_order")` — role-based gate.
3. Creates a Sales Invoice with `custom_is_pos_order = 1` and `docstatus = 0` (draft).
4. Sets `custom_order_created_at` and `custom_created_by_sales_person`.
5. Applies the POS tax template.
6. If `allow_payment_on_order` is enabled and payment data is supplied, appends payment rows to the draft so the cashier sees pre-selected modes on finalisation.
7. Saves (does **not** submit).
8. Optionally prints an order ticket via `print_order_ticket(invoice.name)`.
9. If `enable_order_notifications` is on, publishes `pos_new_order` to all users holding `cashier_role` via `_publish_to_roles`.
10. Creates a POS Auth Log entry for the sales person (order attribution).

Returns `{"success": true, "order_name": "<name>", "grand_total": N, "status": "Draft Order"}`.

## Finalising an order (cashier)

The cashier opens the **Past Orders** panel, locates the draft, and presses **Pay**. The app calls `finalize_order(order_name, payment_data, cashier, items, ...)`:

1. Loads the draft invoice.
2. Refuses to finalise an order that was charged to a Room Folio (`_reject_if_posted_to_folio`).
3. Applies any payment, tip, and discount changes.
4. Submits the invoice (posts GL and stock entries).
5. Returns the submitted invoice name and grand total.

## Pending orders list

`get_pending_orders(pos_profile, customer, sales_person, limit)` returns draft Sales Invoices where `custom_is_pos_order = 1` and `docstatus = 0`, ordered by creation date.

`get_order_details(order_name)` returns full line items, payments, and custom fields for a single order.

## Voiding an order

`void_order(order_name, reason, user)` deletes or cancels the draft invoice (depending on whether it has been submitted), records a cancellation reason, and notifies the relevant users.

## Updating an order

`update_order_items(order_name, items, user)` allows a sales person to modify the items on a pending order before it is finalised.

## Printing an order ticket

`print_order_ticket(order_name, output_type)` renders the order print format and returns HTML or sends to the configured thermal printer.

## Room Folio integration

`_reject_if_posted_to_folio(invoice)` checks whether a `custom_room_folio` field is set. If so, the order has been charged to a hotel room bill and cannot be directly finalised, voided, or modified through the POS — it must be managed through the Folio workflow.

## Restoring Order Mode to off

To disable Order Mode:

1. **Desk → Coale POS Settings → Enable Order Mode**: uncheck.
2. Save.

This hides the Order button in the POS. Existing draft orders remain in the database and can be finalised or voided via the Past Orders panel until cleared.

## Known limitation

> **Known issue:** The `can_create_order` permission check is performed via `check_permission("can_create_order")` which references the user's [POS Role Permission](../reference/pos-role-permission.md). If no `POS Role Permission` record exists for the user's profile, the check defaults to denied. Create a `POS Role Permission` record and explicitly enable `can_create_order` for the sales person's role.
