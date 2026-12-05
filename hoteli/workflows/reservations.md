---
title: Reservations
order: 10
---

A reservation is the booking for a stay. You create it in the Hotel web app, confirm it so the dates are held, and later check the guest in and out. This page covers finding reservations, creating one, reading the reservation page, and cancelling or marking a no show. Check-in and check-out have their own pages: [Check-in](check-in.md) and [Check-out and folio invoicing](check-out-and-folio-invoicing.md).

**Goal:** take a booking, hold the dates, and keep it correct until the guest arrives.

**Who can do it:** users with the Front Desk, Front Desk User, Hotel Reception or Hotel Manager role (see [Roles and permissions](../getting-started/roles-and-permissions.md)).

## Before you start

- At least one [Room Type](../reference/room-type.md) and its rooms exist, with rates filled in (see [Room types and rate plans](room-types-and-rate-plans.md)).
- Guests are created on the way, but check [Guests](guests.md) first: a guest needs a first name, last name, email, phone, passport number and passport image.
- Know the meal plan the guest wants (Room Only, Bed & Breakfast, Half Board or Full Board). It sets the nightly rate and is locked once the guest is checked in.

## Steps

### 1. Find a reservation

1. Open **Front Desk > Reservations** (`/Hotel/reservations`).
2. The cards at the top count reservations by state. Use the tabs **All**, **Upcoming arrivals**, **In house**, **Departing today** and **Overdue** to narrow the list, and the filters for status, payment status and dates. The search box matches guest name, email or reservation ID.
3. Click a row to open it.

![Reservations list](../images/reservations-01-list.png)

![Reservations list filtered to guests in house](../images/reservations-02-list-in-house.png)

The **Export** button downloads the list you see. **M-Pesa Payments** opens the M-Pesa payments page for matching mobile money receipts to bookings.

### 2. Create a reservation

Click **New reservation**. The page is a four-step wizard.

1. **Guest.** Search for the guest by name, email or phone and select them, or add a new guest from the same step. The selected guest is shown as a card.

   ![New reservation, Guest step](../images/reservations-03-new-guest-step.png)

   ![New reservation, guest selected](../images/reservations-04-new-guest-selected.png)

2. **Stay and room.** Choose the arrival and departure dates, the number of adults and children, and the room type. Each room type shows how many rooms are available for those dates. Add another room type row to book several rooms. The nights and the rate per night are worked out for you.

   ![New reservation, Stay and room step](../images/reservations-05-new-stay-and-room.png)

3. **Booking.** Choose the meal plan, booking source (Direct, Online Travel Agency, Travel Agent, Corporate, Walk-in or Phone), an optional booking reference and any special requests.

   ![New reservation, Booking step](../images/reservations-06-new-booking-step.png)

4. **Review.** Check the guest, dates, rooms and total, then save. The reservation is created as a **Draft**.

   ![New reservation, Review step](../images/reservations-07-new-review-step.png)

### 3. Confirm the reservation

1. Open the draft reservation.
2. Click **Confirm**. The status becomes **Check In Arrival**, which means the rooms are held for the guest and the booking is ready for check-in.

![A draft reservation](../images/reservations-08-detail-draft.png)

![A confirmed reservation](../images/reservations-09-detail-confirmed.png)

### 4. Read the reservation page

- The **Folio** card shows the balance due, total, paid, the room charge, any additional charges and the invoices raised for the stay. **Full folio** lists every line.
- The **Stay** card shows the room type, dates, nights, guest counts, phone and email, and a **More details** section.
- The progress line above the cards shows Draft, Confirmed, In house and Checked out.
- Buttons at the top right change with the status: **Confirm**, **Check In**, **Check Out**, and the **...** menu.

![Reservation menu](../images/reservations-10-detail-menu.png)

The menu holds **Edit reservation**, **Change room** and **Extend stay** (see [Stay extensions and room changes](stay-extensions-and-room-changes.md)), **Add charge** (see [Services and amenities](services-and-amenities.md)), **Mark as no show** and **Cancel reservation**. **Add guest** and **Change** next to the guest type are on the Stay card.

![Full folio](../images/reservations-12-full-folio.png)

To switch the stay between an individual and a corporate guest, click **Change** beside **Guest type** and pick Individual or Corporate. A corporate stay may keep its invoice unpaid at check-out.

![Change guest type dialog](../images/reservations-13-change-guest-type-dialog.png)

### 5. Cancel a reservation or mark a no show

1. Open the reservation and choose **...** > **Cancel reservation**.
2. Pick a reason (Guest request, Payment failure, Duplicate booking, or Other with your own text) and confirm.

![Cancel reservation dialog](../images/reservations-11-cancel-dialog.png)

To cancel several at once, tick the draft or confirmed reservations in the list and use the bulk action with a reason. To record a guest who never arrived, choose **Mark as no show** after the arrival date has passed.

## What the system does

- A reservation is saved as a Draft. Confirming it moves it to Check In Arrival; checking in, checking out, cancelling and marking a no show are the only other ways its status changes.
- Rates come, in order, from per-bed pricing, the room's rate plan (if active and valid today), the room type's meal plan rate and finally the room-only rate. Extra adults and every child are charged when additional person pricing is on in [Hotel Settings](../getting-started/hotel-settings.md). Rates include tax.
- Cancelling or marking a no show releases any rooms the booking holds.
- Territory user permissions, if set, limit the list to customers in those territories.

Every field and rule is in [Hotel Reservation](../reference/hotel-reservation.md).

## Verify

- The reservation appears in **Upcoming arrivals** with status **Check In Arrival** after you confirm.
- The **Stay** card shows the right nights, and the total equals rate per night multiplied by nights (plus extra-person charges).
- After cancelling, the status is **Cancelled** and the reason shows on the page.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| `Arrival date cannot be in the past` | Choose today or a later arrival date. |
| `Departure date must be after arrival date` | The stay needs at least one night; move the departure date. |
| `Room type '<type>': Total guests (<n>) exceeds maximum occupancy (<max>)` | Reduce adults and children or add another room. |
| `Guest <name> is blacklisted: <reason>` | The guest is blocked. A manager must clear the blacklist on the [Hotel Guest](../reference/hotel-guest.md) record. |
| `Only draft reservations can be confirmed` | The reservation is already confirmed or closed. |
| `Cannot cancel <status> reservation` | Checked-out and already cancelled reservations cannot be cancelled. |
| `Cannot mark as no show before arrival date` | Wait until the arrival date has passed. |
| `Cannot change meal plan from '<old>' to '<new>' after check-in. Meal plan is locked once checked in.` | Change the meal plan before check-in; after check-in, post a charge instead. |
| `Status can only change by confirming, checking in, checking out, cancelling or marking no show.` | Do not edit the status field; use the buttons. |

See [Error messages](../administration/error-messages.md) for the full list.
