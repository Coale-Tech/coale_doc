---
title: Hotel Room
order: 110
---

A Hotel Room is one physical room: its number, type, floor and wing, occupancy status, housekeeping status, maintenance status and the stay that currently occupies it. Rooms are created once by the hotel manager and then change state automatically as reservations are checked in and out and as housekeeping works. The Rooms pages of the Hotel web app and the Day Board read this record; see [Rooms and room status](../workflows/rooms-and-room-status.md).

![Hotel Room form in Desk for room 226, showing room details and the current reservation section](../images/hotel-room-01-form.png)

The image shows the upper part of the form, with the **Key Card** connection badge. Pricing, features and housekeeping sections follow in the field table.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Room Number | `room_number` | Data | Yes | Unique. |
| Room Type | `room_type` | Link | Yes | Link to **Room Type**. |
| Floor | `floor` | Data | No |  |
| Building/Wing | `building_wing` | Data | No |  |
| Status | `status` | Select | Yes | Options: `Available`, `Partially Occupied`, `Occupied`, `Out of Order`, `Maintenance`, `Reserved`. Default `Available`. |
| Max Occupancy | `max_occupancy` | Int | No | Default `2`. |
| Bed Type | `bed_type` | Select | No | Options: `King`, `Queen`, `Double`, `Twin`, `Suite`. |
| Room Size (sq ft) | `room_size` | Data | No |  |
| **Current Reservation** *(section break)* | | | | |
| Current Guest | `current_guest` | Link | No | Link to **Hotel Guest**. |
| Check-in Date | `check_in_date` | Datetime | No |  |
| Check-out Date | `check_out_date` | Datetime | No |  |
| Reservation Reference | `reservation_reference` | Link | No | Link to **Hotel Reservation**. |
| Housekeeping Status | `housekeeping_status` | Select | No | Options: `Clean`, `Dirty`, `In Progress`, `Inspected`. Default `Clean`. |
| Last Cleaned | `last_cleaned` | Datetime | No |  |
| Next Cleaning Due | `next_cleaning_due` | Datetime | No |  |
| Maintenance Status | `maintenance_status` | Select | No | Options: `Good`, `Needs Repair`, `Under Maintenance`. Default `Good`. |
| **Room Details** *(section break)* | | | | |
| Standard Room Rate | `room_rate` | Currency | No |  |
| Currency | `currency` | Link | No | Link to **Currency**. Default `KES`. |
| Room Features | `room_features` | Small Text | No |  |
| Smoking Allowed | `smoking_allowed` | Check | No |  |
| Pets Allowed | `pets_allowed` | Check | No |  |
| **Bed Occupancy** *(section break)* | | | | |
| Total Beds | `total_beds` | Int | No | Total number of separately bookable beds in this room. Synced from Room Type when per-bed pricing is enabled. Default `1`. |
| Beds Occupied | `beds_occupied` | Int | No | Number of beds currently occupied by checked-in guests. Default `0`. Read-only. |
| Beds Available | `beds_available` | Int | No | Number of beds available for booking. Computed as total_beds - beds_occupied. Read-only. |
| Bed Reservation Details | `bed_reservation_details` | Small Text | No | JSON tracking which reservations occupy which beds in this room. Read-only. |

## Naming, structure and links

Module `hoteli`. Naming rule: default (hash). Track changes is on (version history). Title field `room_number`. Default sort `modified` DESC. Links to: **Currency**, **Hotel Guest**, **Hotel Reservation**, **Room Type**.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Hotel Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Front Desk | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |

## Controller behaviour

`hotel_room.py` keeps the room consistent.

**On save (`validate`)**

- **Room Number is unique:** `Room number <n> already exists`.
- **Occupancy:** `Maximum occupancy must be at least 1`. Negative `beds_occupied` is reset to 0, `total_beds` is at least 1 and `beds_occupied` never exceeds `total_beds`.
- **Beds follow the Room Type.** When the [Room Type](room-type.md) has per-bed pricing, `total_beds` is set to its **Number of Beds**; otherwise it stays as typed (minimum 1). `beds_available` is always `total_beds - beds_occupied`.
- **Next cleaning.** A room that is Occupied or Reserved and has no **Next Cleaning Due** gets tomorrow's date.

**On update.** When the status changes to Occupied while the housekeeping status is not Clean, a Pending [Housekeeping Task](housekeeping-task.md) of type Checkout Cleaning is created. Failures are logged and do not block the save.

**Check-in and check-out calls** (made by the reservation, not by hand):

- `check_in_guest`: `Room <n> has no available beds` if no bed is free; `Room <n> is not available for check-in (Status: <status>)` unless the status is Available or Partially Occupied. It adds the beds to `beds_occupied`, sets the status to **Occupied** (all beds taken) or **Partially Occupied**, records the reservation in the bed tracking list, sets the current guest, check-in date and reservation reference and marks the room **Dirty**.
- `check_out_guest`: `Room <n> is not occupied` unless Occupied or Partially Occupied. It releases only the beds of that reservation; when nothing remains the room becomes **Available** with the guest, dates and reservation cleared, otherwise it stays Partially Occupied or Occupied for the remaining guest. It always sets the room **Dirty** and stamps the check-out date.
- `mark_for_maintenance(reason)`: sets the room status to Maintenance and the maintenance status to Under Maintenance, and adds a comment `Maintenance required: <reason>` (button **Mark for Maintenance** on the form; the form also has **Check In Guest** and **Check Out Guest** buttons that call the two methods above).

Housekeeping completion and maintenance tasks later set the housekeeping and maintenance status back. There are no `doc_events` in `hooks.py` for this DocType.

## Related pages

- [Rooms and room status](../workflows/rooms-and-room-status.md), [Check-in](../workflows/check-in.md), [Stay extensions and room changes](../workflows/stay-extensions-and-room-changes.md).
- [Room Type](room-type.md), [Hotel Reservation](hotel-reservation.md), [Key Card](key-card.md), [Housekeeping Task](housekeeping-task.md), [Maintenance Task](maintenance-task.md).
