---
title: Restaurant Table
order: 280
---

A Restaurant Table is one table of the dining room: its number, the section it belongs to, how many guests it seats, its current status, and, while a guest is seated, the order and waiter attached to it. The restaurant POS lists these records in the table selector, and a table is marked **Occupied** when the order for it is paid. [Table Reservation](table-reservation.md) records hold advance bookings for a table. See [Tables and table reservations](../workflows/tables-and-table-reservations.md) and [Restaurant POS](../workflows/restaurant-pos.md).

**Open it:** Hotel workspace > Restaurant & Kitchen > **Restaurant Table**, or `/desk/restaurant-table`.

![Restaurant Table list with the table number, section, capacity and status columns](../images/restaurant-table-01-list.png)

![Restaurant Table form for a table in the Terrace section](../images/restaurant-table-02-form.png)

The form shows the Reservation Details and Settings sections collapsed; they are in the table below.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Naming Series | `naming_series` | Select | Yes | Options: `TBL-.YYYY.-`, `TABLE-.YYYY.-`. The document name is the series plus a number, for example `TBL-2026-00003`. |
| Table Number | `table_number` | Data | Yes | Unique. The number or label staff see on the POS, for example `T3`. |
| Table Name | `table_name` | Data | No | Longer label. |
| Section | `section` | Data | No | Free text naming the dining area, for example `Terrace`. The POS table selector groups tables by this text and offers it in its **Section** filter. Tables with no section are grouped under `Main Hall`. |
| Capacity | `capacity` | Int | Yes | Number of seats, from 1 to 50. The POS filters tables by capacity and a reservation cannot exceed it. |
| Status | `status` | Select | Yes | Options: `Available`, `Occupied`, `Reserved`, `Cleaning`, `Out of Order`. Default `Available`. |
| **Table Details** *(section break)* | | | | |
| Description | `description` | Small Text | No |  |
| Location Details | `location_details` | Small Text | No | For example "by the window". |
| X Position | `x_position` | Float | No | Horizontal position of the table in the POS floor plan view, as a percentage of the plan width. |
| Y Position | `y_position` | Float | No | Vertical position in the floor plan view. |
| Width | `width` | Float | No | Size of the table symbol in the floor plan view. |
| Height | `height` | Float | No | Size of the table symbol in the floor plan view. |
| **Current Order** *(section break)* | | | | |
| Current Order | `current_order` | Link | No | Link to **Sales Invoice**. Read-only. The restaurant invoice that occupies the table. |
| Occupied Since | `occupied_since` | Datetime | No | Read-only. Set when the status becomes `Occupied`; the POS shows it as "Occupied for ...". |
| Waiter Assigned | `waiter_assigned` | Link | No | Link to **Employee**. The waiter looking after the table. |
| Estimated Wait Time (minutes) | `estimated_wait_time` | Int | No |  |
| Special Notes | `special_notes` | Small Text | No |  |
| **Reservation Details** *(section break, collapsible)* | | | | |
| Is Reserved | `is_reserved` | Check | No | Default `0`. |
| Reserved By | `reserved_by` | Data | No | Shown when **Is Reserved** is ticked. Required when the status is `Reserved`. |
| Reservation Time | `reservation_time` | Datetime | No | Shown when **Is Reserved** is ticked. Required when the status is `Reserved`; it cannot be in the past. |
| Reservation Notes | `reservation_notes` | Small Text | No | Shown when **Is Reserved** is ticked. |
| **Settings** *(section break, collapsible)* | | | | |
| Is Active | `is_active` | Check | No | Default `1`. Only active tables are offered in the POS table selector and counted in the restaurant analytics. |
| Priority Seating | `priority_seating` | Check | No | Default `0`. The POS marks the table with a crown icon. |
| Allow Smoking | `allow_smoking` | Check | No | Default `0`. Shown in the table details. |
| Wheelchair Accessible | `is_wheelchair_accessible` | Check | No | Default `0`. The POS marks the table with an accessibility icon. |
| Minimum Order Amount | `minimum_order_amount` | Currency | No | Shown in the POS table list and table details as the minimum order. |

## Naming, structure and links

