---
title: Check-in
order: 20
---

Check-in turns a confirmed reservation into a stay in house. On one page you verify the guest's ID, give the guest a ready room, choose the meal plan, settle anything already invoiced and, if your hotel uses key cards, issue a card. When you finish, Hoteli marks the room occupied and raises the first invoice for the stay.

**Goal:** check an arriving guest in to a clean room with the right meal plan and a key card.

**Who can do it:** users with the Front Desk, Front Desk User, Hotel Reception or Hotel Manager role. If **Require Shift for Check-in** is on in [Hotel Settings](../getting-started/hotel-settings.md), you also need an open shift (see [Front desk shifts and handover](front-desk-shifts-and-handover.md)).

## Before you start

- The reservation is **Confirmed** (status **Check In Arrival**); see [Reservations](reservations.md). You can check in from one day before the arrival date.
- Rooms of the booked type exist and at least one is **Clean**. A room that is dirty or in progress cannot be chosen; housekeeping must finish it first ([Housekeeping](housekeeping.md)).
- For key cards: the card reader is connected to the front desk computer and key cards are switched on ([Key cards](key-cards.md)).

## Steps

### 1. Open the check-in page

1. In **Front Desk > Reservations**, open the confirmed reservation and click **Check In** (`/Hotel/reservations/<id>/checkin`).

![Confirmed reservation with the Check In button](../images/check-in-01-detail-confirmed.png)

2. The page lists the steps **Verify guest**, **Assign room**, **Payment** and **Key card**. The line beside the **Complete check in** button names what still blocks you.

![Check-in page when first opened](../images/check-in-02-page-initial.png)

### 2. Verify the guest

1. Read the guest's name and ID summary (passport number and nationality).
2. Compare it with the document the guest gives you and click **Mark ID verified**. Hoteli stores who verified the ID and when on the [Hotel Guest](../reference/hotel-guest.md) record.
3. If the guest is blacklisted, a red notice with the reason appears and check-in is blocked until a manager clears the flag.

### 3. Assign the room and choose the meal plan

1. In the rooms grid, click the room for each room the guest booked. Rooms that are not clean are greyed out. Select as many rooms as the reservation has.
2. Under **Meal plan**, choose Room Only, Bed & Breakfast, Half Board or Full Board. The charges below the plan update immediately. The plan is locked after check-in.
3. Add **Check-in notes** if the guest told you something housekeeping or the night shift must know.

![Rooms grid and meal plan](../images/check-in-03-room-and-meal-plan.png)

**Day check-in.** For a guest who only needs the room between about 06:00 and 12:00, tick **Day check-in**. The flat **Day Check-In Rate** from Hotel Settings replaces the nightly rate and the meal plan is fixed to Room Only. If the guest stays past noon the reservation reverts to the normal room rate.

![Day check-in option](../images/check-in-05-day-check-in.png)

### 4. Handle payment

The **Payment** section shows what is already paid, including advances taken earlier, and any balance on an invoice that has already been submitted. A submitted invoice with a balance blocks check-in: click **Record payment**, choose the mode of payment and receive the money (see [Check-out and folio invoicing](check-out-and-folio-invoicing.md) for the payment dialog). A draft invoice, or an invoice for a corporate guest, does not block check-in. **Record payment** needs an open shift.

![Payment and key card sections](../images/check-in-06-payment-and-key-card.png)

### 5. Issue the key card

1. In the **Key card** section, click **Issue key card** beside each room. With a card in the reader, the dialog shows that a card was detected; confirm to encode it.
2. A badge shows that the card is issued. The card is valid until departure at the hotel's checkout time. See [Key cards](key-cards.md) for the dialog and the card record.

![Card issued badge](../images/check-in-07-card-issued-badge.png)

If no card reader is connected the section reads "No card reader connected, nothing to issue." and no card is needed.

### 6. Complete check-in

1. Click **Complete check in**. The reservation page opens with the status **In house**, and the balance and invoice appear on the **Folio** card.

![Reservation in house](../images/check-in-04-detail-in-house.png)

## What the system does

- The reservation becomes **Checked In**, and each chosen room becomes **Occupied** (or **Partially Occupied** for a shared room with free beds). The room's housekeeping status is set to **Dirty**, so housekeeping schedules the next clean.
- A draft **Sales Invoice** is created for the room charges, using the stay's rates (tax included). It is stored on the reservation as the **Primary** invoice. If the invoice cannot be created, the check-in is cancelled and nothing changes.
- Key cards issued during check-in are linked to the reservation and room.
- The guest's **ID Verified** fields are filled when you press **Mark ID verified**.

Rules are listed under *Check in* in [Hotel Reservation](../reference/hotel-reservation.md).

## Verify

- The reservation status reads **In house** and the room shows **Occupied** on the [Rooms](rooms-and-room-status.md) page and the Day Board.
- The **Folio** card lists the primary invoice as a draft with the total you expect.
- If cards were issued, **Key Card** records with status **Active** exist for the reservation.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| `Only reservations with Check In Arrival status can be checked in` | The booking is still a draft (confirm it) or already checked in. |
| `Cannot check in more than 1 day before arrival date` | Check in on the day before arrival at the earliest. |
| `Select the rooms to check the guest into` | Pick the rooms in the grid. |
| `Room <n> is dirty. Clean it or pick a ready room.` | Choose a clean room or ask housekeeping to finish the room. |
| `Room <n> is <status> and cannot be assigned.` | The room is occupied, in maintenance or out of order; choose another. |
| `An active front desk shift is required to check in guests. Please open a shift first.` | Open a shift from the **Shifts** page. |
| `Guest <name> is blacklisted: <reason>` | A manager must review the guest record. |
| `Invoice creation failed, so the check-in was not completed. Fix the invoice problem and try again.` | Fix the item or account problem named in the full message, then repeat check-in. |
| Button is disabled with "Check in opens <date>" | The arrival is more than one day away. |
