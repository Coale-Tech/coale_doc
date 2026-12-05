---
title: Table Reservation
order: 330
---

A Table Reservation is an advance booking of one [Restaurant Table](restaurant-table.md) for a guest: who is coming, how many people, which table, the date and time, how long the table is held, and the status of the booking from Pending to Completed. Staff create the record when a guest books by phone or at the desk. Hoteli checks the party against the table's capacity and against other bookings of the same table, and the [Daily Operations Report](daily-operations-report.md) counts the day's bookings, no-shows and covers. See [Tables and table reservations](../workflows/tables-and-table-reservations.md).

**Open it:** search for **Table Reservation** in the Desk search bar, or go to `/desk/table-reservation`.

![Table Reservation list with customer, table, party size, date, time and status columns](../images/table-reservation-01-list.png)

![Table Reservation form for a confirmed booking with special requests and internal notes](../images/table-reservation-02-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Reservation Details** *(section break)* | | | | |
| Customer | `customer` | Link | No | Link to **Customer**. Optional; leave empty for a guest who is not a customer record. |
| Customer Name | `customer_name` | Data | Yes | Name the booking is under. Shown in the list and in overlap messages. |
| Contact Number | `contact_number` | Data | Yes | Phone number to confirm or change the booking. |
| Email | `email` | Data | No |  |
| **Table & Party Information** *(section break)* | | | | |
| Table | `table` | Link | Yes | Link to **Restaurant Table**. |
| Party Size | `party_size` | Int | Yes | Number of guests. Cannot exceed the table's **Capacity**. |
| **Date & Time** *(section break)* | | | | |
| Reservation Date | `reservation_date` | Date | Yes | Day of the booking. |
| Reservation Time | `reservation_time` | Time | Yes | Start time. A date and time earlier than now is refused. |
| Duration (Hours) | `duration_hours` | Float | No | Default `2.0`. Length of time the table is held; used by the overlap check. |
| **Status & Priority** *(section break)* | | | | |
| Status | `status` | Select | Yes | Options: `Confirmed`, `Pending`, `Seated`, `Completed`, `Cancelled`, `No Show`. Default `Pending`. Bookings in `Cancelled`, `Completed` or `No Show` no longer block the table. |
| Priority | `priority` | Select | No | Options: `Normal`, `High`, `VIP`. Default `Normal`. |
| **Special Requirements** *(section break)* | | | | |
| Special Requests | `special_requests` | Text | No | What the guest asked for, for example a window seat. |
| Internal Notes | `notes` | Text | No | Staff notes. Cancelling through the controller writes the reason here. |
| **System Information** *(section break)* | | | | |
| Created By | `created_by` | Data | No | Hidden. Set to the logged-in user when the record is first saved. |
| Created On | `created_on` | Datetime | No | Hidden. Set to the time of the first save. |

## Naming, structure and links

Module `hoteli`. Naming: `format:RES-{####}`, for example `RES-0022`. Track changes is on (version history). Quick entry is on, so **New** opens a short dialog first. Default sort `reservation_date` DESC. Links to: **Customer**, **Restaurant Table**.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Restaurant Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Restaurant Staff | Yes | Yes | Yes |  | Yes |  |  |  |  |

## Controller behaviour

`table_reservation.py` runs these checks on every save, in this order.

**On save (`validate`)**

- `Table {table} is already reserved for {customer_name} at {reservation_time}`: another booking of the same table on the same date overlaps this one. Two bookings overlap when one starts before the other ends, using **Duration (Hours)** (2 hours when empty). Bookings in `Cancelled`, `Completed` or `No Show` are ignored, and the record being edited is not compared with itself.
- `Party size ({n}) exceeds table capacity ({cap})`.
- `Cannot create reservation in the past`: the date and time are earlier than now. The check runs on every save, so a booking whose time has passed cannot be saved again, for example to mark it `Seated`, unless its date and time are moved.

**Before save**

- On the first save **Created By** is set to the current user and **Created On** to the current time.

**Actions**

- `cancel_reservation(reason)` sets the status to `Cancelled`, writes `Cancelled: {reason}` to **Internal Notes** when a reason is given, and sets the linked table back to `Available` if it was `Reserved`.
- `mark_no_show()` sets the status to `No Show` and frees a `Reserved` table the same way.
- `get_reservation_info()` returns the booking details (customer, contact, table, party size, date, time, duration, status, priority, requests and notes) as one record.

Changing **Status** on the form does not change the table. A table is held for a booking by setting the **Status** of the [Restaurant Table](restaurant-table.md) to `Reserved` with **Reserved By** and **Reservation Time**; the POS table selector shows those tables as reserved.

**Reports.** The [Daily Operations Report](daily-operations-report.md) counts for each date the bookings (all statuses), the `No Show` bookings and the covers (the **Party Size** of bookings that are `Seated` or `Completed`).

## Related pages

- [Tables and table reservations](../workflows/tables-and-table-reservations.md), [Restaurant POS](../workflows/restaurant-pos.md).
- [Restaurant Table](restaurant-table.md), [Daily Operations Report](daily-operations-report.md).
