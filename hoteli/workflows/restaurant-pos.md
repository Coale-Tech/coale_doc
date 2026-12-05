---
title: Restaurant POS
order: 150
---

The Restaurant POS is the screen in the Hotel web app where waiters take orders at a table, send them to the kitchen and the bar, and where cashiers collect payment. A waiter chooses a table, adds menu items, enters a personal key and presses **Send to Kitchen**: Hoteli creates the order, splits it into a kitchen ticket and a bar ticket, and shows it on the [kitchen and bar displays](kitchen-and-bar-displays.md). When the order has been served, the cashier opens it with **Finalize Order**, takes payment in one or more payment methods and completes the order.

**Goal:** take an order at a table, get it prepared, and settle the bill.

**Who can do it:** the roles chosen under **User Roles Configuration** in [Restaurant Settings](../reference/restaurant-settings.md). A waiter (Waiter Role) takes orders and sends them to the kitchen. A cashier (Cashier Role) or manager (Manager Role) also takes payment and opens and closes the POS session. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Before you start

- Restaurant Settings has **Food Item Group (Kitchen)** and **Beverage Item Group (Bar)** set, and the roles are mapped. Menu items belong to those groups (or to child groups of them) and have a price.
- A **POS Profile** exists with **Restaurant Mode** and **Enable Restaurant Mode** ticked and the payment methods you accept. Cashiers and managers also need an open POS session for that profile; see [POS sessions and closing](pos-sessions-and-closing.md).
- [Restaurant Table](../reference/restaurant-table.md) records exist and are active.
- Each waiter has a [Waiter Secret Key](../reference/waiter-secret-key.md) record that is enabled, with a 6-digit key.
- For printing: the printers and print formats in Restaurant Settings; see [Hotel Settings](../reference/hotel-settings.md) for the property-wide printing set-up.

## Steps

### 1. Open the POS

1. In the Hotel web app sidebar, under **Restaurant**, click **Restaurant POS** (`/Hotel/pos`, shortcut Alt+P).
2. The header shows **Restaurant POS**, the **Profile** badge, the table badge (**No Table** until you choose one), **Order #New**, and **Session Active** with the start time, or **No Cashier Session**.

The buttons in the header depend on your role:

| Button | Shown to |
|---|---|
| **Mpesa Payments** | managers and cashiers |
| **Kitchen** and **Bar** | everyone; they open the [kitchen and bar displays](kitchen-and-bar-displays.md) |
| **Finalize Order** | managers and cashiers, while a session is active |
| **Close POS** | managers and cashiers, while a session is active; disabled while the cart has items |
| **Open Session** | managers and cashiers, while no session is active |

A manager or cashier without a session sees a **No Active POS Session** card with a **Create POS Opening Entry** button; follow [POS sessions and closing](pos-sessions-and-closing.md) first. A waiter who is neither cashier nor manager can work without a session and sees: `Payment processing requires an open session. You can take orders and send them to the kitchen.`

![Restaurant POS with the menu on the left, the profile and session badges in the header and an empty cart on the right](../images/restaurant-pos-01-menu.png)

### 2. Add menu items to the cart

1. Choose a category button (**All**, **Food**, **Beverage**, or the groups set in Restaurant Settings) or type in **Search items...**.
2. Tap an item card. The toast `{item} added to cart` appears and the item is added to **Order Items** on the right. Tap again to add one more.
3. In the cart use **+** and **-** to change the quantity and the **x** to remove a line (`{item} removed from cart`). **Clear All** removes every line after you confirm **Clear Cart**.
4. In the menu panel the grid and list buttons change the layout, **Filters** narrows the menu by price range, category and availability (**In Stock**, **Low Stock**, **Out of Stock**), and the refresh button reloads the menu.
5. In **Customer** keep the default customer (**Walk in Customer** when it exists) or choose another. The green **New** button opens **Add New Customer** (customer name is required) and selects the customer after `{customer_name} added successfully`.

Cashiers can add items only while finalizing an order; waiters and managers can always add items. Otherwise the toast is `You don't have permission to add items at this time`.

![Cart with three order items and a total of KES 870.00](../images/restaurant-pos-02-cart.png)

### 3. Choose the table

1. Click **Send to Kitchen**. If no table is chosen, the **Restaurant Tables** dialog opens. You can also open it from the change-table icon beside the table information, or press F8.
2. Use the grid, list or floor plan buttons for the layout, and the filters **All Sections**, **Min capacity** and the status filter (**Available Only** by default, **Available & Reserved**, **All Tables**). The cards **Total**, **Available**, **Occupied**, **Reserved** and **Cleaning** count the tables.
3. Click an available or reserved table. The toast `Table {n} selected` appears and the table is shown in the cart. A table that is occupied, being cleaned or out of order opens a **Table {n} Details** dialog instead (table number and name, section, capacity, status, minimum order, current order and waiter).

