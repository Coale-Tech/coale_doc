---
title: Room types and rate plans
order: 70
---

Prices live in two places. A room type carries the standard nightly rate for each meal plan. A rate plan overrides those rates for a period or a kind of customer, such as a corporate contract or the festive season. This page shows how to set both up and how a reservation chooses between them.

**Goal:** have correct standard rates, and special rates that apply only when you want them.

**Who can do it:** the Hotel Manager role (and System Manager). Front desk staff can see room types and rate plans and pick a plan on a reservation.

## Before you start

- Decide the room types you sell (for example Standard, Deluxe, Twin Bed) and the nightly rate for each meal plan: Room Only, Bed & Breakfast, Half Board, Full Board.
- Decide the extra-person rates and the base occupancy if you charge for extra adults or children (**Enable Additional Person Pricing** in [Hotel Settings](../getting-started/hotel-settings.md)).
- For twin or dormitory rooms, decide whether you charge per bed.

## Steps

### 1. Review the room types

1. Open **Rooms > Room Types** (`/Hotel/room-types`).
2. The cards show the number of room types, active types, the average room-only rate and the maximum occupancy. Search by name or description and filter by status or occupancy.
3. Each row has **View**, **Edit** and **Deactivate**.

![Room types list](../images/room-types-and-rate-plans-01-room-types-list.png)

### 2. Read a room type

Click **View**. The page shows the status, maximum occupancy, **Pricing by Meal Plan** for the four plans, and the **Associated Rooms** with their status.

![Room type detail](../images/room-types-and-rate-plans-02-room-type-detail.png)

### 3. Add or edit a room type

1. Click **Add Room Type**, or **Edit** on an existing one.
2. **Basic Info:** name, maximum occupancy, description and the **Active Room Type** switch. An inactive type is not offered for new bookings.
3. **Pricing & Specs:** the four meal-plan rates, room size and, if needed, per-bed pricing (number of beds and the rate per bed) and the additional adult and child rates with the base occupancy. Leave an extra-person rate blank to use the Hotel Settings default.
4. **Features & Amenities** and **Images & Gallery:** descriptive information shown to staff.
5. Click **Update Room Type** (or **Create Room Type**).

![Edit room type](../images/room-types-and-rate-plans-03-room-type-edit.png)

### 4. Add a rate plan

1. Open the Rate Plans page at `/Hotel/rate-plans`. Each card shows the plan name, type, room type, status and validity dates, and the room-only rate.

   ![Rate plans list](../images/room-types-and-rate-plans-04-rate-plans-list.png)

2. Click **New Rate Plan** and fill the name, **Rate Plan Type** (Standard, Corporate, Government, Group, Promotional or Seasonal), the **Room Type**, **Valid From** and **Valid To**, the **Priority** and the four meal-plan rates. Only the room-only rate is required; a meal-plan rate left at 0 uses the room-only rate.
3. Open a plan to see its details.

![Rate plan detail](../images/room-types-and-rate-plans-05-rate-plan-detail.png)

### 5. Use a rate plan on a reservation

1. When creating a reservation ([Reservations](reservations.md)), choose the rate plan on the room row, or edit the reservation to add it.
2. Check the rate per night: it shows the plan's rate for the chosen meal plan.

## What the system does

For every room row, the reservation picks the rate in this order:

1. Per-bed pricing, when the room type has it: beds selected multiplied by the room type's per-bed rate.
2. The rate plan on the row, when the plan is active and today lies between **Valid From** and **Valid To**.
3. The room type's rate for the meal plan (the full-board rate is used for All Inclusive).
4. The room type's room-only rate.

A meal-plan rate that is 0 falls back to the room-only rate. Extra adults beyond the base occupancy and every child are added per night when additional person pricing is on, using the plan's override, then the room type rate, then the Hotel Settings default. A room type that rooms still use cannot be deleted. Details: [Room Type](../reference/room-type.md), [Room Rate Plan](../reference/room-rate-plan.md).

## Verify

- A new reservation for the room type and dates shows the expected rate per night and total.
- With a plan selected, the rate equals the plan's rate. If it equals the room type rate instead, check that the plan is active and today is inside its dates.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| `Room type '<name>' already exists` | Use a different name. |
| `<Field> cannot be negative` | Enter 0 or a positive amount (for example `Room Only Rate cannot be negative`). |
| `Valid From date must be before Valid To date` | Correct the dates of the plan. |
| `Room Only Rate must be greater than 0` | A rate plan needs a room-only rate. |
| `Cannot delete room type. It is assigned to existing rooms.` | Move or delete the rooms of that type first, or deactivate the type instead. |
