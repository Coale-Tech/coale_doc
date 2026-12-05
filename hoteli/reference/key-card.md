---
title: Key Card
order: 180
---

A Key Card is the record of one electronic card programmed for a room: the card number, type, the room, floor and building it opens, the guest and reservation it belongs to, when it starts and expires, and its status. Front desk issues a card during check-in (the card reader runs as a small program called the card bridge on the front desk computer), and Hoteli then keeps the record in step with the stay: it is invalidated at check-out and at a room change, and its expiry is extended when the stay is extended. See [Key cards](../workflows/key-cards.md) and the card settings in [Hotel Settings](hotel-settings.md).

![Key Card form in Desk for a guest card issued to room 226](../images/key-card-01-form.png)

The image shows the form down to the Card Technical Info section; the invalidation and extension fields are in the table below.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Card Number | `card_no` | Int | Yes | Read-only. Unique. |
| Card Type | `card_type` | Select | Yes | Options: `Guest Card`, `Floor Card`, `Building Card`, `Time Card`, `Room Set Card`, `Lose Card`, `Extension Card`. Default `Guest Card`. |
| Card Name | `card_name` | Data | No | Default `Guest Card`. |
| Status | `status` | Select | Yes | Options: `Active`, `Expired`, `Invalidated`, `Replaced`, `Lost`. Default `Active`. |
| Room | `room` | Link | No | Link to **Hotel Room**. |
| Room Number | `room_number` | Data | No |  |
| Floor | `floor` | Int | No |  |
| Building | `building` | Int | No | Default `1`. |
| **Guest Information** *(section break)* | | | | |
| Reservation | `reservation` | Link | No | Link to **Hotel Reservation**. |
| Guest | `guest` | Link | No | Link to **Hotel Guest**. |
| Guest Name | `guest_name` | Data | No | Fetched from `guest.guest_name`. Read-only. |
| Adults | `adults` | Int | No | Default `1`. |
| Children | `children` | Int | No | Default `0`. |
| **Dates & Times** *(section break)* | | | | |
| Issue Date | `issue_date` | Datetime | Yes | Default `Now`. |
| Begin Date | `begin_date` | Datetime | No |  |
| End Date (Key Expiry) | `end_date` | Datetime | Yes |  |
| Expected Checkout | `checkout_date` | Datetime | No |  |
| Actual Checkout | `actual_checkout_date` | Datetime | No |  |
| **Card Technical Info** *(section break)* | | | | |
| Card Rand | `card_rand` | Data | No | 6-character hex identifier. |
| RF Data | `rf_data` | Code | No | Raw card data blocks in hex. |
| Issuing User | `issuing_user` | Link | No | Link to **User**. Read-only. |
| Workstation | `workstation` | Data | No |  |
| **Card Status** *(section break)* | | | | |
| Checkout Mark | `checkout_mark` | Check | No | Default `0`. |
| Is Invalidated | `is_invalidated` | Check | No | Default `0`. |
| Invalidation Date | `invalidation_date` | Datetime | No |  |
| Invalidation Reason | `invalidation_reason` | Select | No | Options: `Checkout`, `Room Change`, `Lost`, `Manual`, `Expired`, `Replaced`. |
| Extended | `extended` | Check | No | Default `0`. |
| Extension Count | `extension_count` | Int | No | Default `0`. |
| Previous Card | `previous_card` | Link | No | Original card if this is a replacement. Link to **Key Card**. |
| Replaced By | `replaced_by` | Link | No | Replacement card if this card was replaced. Link to **Key Card**. |
| **Remarks** *(section break)* | | | | |
| Remarks | `remarks` | Small Text | No |  |

## Naming, structure and links

Module `Hoteli`. Naming: `format:KC-{######}`. Track changes is on (version history). Title field `card_no`. Search fields: `card_no,room_number,guest_name,reservation`. Default sort `issue_date` DESC. Links to: **Hotel Guest**, **Hotel Reservation**, **Hotel Room**, **Key Card**, **User**.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Front Desk | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |
| Hotel Manager | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |

## Controller behaviour

`key_card.py` defaults and checks the record.

**Before insert (`before_insert`)**

- **Card Number** is the next number in sequence (highest existing number plus 1, starting at 1).
- **Issue Date** is now, **Issuing User** is the logged-in user and **Card Rand** is the card number as six hexadecimal digits (for example card 18 becomes `000012`).

**On save (`validate`)**

- `End date must be after begin date` when both are set.
- **Room details** are copied from the linked [Hotel Room](hotel-room.md) when empty: room number, floor and building (taken from the wing when it is a number, otherwise 1).

**Actions** used by the rest of the app:

- `invalidate(reason)`: sets **Is Invalidated**, the date and reason (`Checkout`, `Room Change`, `Lost`, `Manual`, `Expired` or `Replaced`) and the status **Invalidated**.
- `extend_expiry(new_end_date)`: sets the new end date, ticks **Extended** and adds 1 to **Extension Count**. The API refuses an invalidated card: `Cannot extend an invalidated card`.
- Helpers `get_active_cards_for_room`, `get_active_cards_for_reservation`, `invalidate_cards_for_room` and `invalidate_cards_for_reservation` find and invalidate the active cards of a room or stay.

The API methods that wrap these (`issue_guest_card`, `invalidate_room_cards`, `invalidate_reservation_cards`, `extend_card`, `extend_reservation_cards`, `handle_room_change`) require a front desk role. A guest card expires on the departure date at the **Card Expiry Time** from Hotel Settings (12:00 by default). There are no `doc_events` in `hooks.py` for this DocType.

## Related pages

- [Key cards](../workflows/key-cards.md), [Check-in](../workflows/check-in.md), [Stay extensions and room changes](../workflows/stay-extensions-and-room-changes.md).
- [Hotel Room](hotel-room.md), [Hotel Reservation](hotel-reservation.md), [Hotel Settings](hotel-settings.md).