The list refreshes every 30 seconds and when a table changes. See [Tables and table reservations](tables-and-table-reservations.md).

![Restaurant Tables dialog with the table grid, status counts and filters](../images/restaurant-pos-03-table-selection.png)

### 4. Authenticate the waiter and send the order

1. When no waiter is signed in, **Waiter Authentication** opens with the text `Enter your secret key to proceed`. Type your 6-digit key on the key pad (or on the keyboard) and press **Verify** (Enter). **Clear** empties the dots and the back arrow deletes one digit. **Verify** is enabled only after six digits.
2. A correct key shows `Welcome, {waiter_name}!`. A wrong key shows `Invalid secret key. Please try again.`; after five wrong keys the POS answers `Too many failed attempts. Try again in 15 minutes.`

![Waiter Authentication dialog with six dots and the key pad](../images/restaurant-pos-04-waiter-authentication.png)

3. Hoteli creates the order. The POS shows `Orders created with {n} kitchen items and {m} bar items` and `Order {invoice_name} created successfully`, prints the guest bill when a bill print format is configured (`Bill sent to printer successfully`), and clears the cart, waiter and table for the next order.

![POS after an order is sent: the empty cart and the confirmation message](../images/restaurant-pos-05-order-sent.png)

### 5. Prepare and serve

Kitchen and bar staff move the order from **New Orders** to **In Progress**, **Ready to Serve** and served on the displays; see [Kitchen and bar displays](kitchen-and-bar-displays.md). An order can be paid after all its tickets are served.

### 6. Finalize the order and take payment

1. A cashier or manager clicks **Finalize Order**. The **Finalize Orders** dialog opens with the tabs **Served Orders ({n})** and **Merged Orders ({n})**.
2. The **Served Orders Available for Finalization** banner shows **Total Orders**, **Total Value**, **Tables** and **Pending Payment**. Narrow the list with the table, payment status (**All Status**, **Paid**, **Pending**, **Partial**) and waiter filters, **Clear Filters** and **Refresh**. Columns: **Order**, **Date**, **Waiter**, **Customer**, **Total**, **Outstanding**, **Actions**. The row buttons are **Split**, **View** and a print icon (prints the guest bill).
3. Click the order row. The order's items, customer, table and waiter are loaded into the cart and the dialog closes.
4. Click **Process Payment ({total})** (F9). The POS checks, in order: `Cart is empty`; `A cashier session is required to process payments. Please open a POS session first.`; the session; `Please select a table first`. The **Process Payment** dialog then opens.
5. In **Payment Methods**, tap a method (the methods of the POS Profile) and enter the amount with the number pad or the **Quick Amounts** buttons. Several methods can be combined. **Order Summary** shows **Subtotal**, **Tax (included)**, **Service Charge** and **Total**; **Payment Details** shows **Amount Due** or **Change Due** and `Paid X of Y`. A **Payment notes (optional)...** box is available.
6. Method-specific controls:
   - Non-cash methods show a **Reference** box.
   - **Apply M-Pesa Payment** (for M-Pesa methods) opens **M-Pesa Payments**, where received payments are allocated to the order.
   - **Charge to Room** (for a method whose name contains "room" and "charge") opens **Select Room to Charge**, which lists checked-in rooms with **Room**, **Guest Name**, **Room Type** and **Stay Period**; pick one and it shows `Charging to Room: Room {n} {guest}`. Without checked-in rooms the dialog reads `No checked-in rooms found`.
   - **Customer Tax PIN (Optional)** records the customer's tax PIN for business customers (`Required for B2B transactions and KRA compliance`). **Sign Invoice with KRA** signs the invoice when the tax integration is configured.
7. Click **Complete Order** (enabled once the amount due is covered). The toast `Payment processed successfully! Invoice: {name}` appears, the receipt prints when **Receipt Print Format** is set, and the cart is cleared.

