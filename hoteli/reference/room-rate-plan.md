---
title: Room Rate Plan
order: 290
---

A Room Rate Plan is a named price list for one [Room Type](room-type.md): a plan type (Standard, Corporate, Government, Group, Promotional or Seasonal), optional validity dates, a priority and the four meal-plan rates. When a clerk picks a rate plan on a reservation room, its rates replace the Room Type rates for as long as the plan is active and valid. Use plans for corporate contracts, seasonal pricing and promotions without changing the base rates. See [Room types and rate plans](../workflows/room-types-and-rate-plans.md).

![Room Rate Plan form in Desk for a corporate weekday plan, showing validity period and meal plan rates](../images/room-rate-plan-01-form.png)

The image shows the form down to the extra-person override; the remaining fields are in the table below.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Rate Plan Name | `rate_plan_name` | Data | Yes |  |
| Rate Plan Type | `rate_plan_type` | Select | Yes | Options: `Standard`, `Corporate`, `Government`, `Group`, `Promotional`, `Seasonal`. Default `Standard`. |
| Room Type | `room_type` | Link | Yes | Link to **Room Type**. |
| Is Active | `is_active` | Check | No | Default `1`. |
| Priority | `priority` | Int | No | Higher priority rate plans take precedence when multiple plans apply. Default is 0. Default `0`. |
| **Validity Period** *(section break)* | | | | |
| Valid From | `valid_from` | Date | No | Leave blank for always valid (from the beginning). |
| Valid To | `valid_to` | Date | No | Leave blank for no end date. |
| **Meal Plan Rates** *(section break)* | | | | |
| Room Only Rate | `room_only_rate` | Currency | Yes | Rate per night for room only (no meals). |
| Bed & Breakfast Rate | `bed_breakfast_rate` | Currency | No | Rate per night including breakfast. |
| Half Board Rate | `half_board_rate` | Currency | No | Rate per night including breakfast and dinner. |
| Full Board Rate | `full_board_rate` | Currency | No | Rate per night including all meals. |
| **Additional Person Pricing Override** *(section break)* | | | | |
| Additional Adult Rate | `additional_adult_rate` | Currency | No | Charge per extra adult per night (leave blank to use Room Type default). |
| Additional Child Rate | `additional_child_rate` | Currency | No | Charge per extra child per night (leave blank to use Room Type default). |
| **Additional Information** *(section break)* | | | | |
| Description | `description` | Small Text | No |  |

## Naming, structure and links

Module `hoteli`. Naming: `format:RATE-{room_type}-{####}`. Track changes is on (version history). Title field `rate_plan_name`. Default sort `modified` DESC. Links to: **Room Type**.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Hotel Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Hotel User | Yes |  |  |  |  |  |  |  |  |

## Controller behaviour

`room_rate_plan.py` validates the plan on save and answers rate lookups.

- **Dates:** `Valid From date must be before Valid To date` when both are set. Leave **Valid From** blank for "valid from the beginning" and **Valid To** blank for "no end".
- **Rates:** `Room Only Rate must be greater than 0`, and `<Field name> cannot be negative` for the other three rates.
- `get_rate_for_meal_plan(meal_plan)`: returns the plan's rate for the meal plan. Bed & Breakfast, Half Board and Full Board fall back to the room-only rate when left at 0; `All Inclusive` uses the full-board rate.

**How a reservation uses it.** The reservation reads the plan only when it is **Is Active** and today lies between **Valid From** and **Valid To**. An inactive plan, a plan that has not started or one that has ended is ignored silently and the Room Type rate is used instead, so check the dates when a quoted rate does not appear. The reservation uses the plan chosen on its room row, so **Priority** is guidance for staff when several plans cover the same room type (a higher number means the preferred plan); the extra adult and child rates, when filled in, are used instead of the Room Type and Hotel Settings values for rooms booked on the plan. There are no `doc_events` in `hooks.py` for this DocType.

## Related pages

- [Room types and rate plans](../workflows/room-types-and-rate-plans.md), [Reservations](../workflows/reservations.md).
- [Room Type](room-type.md), [Hotel Reservation](hotel-reservation.md).
