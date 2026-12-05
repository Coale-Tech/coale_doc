---
title: Tables and table reservations
order: 170
---

The restaurant's tables are records in Desk. The [Restaurant POS](restaurant-pos.md) lists them in its table selector, shows whether each one is free, reserved or in use, and attaches the order of a paid bill to the table. This page explains how to create tables, how a table's status changes, how to record a booking with a [Table Reservation](../reference/table-reservation.md), and how to hold a table for a booking so the POS shows it as reserved.

**Goal:** keep the table list accurate, record advance bookings, and hold tables for guests who are coming.

**Who can do it:** Restaurant Manager and System Manager create and edit tables and reservations. Restaurant Staff can edit tables and create reservations. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Before you start

- Decide the sections of the dining room (for example `Main Dining` and `Terrace`). A table's **Section** is free text, so type the same spelling for every table of a section. You can keep a master list in [Restaurant Section](../reference/restaurant-section.md).
- Know the number of seats of each table: a booking cannot be larger than the table's capacity.

## Steps

### 1. Create a table

1. In Desk open the **Hotel** workspace and under **Restaurant & Kitchen** click **Restaurant Table** (`/desk/restaurant-table`), then **Add Restaurant Table**.
2. Fill **Table Number** (unique), **Section**, **Capacity** (1 to 50) and keep **Status** at `Available`. Optionally set **Table Name**, **Location Details** and the floor plan fields **X Position**, **Y Position**, **Width** and **Height**.
3. In the **Settings** section tick **Priority Seating** or **Wheelchair Accessible** to show an icon on the table in the POS, and set **Minimum Order Amount** if a minimum applies. **Is Active** keeps the table in the POS; clear it to hide the table.
4. Click **Save**. The table is named `TBL-.YYYY.-` plus a number, for example `TBL-2026-00003`.

![Restaurant Table list with section, capacity and status](../images/restaurant-table-01-list.png)

![Restaurant Table form for a table in the Terrace section](../images/restaurant-table-02-form.png)

### 2. Check the tables at the POS

1. In the POS press F8 or click **Send to Kitchen** with items in the cart to open **Restaurant Tables**.
2. The cards **Total**, **Available**, **Occupied**, **Reserved** and **Cleaning** count the tables. The grid groups the tables by section, and the filters narrow them by section, capacity and status.
3. Available and reserved tables can be chosen. For other tables, click the card to read the **Table {n} Details**: section, capacity, status, minimum order, the current order with its waiter and how long the table has been occupied, and any reservation.

![Restaurant Tables dialog in the POS](../images/restaurant-pos-03-table-selection.png)

### 3. Record a booking

1. Search for **Table Reservation** in the Desk search bar (`/desk/table-reservation`) and click **Add Table Reservation**.
2. Enter **Customer Name** and **Contact Number**; link a **Customer** if there is one. Choose the **Table**, enter the **Party Size**, the **Reservation Date** and **Reservation Time**, and set **Duration (Hours)** if it is not the default of 2 hours.
3. Set **Status** to `Pending` or `Confirmed`, and optionally **Priority** (`Normal`, `High`, `VIP`) and **Special Requests**.
4. Click **Save**. The booking is named `RES-` plus a number, for example `RES-0022`.

![Table Reservation form for a confirmed booking](../images/table-reservation-02-form.png)

Hoteli checks each save: the party must fit the table (`Party size ({n}) exceeds table capacity ({cap})`), the table must be free at that time (`Table {table} is already reserved for {customer_name} at {reservation_time}`; two bookings of one table on the same day overlap when their times, each lasting the duration set, overlap), and the booking must be in the future (`Cannot create reservation in the past`).

![Table Reservation list](../images/table-reservation-01-list.png)

### 4. Update the booking as the guest arrives

1. Open the reservation and change **Status**: `Confirmed` when the guest confirms, `Seated` when the party is at the table, `Completed` when they leave, `Cancelled` or `No Show` when they do not come. Save.
2. Bookings in `Cancelled`, `Completed` or `No Show` no longer block the table for other bookings.

### 5. Hold the table so the POS shows it as reserved

1. Open the [Restaurant Table](../reference/restaurant-table.md) of the booking.
2. Tick **Is Reserved** in **Reservation Details**, enter **Reserved By** and a future **Reservation Time**, optionally **Reservation Notes**, and set **Status** to `Reserved`. Save.
3. The POS table selector shows the table as **Reserved** with the reservation time, and the table can be selected with **Seat Reservation**.
4. To release the table, set **Status** back to `Available` and save; the reservation fields are cleared.

### 6. Take a table out of service or return it

- To remove a table from use, set **Status** to `Out of Order` and describe the reason in **Special Notes**, or clear **Is Active**.
- To return a table to service, or to free a table that still shows **Occupied** after a guest has left, open the table, set **Status** to `Available` and save. **Current Order**, **Occupied Since** and **Waiter Assigned** are cleared.

## What the system does

- Saving a table publishes a realtime update, so open POS table selectors change at once; they also refresh every 30 seconds.
- Paying a restaurant order sets the table to **Occupied**, attaches the order and records the time. Cancelling the last order of the table sets it to **Available**.
- Bookings are counted in the [Daily Operations Report](daily-operations-report.md): the number of reservations, the no-shows, and the covers (party size of bookings marked `Seated` or `Completed`).

## Verify

- The table's status appears in the **Status** column of the Restaurant Table list and in the POS table selector after the next refresh.
- A new booking appears in the Table Reservation list with the status you chose.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| `Table capacity must be greater than 0` / `Table capacity cannot exceed 50 guests` | Enter a capacity from 1 to 50. |
| `Occupied table must have a current order` | **Occupied** is set by paying an order. Choose another status. |
| `Reserved by is required when table is reserved` / `Reservation time is required when table is reserved` | Fill **Reserved By** and **Reservation Time** (tick **Is Reserved** to see them). |
| `Reservation time cannot be in the past` | Enter a reservation time later than now. |
| `Party size ({n}) exceeds table capacity ({cap})` | Choose a larger table or reduce the party size. |
| `Table {table} is already reserved for {customer_name} at {reservation_time}` | Another booking overlaps; choose another table or time. |
| `Cannot create reservation in the past` | Move the date and time of the reservation to the future. |
| `Table {0} is already occupied. Please free the table first or add items to existing order.` | Raised by the POS for an occupied table; use another table or free it as described in step 6. |

## Related pages

- [Table Reservation](../reference/table-reservation.md), [Restaurant Table](../reference/restaurant-table.md), [Restaurant Section](../reference/restaurant-section.md).
- [Restaurant POS](restaurant-pos.md), [Daily operations report](daily-operations-report.md).