Module `hoteli`. Naming: `naming_series:`. Track changes is on (version history). Title field `table_number`. Default sort `modified` DESC. Links to: **Employee**, **Sales Invoice**. The **Section** field is plain text; it is not a link to [Restaurant Section](restaurant-section.md).

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Restaurant Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Restaurant Staff | Yes | Yes |  |  | Yes | Yes | Yes | Yes |  |

## Controller behaviour

`restaurant_table.py` validates every save and provides the actions used by the POS and the reservation screens.

**On save (`validate`)**

- `Table capacity must be greater than 0` and `Table capacity cannot exceed 50 guests`.
- `Occupied table must have a current order`: the status is `Occupied` and **Current Order** is empty. Because **Current Order** is read-only, a table can be set to `Occupied` only by the system when an order is attached to it.
- `Reserved by is required when table is reserved` and `Reservation time is required when table is reserved`: the status is `Reserved` and **Reserved By** or **Reservation Time** is empty.
- `Reservation time cannot be in the past`: **Reservation Time** is earlier than now while the status is `Reserved`.
- When the status is anything other than `Occupied`, **Current Order**, **Occupied Since** and **Waiter Assigned** are cleared. This is how a table is returned to service from the form: set **Status** to `Available` and save.

**Before save and after save**

- **Occupied Since** is set to the current time when the status changes to `Occupied`.
- After every save a realtime event `table_status_updated` (table, number, status, current order, capacity) is published to the `restaurant` room. Open POS table selectors update at once; they also refresh every 30 seconds.

**Actions** used by the rest of the app

| Action | Allowed from | Result and messages |
|---|---|---|
| `occupy_table(order, waiter)` | `Available`, `Reserved` | Status `Occupied`, sets the order, waiter and time, clears the reservation fields. `Table {0} is not available for occupation` otherwise. |
| `free_table()` | `Occupied` | Status `Available`, clears the order, waiter and time. `Table {0} is not occupied` otherwise. |
| `reserve_table(reserved_by, reservation_time, notes)` | `Available` | Status `Reserved`, ticks **Is Reserved**. `Table {0} is not available for reservation` otherwise. |
| `mark_cleaning()` | `Available`, `Occupied` | Status `Cleaning`, clears the order. Message `Table {0} marked for cleaning`. Otherwise `Cannot mark table {0} for cleaning - table in {1} status`. |
| `mark_out_of_service(notes)` | any except `Occupied` | Status `Out of Order`, clears the order, reservation fields and waiter; **Special Notes** is set to the reason, or `Out of service for maintenance`. Message `Table {0} marked out of service`. `Cannot mark occupied table {0} out of service. Please free the table first.` for an occupied table. |
| `mark_available()` | any except `Occupied` | Status `Available`, clears the order, reservation fields, time and waiter; a note containing `out of service` is cleared. Message `Table {0} marked as available`. `Cannot mark occupied table available. Please use free_table() instead.` for an occupied table. |

`get_table_layout(section)` returns the active tables ordered by section and table number, optionally for one section. The POS reads the same list through the restaurant API (`get_restaurant_tables`), which also exposes the update actions (`open_table`, `close_table`, `update_table_status` with `occupy`, `free`, `reserve`, `clean`, `out_of_service` and `available`).

**When the POS changes a table.** A table becomes `Occupied` when the restaurant [Sales Invoice](../workflows/restaurant-pos.md) for it is submitted at payment; the order is attached as **Current Order**. Cancelling the last order of the table returns it to `Available`. A table can also be returned to `Available` from this form by setting **Status**, as described above. The Sales Invoice check `Table {0} is already occupied. Please free the table first or add items to existing order.` is raised when an invoice is saved for a table that is already occupied, and `Guest count ({0}) exceeds table capacity ({1})` when the guest count is above **Capacity**.

## Related pages

- [Tables and table reservations](../workflows/tables-and-table-reservations.md), [Restaurant POS](../workflows/restaurant-pos.md).
- [Table Reservation](table-reservation.md), [Restaurant Section](restaurant-section.md), [Restaurant Settings](restaurant-settings.md), [Kitchen Bar Order](kitchen-bar-order.md).
