---
title: Stay extensions and room changes
order: 30
---

While a guest is in house you can lengthen the stay, move the guest to another room or add more people to the room. Each action adjusts the folio and the key card for you. This page also explains the daily automatic extension that keeps an overdue guest's room billed until they check out.

**Goal:** change a stay that is already under way without touching the invoice by hand.

**Who can do it:** users with the Front Desk, Front Desk User, Hotel Reception or Hotel Manager role. The reservation must be **Checked In**.

## Before you start

- The guest is checked in ([Check-in](check-in.md)).
- For a room change, a room that is **Available** (or partly occupied with free beds) exists. Rooms that are dirty are listed but flagged **Dirty**; housekeeping will have to clean them before the guest uses them.
- For an extension, the room is free for the extra nights. Check the [Day Board](rooms-and-room-status.md) for arrivals that expect the room.

## Steps

### 1. Open the reservation menu

Open the in-house reservation and click the **...** menu at the top right.

![Reservation menu with Change room, Extend stay and Add charge](../images/stay-extensions-and-room-changes-01-menu.png)

### 2. Extend the stay

1. Choose **Extend stay**.
2. The dialog shows the current departure date. Pick the **New departure date**, add an optional **Reason** and click **Extend stay**.

![Extend stay dialog](../images/stay-extensions-and-room-changes-02-extend-dialog.png)

Each added night is billed at the rate already on the reservation.

### 3. Change the room

1. Choose **Change room** (or **Change room** on the **Stay** card).
2. The dialog shows the current room and the available rooms grouped by room type, with the nightly rate and, for a more expensive type, the extra amount per night (for example `+Ksh 500`). A room of the same type is marked **Same Type**.
3. Select the new room, add the reason (for example "Guest requested", "Maintenance issue", "Upgrade") and click **Change Room**.

![Change Room dialog](../images/stay-extensions-and-room-changes-03-change-room-dialog.png)

### 4. Add a guest during the stay

1. Click **Add guest** on the **Stay** card.
2. Pick the room, the **Charge Date** (today or later, before departure) and the number of **Additional Adults** and **Additional Children**. The dialog shows the nightly rate and how many more guests the room can take.
3. Leave **Create a separate invoice for this day's additional charges** ticked unless you want to bill later, and click **Add Guests**.

![Add Guest During Stay dialog](../images/stay-extensions-and-room-changes-04-add-guest-dialog.png)

The charge covers only the date you choose; repeat the action for the following nights.

## What the system does

- **Extension.** The reservation's departure date and the room's checkout date move. If the primary invoice is still a draft, its room quantities are increased by one night per night added. If it is already submitted, a supplementary invoice for the extra night is created and listed under **Invoices** on the reservation. A comment on the reservation records who extended it and why. If key cards are on, the guest's cards are extended to the new departure at the checkout time.
- **Change room, same type.** The rooms are swapped. The old room becomes **Available** and **Dirty**; the new room becomes **Occupied**. No invoice change is needed.
- **Change room, different type.** The reservation row is split into the nights already stayed at the old rate and the remaining nights at the new rate, and the draft invoice is repriced. The old key cards for the room are invalidated; issue a new card for the new room from [Key cards](key-cards.md).
- **Add guest.** The extra person's charge is computed from the room type's additional adult or child rate (or the Hotel Settings default) and, unless you untick the box, added as a separate invoice for that day.
- **Automatic extension.** When **Enable Auto Extension** is on in [Hotel Settings](../getting-started/hotel-settings.md), an hourly job runs after the **Auto Extension Time** (12:00 by default). Any checked-in guest whose departure date has passed and who has not checked out is extended by one night, the invoice is updated in the same way, key cards are extended and the roles listed in **Extension Notification Roles** are notified. Turn the option off if you prefer to extend by hand. The job is described in [Scheduled jobs](../administration/scheduled-jobs.md).

## Verify

- After an extension, the **Stay** card shows the new departure date and nights, and the **Folio** total has gone up by the nightly rate.
- After a room change, the **Stay** card names the new room, and the old room shows **Dirty** on the Rooms page.
- A new **Key Card** record exists (and the previous one reads **Invalidated**) after a room change with key cards.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| `Only checked-in reservations can be extended` | Extend only while the guest is in house. |
| `New checkout date must be after the current departure date` | Pick a date later than the current departure. |
| `Could not extend the stay; no changes were made` | The invoice or key card update failed, so every night was rolled back. Fix the cause shown in the error log ([Logs](../administration/logs.md)) and try again. |
| `Room <n> is not available (Status: <status>)` | Choose a room that is available. |
| `Please specify at least one additional adult or child` | Enter a number in either field. |
| `Can only add guests to checked-in reservations. Current status: <status>` | Add guests only after check-in. |
| `Cannot add <n> guest(s) on <date>. Room '<room>' allows maximum <max> total guests (already <n> for that day).` | The room is full for that day; move the guest to a larger room first. |
| `Charge date cannot be in the past` / `Charge date cannot be after the departure date <date>` | Pick a charge date from today up to the departure date. |
