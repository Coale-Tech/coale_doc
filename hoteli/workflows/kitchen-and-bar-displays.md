---
title: Kitchen and bar displays
order: 160
---

The kitchen display and the bar display are live boards in the Hotel web app that show the orders sent from the [Restaurant POS](restaurant-pos.md). Each order is a card that moves across three columns, **New Orders**, **In Progress** and **Ready to Serve**, as the cooks and bartenders press **Start**, **Ready** and **Serve**. The two boards are the same screen: the kitchen board shows the Kitchen section and the bar board shows the Bar section.

**Goal:** see what has been ordered, prepare it, and tell the waiter and the cashier when it is ready and served.

**Who can do it:** users whose roles open the kitchen section of the web app (the Chef Role, Cook Role, Waiter Role, Cashier Role and Manager Role of [Restaurant Settings](../reference/restaurant-settings.md)). Changing a status requires one of the Restaurant, Front Desk or Finance roles listed in [Roles and permissions](../getting-started/roles-and-permissions.md).

## Before you start

- Kitchen display is enabled in [Restaurant Settings](../reference/restaurant-settings.md) (**Enable Kitchen Display System**).
- Orders have been sent from the POS. A card exists for each area that has items: the food items create a Kitchen card and the drinks create a Bar card. See [Kitchen Order Status](../reference/kitchen-order-status.md).

## Steps

### 1. Open the board

1. In the sidebar, under **Restaurant**, click **Kitchen KDS** (`/Hotel/pos/kitchen`) or **Bar KDS** (`/Hotel/pos/bar`). In the POS the **Kitchen** and **Bar** buttons open the same pages.
2. The page shows the title (**Kitchen Display System** or **Bar Display System**) and these controls:
   - **Status** filter: **All Orders**, **New**, **In Progress**, **Ready**, **Cancelled**.
   - **Section** filter (**Kitchen** or **Bar**).
   - **Refresh** button and the gear button for the display settings.
3. Four cards count the orders on the board: **Pending Orders**, **Preparing**, **Ready to Serve** and **Avg. Prep Time (min)**.

![Kitchen Display System with summary cards and the three columns New Orders, In Progress and Ready to Serve](../images/kitchen-and-bar-displays-01-kitchen.png)

![Bar Display System with one order card in the New Orders column](../images/kitchen-and-bar-displays-02-bar.png)

### 2. Read an order card

Each card shows:

- the priority badge (**NORMAL**, **HIGH** or **URGENT**), **Table {number}**, the invoice number and the time the order was sent;
- the customer name when it is not a walk-in customer, and any special instructions of the order;
- the items as `{qty}x {name}`; beyond three items the card shows `+n more items`;
- a timer in minutes (`{h}h {m}m` after an hour): green up to 20 minutes, amber over 20 and red over 30, and a count such as `0/3` of items ticked as prepared. A high-priority card has a red border.

Tick the box beside an item to mark it as prepared on this screen; the tick helps the cook keep track and is not saved for other screens.

### 3. Move the order along

1. When preparation starts, press **Start** on a card in **New Orders**. The card moves to **In Progress** and the toast is `Order started preparation`.
2. When the food or drinks are ready, press **Ready**. All items are ticked and the card moves to **Ready to Serve** (`Order ready for pickup`).
3. When the waiter takes the order to the table, press **Serve** (`Order completed and served`). The card leaves the board. The toasts start with `Status Updated:`.
4. You can also drag a card from one column to the next.
5. The eye icon on a card opens the order details. The menu on a column header has **Refresh Column**.

### 4. Keep the board current

- The board refreshes by itself every 30 seconds and reacts at once when a table, an order or a payment changes.
- A new order plays a sound and shows `New Kitchen Order: Table ...`.
- Click **Refresh** for an immediate reload (`Refreshed: Kitchen orders updated`).
- The gear button opens **Kitchen Display Settings**, where you set **Auto Refresh**, **Refresh Interval** (15, 30, 60 or 120 seconds) and **Sound Alerts**. The choices are saved in the browser on that device.
- A column without orders reads `No new orders`, `No orders in preparation` or `No orders ready to serve`. A board without orders reads `No Kitchen Orders` and `No active kitchen orders at the moment`.
- On a phone the columns become a swipeable carousel.

## What the system does

- **Start**, **Ready** and **Serve** write the new status to the order's [Kitchen Order Status](../reference/kitchen-order-status.md) and publish a realtime update, so every open display and the POS refresh.
- A status of **Served** completes the linked kitchen production (see [Chef dashboard and production](chef-dashboard-and-production.md)).
- When all the orders of an invoice are served, the order appears in **Finalize Order** at the POS, where the cashier takes payment.
- The board shows the 50 most recent active orders. Served and cancelled orders are not shown.

## Verify

- After **Serve**, the card is gone from the board and the status in the **Kitchen Order Status** list in Desk is **Served**.
- The POS **Finalize Order** list shows the invoice once all of its areas (Kitchen and Bar) are served.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| `No Kitchen Orders` | Nothing is waiting; send an order from the POS or clear the **Status** and **Section** filters. |
| `Failed to update order status` / `Failed to refresh orders` | The call was refused or failed; check that your user has one of the Restaurant, Front Desk or Finance roles and press **Refresh**. |
| A new order does not appear | Press **Refresh**; check that the order was sent (not only added to the cart) and the **Section** filter. |
| A drink order appears on the kitchen board | The item group name decides the area: a group name containing "Beverage" or "Drink" goes to the bar, everything else to the kitchen. Rename or move the item group. |

## Related pages

- [Restaurant POS](restaurant-pos.md), [Chef dashboard and production](chef-dashboard-and-production.md).
- [Kitchen Order Status](../reference/kitchen-order-status.md), [Kitchen Bar Order](../reference/kitchen-bar-order.md), [Restaurant Settings](../reference/restaurant-settings.md).
- [Restaurant and kitchen analytics](../reports/restaurant-and-kitchen-analytics.md).
