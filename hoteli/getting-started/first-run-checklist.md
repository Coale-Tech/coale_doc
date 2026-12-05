---
title: First-run checklist
order: 20
---

After [installing Hoteli](installation.md) the hotel is empty: no rooms, no rates, no restaurant tables and no staff roles assigned. This checklist gives the order in which to set things up so that the first reservation, the first restaurant order and the first invoice work without surprises. Tick each step as you go; the page for each step says how.

## 1. Accounting and stock foundations (ERPNext)

Hoteli posts through ERPNext, so these must exist first:

- [ ] A **Company** with its chart of accounts, default currency and a **Cost Center**.
- [ ] **Warehouses** for the main store, kitchen, bar, events and housekeeping (a basement warehouse is optional).
- [ ] **Item Groups** for the kitchen and bar split (you choose them in Restaurant Settings as *Food Item Group* and *Beverage Item Group*), *Consumable* and *Beverage* for event items (Hotel Settings > Event Item Groups), and, if you bill additional charges to a reservation, groups named exactly *Laundry* and *Services* (the additional-charges functions look for those two names).
- [ ] **Mode of Payment** records (Cash, M-Pesa, Card and so on) with their accounts.
- [ ] A **Customer** to use as the walk-in customer for restaurant sales.

## 2. Hotel Settings

- [ ] Open [Hotel settings](hotel-settings.md): set the **Default Company**, **Default Income Account**, and the warehouses.
- [ ] Decide whether front desk staff must open a shift before checking guests in (**Require Shift for Check-in**).
- [ ] Set **Day Check-In Rate** if you sell day use, and the **Auto Extension Time** if guests are extended automatically.
- [ ] Add the e-mail recipients of the Daily Operations Report and tick **Send Daily Report Email**.

## 3. Rooms and rates

- [ ] Create the **Room Types** with their base rates ([Room Type](../reference/room-type.md)). Each room type can carry its own additional-person rates.
- [ ] Create each **Hotel Room** ([Hotel Room](../reference/hotel-room.md)).
- [ ] Add **Room Rate Plans** for seasonal or negotiated rates ([Room Rate Plan](../reference/room-rate-plan.md)).
- [ ] Add **Hotel Services** and **Hotel Amenities** you want to offer ([Hotel Service](../reference/hotel-service.md), [Hotel Amenity](../reference/hotel-amenity.md)).
- [ ] If you use electronic key cards, enable the key card system in Hotel Settings and enter the **Hotel Card ID** and **Card Bridge URL** ([Key Card](../reference/key-card.md)).

## 4. Users and roles

- [ ] Create a **User** for every staff member and give them the right role: *Front Desk* for reception, *Housekeeping*, *Restaurant Staff*, *Restaurant Cashier*, *Kitchen Staff*, *Restaurant Manager* and the ERPNext finance and stock roles ([Roles and permissions](roles-and-permissions.md)).
- [ ] Open **Restaurant Settings > User Roles Configuration** and select the role that stands for each job. Without it the Hotel web app shows a user no menu.
- [ ] Sign in to `/Hotel` as a receptionist and as a manager to confirm each sees the right menu ([Hotel web app](hotel-app-access.md)).

## 5. Housekeeping

- [ ] Open [Housekeeping Settings](../reference/housekeeping-settings.md): switch on **Auto Create Daily Tasks** and set the creation time.
- [ ] Create **Housekeeping Zones**, **Public Areas** and **Housekeeping Checklist Templates** ([Housekeeping Zone](../reference/housekeeping-zone.md), [Public Area](../reference/public-area.md), [Checklist Template](../reference/housekeeping-checklist-template.md)).
- [ ] Tick **Is Housekeeping Item** on the stock items that housekeeping uses (cleaning supplies, linen).

## 6. Restaurant and kitchen (skip if the hotel has no restaurant)

- [ ] Set up the restaurant: enable restaurant mode in [Restaurant Settings](../reference/restaurant-settings.md), create **Restaurant Sections** and **Restaurant Tables** ([Tables and table reservations](../workflows/tables-and-table-reservations.md)), a **POS Profile** with restaurant mode, the menu items, and the kitchen and bar printers, then run one order through [Restaurant POS](../workflows/restaurant-pos.md).
- [ ] Assign each cashier or waiter to a warehouse ([User Warehouse Assignment](../reference/user-warehouse-assignment.md)).
- [ ] Set the kitchen options in [Chef Settings](../reference/chef-settings.md).

## 7. Events, petty cash and finance

- [ ] Create **Banquet Halls** ([Banquet Hall](../reference/banquet-hall.md), [Events and banquets](../workflows/events-and-banquets.md)).
- [ ] Set the petty cash limits in [Petty Cash Settings](../reference/petty-cash-settings.md).
- [ ] Connect KRA eTIMS through the `tax_integration` app, and the M-Pesa app if you reconcile mobile-money payments (see [Installation](installation.md)).

## 8. Make sure the background jobs run

- [ ] The scheduler is enabled and a worker is running ([Installation](installation.md#scheduler-and-workers)). The jobs that depend on it are listed in [Scheduled jobs](../administration/scheduled-jobs.md).

## 9. Do a test run

1. Create a guest and a reservation, check the guest in and out, and open the invoice.
2. Open a restaurant table, place an order, watch it appear on the Kitchen KDS, and take payment.
3. Mark the room Dirty, complete the housekeeping task and check the room returns to Available.
4. Open the **Daily Operations Report** for today.

If a step fails, see [Troubleshooting](../administration/troubleshooting.md) and [Error messages](../administration/error-messages.md).