A payment made entirely with **Charge to Room** moves the order onto the guest's room invoice and shows `Order merged to {guest}'s invoice (Room {n})`; in a mixed payment the room part is merged. See [Check-out and folio invoicing](check-out-and-folio-invoicing.md).

### 7. Split, merge or charge an order to staff (optional)

In **Finalize Orders**:

- **Split:** click **Split** on a row, tick the items in **Select Items to Split**, set **Split Qty** for each (not above **Available Qty**) and confirm. The selected items move to a new draft order for the same table and the original keeps the rest.
- **Merge Orders:** tick two or more rows, click **Merge Orders ({n})** and confirm `Are you sure you want to merge {n} orders? This will combine all items into one invoice and mark the others as merged.` The first ticked order is the target; the toast is `Orders merged successfully! Target invoice: {name}`. Merged orders are listed on the **Merged Orders** tab.
- **Charge to Staff:** tick one row and click **Charge to Staff**, choose the employee and confirm; the toast is `Invoice charged to {employee_name} successfully`. See [Staff accounts](staff-accounts.md) and [Staff Account Transaction](../reference/staff-account-transaction.md).

## What the system does

- **Send to Kitchen** saves a draft Sales Invoice marked as a restaurant order, with the table, waiter, POS profile and opening entry, and creates one [Kitchen Order Status](../reference/kitchen-order-status.md) record per area (Kitchen and Bar) and one [Kitchen Bar Order](../reference/kitchen-bar-order.md) ticket per area, printing the tickets on the configured printers.
- Payment submits the invoice with the POS payments. Submitting the invoice moves the Kitchen Order Status from **New** to **In Progress**, deducts stock for the items sold, and sets the table to **Occupied** with the order attached.
- Cancelling the last order of a table returns the table to **Available**; see [Restaurant Table](../reference/restaurant-table.md).
- Item sales, waiters, hours and payment methods feed [Restaurant and kitchen analytics](../reports/restaurant-and-kitchen-analytics.md), and the sales of the session are reconciled when the session is closed.

## Verify

- The order appears as a card on the kitchen display (**Kitchen**) and bar display (**Bar**) with the table and items.
- In Desk, **Kitchen Bar Order** has one record per area for the invoice and **Kitchen Order Status** shows the current status.
- After payment, the Sales Invoice is submitted with the payment methods you entered, and the table shows **Occupied** in the table selector.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| `Cart is empty` | Add at least one item before **Send to Kitchen** or **Process Payment**. |
| `You don't have permission to add items at this time` | A cashier adds items only while finalizing an order; use a waiter account. |
| `Please enter a 6-digit secret key` | The key pad needs exactly six digits. |
| `Invalid secret key. Please try again.` | The key is wrong or the waiter record is not enabled; check the [Waiter Secret Key](../reference/waiter-secret-key.md). |
| `Too many failed attempts. Try again in 15 minutes.` | Five wrong keys from this user and computer; wait 15 minutes. |
| `Kitchen/Bar item groups not configured in Restaurant Settings` | Set the item groups in [Restaurant Settings](../reference/restaurant-settings.md). |
| `Bill print format is not configured in Restaurant Settings` | Printing the bill from **Finalize Orders** needs **Bill Print Format** (and the bill printer, or **Enable QZ Printing**) in Restaurant Settings. |
| `Table {0} is already occupied. Please free the table first or add items to existing order.` | The table already has a paid order; choose another table or free it from the [Restaurant Table](../reference/restaurant-table.md) form. |
| `Guest count ({0}) exceeds table capacity ({1})` | The guest count is above the table's capacity. |
| `POS Opening Entry {0} does not exist` / `Cannot create invoice: POS Opening Entry {0} is {1}` | The session was deleted or closed; open a new session. |
| `POS session has been closed. The page will refresh.` | The session was closed while you worked; reload and open a new session. |
| `Invalid rate for item {0}` / `Item {0} not found` | The item has no price or was removed; fix the item. |
| `Failed to send order to kitchen: ...` | The server message after the colon names the cause. |
| `Can only split draft invoices` / `Split quantity {qty} exceeds available quantity {n} for item {code}` | Split only unpaid orders and no more than the quantity on the order. |
| `Cannot merge invoice into itself` / `Can only merge draft invoices` | Merge only different, unpaid orders. |
| `No Served Orders Found` | No order has all its tickets served yet; check the displays. |

## Related pages

- [Kitchen and bar displays](kitchen-and-bar-displays.md), [POS sessions and closing](pos-sessions-and-closing.md), [Tables and table reservations](tables-and-table-reservations.md).
- [Restaurant Settings](../reference/restaurant-settings.md), [Kitchen Bar Order](../reference/kitchen-bar-order.md), [Kitchen Order Status](../reference/kitchen-order-status.md), [Waiter Secret Key](../reference/waiter-secret-key.md), [Restaurant Table](../reference/restaurant-table.md).
- [Restaurant and kitchen analytics](../reports/restaurant-and-kitchen-analytics.md).
