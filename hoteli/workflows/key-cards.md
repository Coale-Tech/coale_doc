---
title: Key cards
order: 90
---

If your rooms use electronic locks, Hoteli can issue the guest's key card during check-in and keep it in step with the stay. A small program called the card bridge runs on the front desk computer and talks to the card encoder; the Hotel web app asks the bridge to program the card and then records it in Hoteli as a **Key Card**.

**Goal:** give every checked-in room a working card that expires at departure, and cancel or extend it when the stay changes.

**Who can do it:** users with the Front Desk, Front Desk User, Hotel Reception or Hotel Manager role.

## Before you start

- **Enable Key Card System** is ticked, and the **Hotel Card ID**, hotel code and **Card Expiry Time** are filled in Hotel Settings. See [Hotel settings](../getting-started/hotel-settings.md).
- The card bridge program is running on the front desk computer and the encoder is connected. The web app checks the bridge when the check-in page opens; if it cannot be reached, the **Key card** section reads "No card reader connected, nothing to issue."
- The room is assigned on the check-in page ([Check-in](check-in.md)).

## Steps

### 1. Issue a card during check-in

1. On the check-in page, after choosing the rooms, find the **Key card** section. Each chosen room has an **Issue key card** button.
2. Place a blank card on the encoder and click **Issue key card** beside the room.
3. The dialog **Issue Key Card - Room <n>** shows **Card Detected - Ready**, with the room, guest, check-out date and the card **Expiry** (the departure date at the card expiry time, 12:00 by default). Click **Issue Key Card**.

![Issue Key Card dialog with a card detected](../images/key-cards-01-issue-dialog-card-detected.png)

4. A **Key Card Issued** message shows the card number. Click **Close**, or **Issue Another Card** for a second card for the same room.

![Key card issued](../images/key-cards-02-card-issued.png)

5. The room now carries a **Card Issued** badge. Check-in cannot be completed until every chosen room has a card, when a reader is connected.

### 2. Look at the Key Card record

Open `/desk/key-card` in Desk. Each card shows its number, type, status, the room, floor and building, the reservation and guest, the issue, start, end and checkout dates, and the technical identifier the lock uses.

![Key Card form in Desk](../images/key-card-01-form.png)

### 3. Cards follow the stay

You do not normally touch the card record. When the stay changes, Hoteli updates the cards:

| Event | What happens to the card |
|---|---|
| Check-out | Active cards of the stay are invalidated with the reason **Checkout**. |
| Room change | Cards for the old room are invalidated with the reason **Room Change**; issue a new card for the new room. |
| Stay extended (by hand or by the daily automatic extension) | The end date moves to the new departure date at the card expiry time and the extension count increases by 1. |

## What the system does

- **Card Number** is the next number in sequence, and the **Card Rand** is the number as six hexadecimal digits.
- The card type is **Guest Card**. The record's status is **Active**, **Expired**, **Invalidated**, **Replaced** or **Lost**.
- An invalidated card cannot be extended.
- If a card cannot be extended during an automatic stay extension, the error is logged and the extension still goes ahead.

See [Key Card](../reference/key-card.md) for the fields and the rules.

## Verify

- The Key Card list shows the new card as **Active** with the reservation, guest and room.
- After check-out, the same card reads **Invalidated** with the reason **Checkout**.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| "No card reader connected, nothing to issue." | Start the card bridge on the front desk computer and connect the encoder, then reload the page. |
| "Issue a key card for each room" under the **Complete check in** button | At least one chosen room has no card yet. |
| `End date must be after begin date` | The expiry is before the start. Choose a later departure or correct the card dates. |
| `Cannot extend an invalidated card` | Issue a new card instead. |
| `Error issuing guest card: <reason>` | The encoder or bridge returned an error; check the card is in place and try again. |
