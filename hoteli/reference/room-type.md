---
title: Room Type
order: 300
---

A Room Type is a category of room (for example Standard, Deluxe or Twin Bed) that carries the prices and limits shared by all rooms of that category: the four meal-plan rates, maximum occupancy, extra-person rates, optional per-bed pricing and a description. Reservations are priced from the Room Type, or from a [Room Rate Plan](room-rate-plan.md) that overrides it for a period or a customer class. Each [Hotel Room](hotel-room.md) belongs to one Room Type. See [Room types and rate plans](../workflows/room-types-and-rate-plans.md).

![Room Type form in Desk for Standard, showing occupancy and the four meal plan rates](../images/room-type-01-form.png)

The image shows the form down to the Features section; the fields after it are in the table below.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Room Type Name | `room_type_name` | Data | Yes |  |
| Description | `description` | Small Text | No |  |
| Max Occupancy | `max_occupancy` | Int | No | Default `2`. |
| Room Size (sq ft) | `room_size` | Data | No |  |
| Currency | `currency` | Link | No | Link to **Currency**. Default `KES`. |
| Is Active | `is_active` | Check | No | Default `1`. |
| **Meal Plan Rates** *(section break)* | | | | |
| Room Only Rate | `room_only_rate` | Currency | No | Base rate per night for room only (no meals). |
| Bed & Breakfast Rate | `bed_breakfast_rate` | Currency | No | Rate per night including breakfast. |
| Half Board Rate | `half_board_rate` | Currency | No | Rate per night including breakfast and dinner. |
| Full Board Rate | `full_board_rate` | Currency | No | Rate per night including all meals. |
| **Per-Bed Pricing (Twin/Multi-Bed Rooms)** *(section break)* | | | | |
| Enable Per-Bed Pricing | `enable_per_bed_pricing` | Check | No | When enabled, guests are charged per bed instead of per room. Default `0`. |
| Number of Beds | `number_of_beds` | Int | Conditional | Total number of beds available in this room type. Default `1`. Shown when `eval:doc.enable_per_bed_pricing`. Required when `eval:doc.enable_per_bed_pricing`. |
| Per-Bed Rate (Room Only) | `per_bed_rate` | Currency | Conditional | Rate per bed per night (Room Only plan). Shown when `eval:doc.enable_per_bed_pricing`. Required when `eval:doc.enable_per_bed_pricing`. |
| Additional Person Per-Bed Rate | `additional_person_per_bed_rate` | Currency | No | Extra charge for additional person sharing a bed. Shown when `eval:doc.enable_per_bed_pricing`. |
| **Additional Person Pricing** *(section break)* | | | | |
| Base Occupancy | `base_occupancy` | Int | No | Number of persons included in base room rate (default 1). Default `1`. |
| Additional Adult Rate | `additional_adult_rate` | Currency | No | Charge per extra adult per night (leave blank to use Hotel Settings default). |
| Additional Child Rate | `additional_child_rate` | Currency | No | Charge per extra child per night (leave blank to use Hotel Settings default). |
| **Features & Images** *(section break)* | | | | |
| Features | `features` | Small Text | No |  |
| Room Images | `images` | Attach Image | No |  |

## Naming, structure and links

Module `hoteli`. Naming: `field:room_type_name`. Track changes is on (version history). Title field `room_type_name`. Default sort `modified` DESC. Links to: **Currency**.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Hotel Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

## Controller behaviour

`room_type.py` checks and serves rates.

**On save (`validate`)**

- **Name is unique:** `Room type '<name>' already exists`.
- **No negative rates:** `<Field name> cannot be negative` for each rate field (for example `Room Only Rate cannot be negative`).

**Methods used by the rest of the app**

- `get_rate_for_meal_plan(meal_plan)`: returns the rate for `Room Only`, `Bed & Breakfast`, `Half Board`, `Full Board` or `All Inclusive`. A meal-plan rate that is 0 falls back to the room-only rate, and `All Inclusive` uses the full-board rate. A reservation calls this when it prices a room.
- `get_additional_rates()`: the extra adult rate, extra child rate and base occupancy for the type. A blank value falls back to the defaults in [Hotel Settings](hotel-settings.md) (`default_additional_adult_rate`, `default_additional_child_rate`, `base_occupancy_for_pricing`).
- `get_available_rooms(arrival, departure)`: counts rooms of the type that are not Out of Order or Maintenance, minus the quantity booked on reservations in status Check In Arrival or Checked In whose dates overlap the window. The new-reservation page shows the result as "N available".

The Hotel web app also refuses to delete a Room Type that rooms still use (`Cannot delete room type. It is assigned to existing rooms.`); move or delete those rooms first. There are no `doc_events` in `hooks.py` for this DocType.

## Related pages

- [Room types and rate plans](../workflows/room-types-and-rate-plans.md), [Reservations](../workflows/reservations.md).
- [Room Rate Plan](room-rate-plan.md), [Hotel Room](hotel-room.md), [Hotel Reservation](hotel-reservation.md), [Hotel Settings](hotel-settings.md).
