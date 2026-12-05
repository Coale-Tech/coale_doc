---
title: Hotel settings
order: 30
---

Hotel Settings controls how the hotel side of Hoteli behaves. This page walks through the sections of the form in the order you should decide them, says what each group of settings changes in daily work, and points out the settings that are stored but not used by any server code in this release. The field-by-field list (names, types, defaults) is in the [Hotel Settings reference](../reference/hotel-settings.md).

Open it in Desk under **Hotel > Settings > Hotel Settings**, or in the Hotel web app under **Settings** (a user needs the Manager Role from [Roles and permissions](roles-and-permissions.md), or System Manager). Both edit the same record.

![Hotel Settings in the Hotel web app, General tab](../images/hotel-app-access-01-settings-page.png)

The web app shows the settings in tabs: **General**, **Front Desk**, **Stays & Pricing** and **Housekeeping**, then the restaurant tabs **POS & Tables**, **Kitchen** and **Payment & Accounting** (see [Restaurant Settings](../reference/restaurant-settings.md)). Key card, meal plan, day check-in rate, basement warehouse, M-Pesa expiry and the daily report recipient list are edited in Desk only.

## General and invoice settings

![Hotel Settings form: General Settings, Invoice Settings, Material Request Settings](../images/hotel-settings-01-form-top.png)

| Setting | What it does |
|---|---|
| Default Company | Company used for hotel invoices and stock documents. |
| Default Customer Group, Default Territory, Default Currency, Default Price List | Defaults offered when the web app creates customers and price documents. |
| Petty Cash Replenishment Threshold | A petty cash replenishment request is rejected while the petty cash balance is at or above this amount (default 5,000). |
| Default Room Booking Item | The Item used for room nights on invoices and additional charges. If empty, the item is created for you. |
| Auto Create Invoice Items | When on, an Item is created for a Room Type the first time it is invoiced. |
| Default Income Account | Income account used when posting room, restaurant and event invoices. |

## Warehouses for material requests

| Setting | What it does |
|---|---|
| Main Store Warehouse | Primary warehouse for sourcing stock. |
| Kitchen Warehouse, Bar Warehouse, Events Warehouse | Target warehouses for the kitchen, bar and event material requests. |
| Housekeeping Warehouse | Source warehouse for housekeeping supply issues (linen, toiletries, cleaning supplies). |
| Basement Warehouse | A second trusted warehouse (for example drinks). It is used as a fallback source of the valuation rate after Main Store when a stock entry has no valuation rate. |
| Event Item Groups | Item groups allowed on event bookings, one per line (for example Consumable and Beverage). |

## Additional person pricing

Turn on **Enable Additional Person Pricing** to charge for guests beyond the base occupancy. **Base Occupancy for Pricing** is the number of persons covered by the room rate, **Default Additional Adult Rate** and **Default Additional Child Rate** are the charge per extra person per night. These values are the defaults for room types; each Room Type can carry its own rates (see [Room Type](../reference/room-type.md)).

## Front desk shifts

![Front desk shift, housekeeping, notification and daily report sections](../images/hotel-settings-02-front-desk-shift.png)

- **Require Shift for Check-in**: when on, check-in and check-out stop with `An active front desk shift is required to {0} guests. Please open a shift first.` until the receptionist opens a shift. The sample message shows *check in* or *check out* in place of `{0}`.
- **Max Cash Variance %**, **Default Shift Duration (Hours)** and **Allow Shift Overlap** are stored with the Hotel Settings; no server code in this release reads them. The cash-variance limit that is enforced when a shift or POS session is closed is the field of the same name in [Restaurant Settings](../reference/restaurant-settings.md) (5% when that field is empty).

An *open shift* is a submitted POS Opening Entry of the user that is marked as a front desk shift and has status Open.

## Housekeeping and notifications

The **Housekeeping Settings** and **Notifications** sections of Hotel Settings (**Auto Create Housekeeping Tasks**, **Default Housekeeping Priority**, **Checkout Room Status**, **Variance Notification Email**, **Send Shift Report Email**) are stored but no server code in this release reads them. Housekeeping task creation is controlled by the separate [Housekeeping Settings](../reference/housekeeping-settings.md) record.

## Daily Operations Report e-mail

![Daily Operations Report e-mail recipients and Room Maintenance section](../images/hotel-settings-03-notifications-report.png)

Tick **Send Daily Report Email** and add the addresses in **Daily Report Recipients**. The scheduler builds the report at 23:00 and e-mails the *previous day's* report at 04:00 server time (see [Scheduled jobs](../administration/scheduled-jobs.md)). The **Daily Report Send Time** field is stored with the settings, but the job runs at the fixed time 04:00; changing the field does not move it. If no recipient is listed, nothing is sent.

## Room maintenance

The **Room Maintenance** section shows the number of Available, Occupied and Reserved rooms and has the **Check for Stuck Rooms** button. A room is *stuck* when it is Occupied but its reservation is missing, closed or no longer lists the room. After checking, **Release Stuck Rooms** sets those rooms to Available and Dirty. See the [Hotel Settings reference](../reference/hotel-settings.md#controller-behaviour) for the exact rules.

## Meal plan, key cards, day check-in and stay extension

![Key card, day check-in, stay extension and M-Pesa settings](../images/hotel-settings-04-keycard-dayrate-extension.png)

| Setting | What it does |
|---|---|
| Default Meal Plan | Meal plan preselected on a new reservation: Room Only, Bed & Breakfast, Half Board or Full Board. |
| Enable Key Card System | Turns on key card encoding for room access. |
| Hotel Card ID | The 8-character hotel identifier written to every card (Digi lock protocol). |
| Card Bridge URL | Address of the card bridge program on the front desk computer that talks to the USB card reader (default `http://127.0.0.1:5000`). |
| Card Expiry Time | Time of day on the departure date when a card stops working (default 12:00). |
| Day Check-In Rate | Flat rate for a day check-in (6 AM to 12 PM). If the guest stays past noon the reservation reverts to the normal room rate. |
| Enable Auto Extension, Auto Extension Time | When on, the scheduler extends every checked-in reservation whose departure date is today, once the time of day has passed. |
| Extension Notification Roles | Roles whose users are notified when auto-extensions happen. |
| Hotel Day Start Time | Stored with the settings; no server code in this release reads it. |

## M-Pesa expiry

**Enable M-Pesa Expiry Check** and **M-Pesa Expiry Days** (default 3 in the DocType, 45 on a site where it was changed) make the payment dialogs in the Hotel web app treat M-Pesa payments older than that many days as expired, so a stale payment is not offered for allocation. The setting needs the `frappe_mpsa_payments` app; see [Installation](installation.md).

## Related pages

- [First-run checklist](first-run-checklist.md)
- [Hotel Settings reference](../reference/hotel-settings.md)
- [Roles and permissions](roles-and-permissions.md)
- [Hotel Reservation](../reference/hotel-reservation.md)
- [Key Card](../reference/key-card.md)
