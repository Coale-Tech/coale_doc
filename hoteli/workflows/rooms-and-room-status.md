---
title: Rooms and room status
order: 60
---

Rooms are the inventory you sell. This page covers the three places you work with them: **Room Overview** (the list of rooms and their status), the **New Room** form, and the **Day Board**, a live picture of the hotel for today with the actions you need at the front desk.

**Goal:** know which rooms are free, which are occupied and which are not ready, and add or change rooms.

**Who can do it:** the Front Desk and Hotel Manager roles can view, create and edit rooms and use the Day Board. Only the Hotel Manager can delete a room in Desk (see [Roles and permissions](../getting-started/roles-and-permissions.md)).

## Before you start

- Create the [Room Types](../reference/room-type.md) first ([Room types and rate plans](room-types-and-rate-plans.md)); a room needs one.
- Decide the room numbers, floors and wings.

## Steps

### 1. See the rooms

1. Open **Rooms > Room Overview** (`/Hotel/rooms`).
2. The tabs **All Rooms**, **Available**, **Occupied** and **Out of Order** show the counts for each state. The statistics show available rooms, total capacity and the occupancy rate.
3. Use the search box (room number, type or amenities) and the filters for type, capacity and dates. Each row has quick actions such as **Check In** and **Book**.

![Room Management list, available rooms](../images/rooms-and-room-status-01-rooms-available.png)

The **Rate** column shows the figure typed on the room itself. Reservations are always priced from the room type and rate plans, so manage prices in [Room types and rate plans](room-types-and-rate-plans.md).

### 2. Open a room

Click a room to see its details: room number, type, floor, maximum occupancy, bed type, **Current Status**, **Housekeeping Status**, **Maintenance Status**, last cleaned and next cleaning due. **Edit** changes the room.

![Room detail](../images/rooms-and-room-status-02-room-detail.png)

### 3. Add a room

1. Click **Add Room**. The form has five tabs; the **Summary** tab shows what will be created.
2. **Basic Info:** room number, room type, floor, building or wing and starting status.

   ![New room, Basic Info](../images/rooms-and-room-status-03-new-room-form.png)

3. **Specifications:** maximum occupancy, bed type (King, Queen, Double, Twin or Suite) and room size.

   ![New room, Specifications](../images/rooms-and-room-status-04-new-room-specifications.png)

4. **Pricing & Features:** the room's standard rate, currency, features, and policies for smoking and pets.

   ![New room, Pricing & Features](../images/rooms-and-room-status-05-new-room-pricing.png)

5. **Housekeeping & Maintenance:** housekeeping status (Clean, Dirty, In Progress or Inspected), maintenance status (Good, Needs Repair or Under Maintenance), last cleaned and next cleaning due.

   ![New room, Housekeeping & Maintenance](../images/rooms-and-room-status-06-new-room-housekeeping.png)

6. **Summary:** check the room, then click **Create Room**.

   ![New room, Summary](../images/rooms-and-room-status-07-new-room-summary.png)

### 4. Use the Day Board

1. Open **Rooms > Day Board** (`/Hotel/rooms/day`). The cards show occupied rooms out of the total, arrivals due, departures due, rooms dirty and the unpaid balance of in-house stays.
2. Pick a view: **Rack**, **Board** or **List**. Filter chips show the number of rooms in each state: **Vacant**, **Arriving**, **Occupied**, **Overdue**, **Dirty** and **Out of order**. **All blocks** limits the board to one block, and the search box finds a room or a guest.
3. The strip under the board lists arrivals that still have no room, and the rooms that are ready to assign.

![Day Board filtered to vacant rooms](../images/rooms-and-room-status-08-day-board-vacant-filter.png)

4. Click an occupied room. The panel on the right shows the guest, stay dates, reservation number and unpaid balance, and the buttons **Record payment**, **Check out**, **Add charge**, **Extend stay**, **Move room**, **Folio** and **Open stay**.

![Day Board with a stay panel](../images/rooms-and-room-status-09-day-board-stay-panel.png)

A room shows one state at a time, in this order of importance: out of order, overdue, departing, occupied, arriving, dirty, vacant.

### 5. Take a room out of service

Open the room in Desk (`/desk/hotel-room`) and click **Mark for Maintenance**, with a reason. The room status becomes **Maintenance**, so it cannot be sold, and the reason is added as a comment. For work orders see [Maintenance](maintenance.md).

## What the system does

- When a guest checks in, the room becomes **Occupied** (or **Partially Occupied** if beds remain) and its housekeeping status is set to **Dirty**. At check-out the room becomes **Available** and **Dirty**, ready for [Housekeeping](housekeeping.md). A cleaning task is created when a room becomes occupied without being clean.
- An occupied room gets its **Next Cleaning Due** set to tomorrow.
- Room numbers are unique, and maximum occupancy is at least 1.
- Deleting an occupied room is refused.
- When the room type has per-bed pricing, the number of beds follows the room type and **Beds Available** is worked out for you.

See [Hotel Room](../reference/hotel-room.md).

## Verify

- The new room appears in the list with the status you set and the right type.
- After check-in the Day Board counts it under **Occupied** and **Dirty**.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| `Room number <n> already exists` | Choose another number. |
| `Maximum occupancy must be at least 1` | Enter 1 or more. |
| `Room <n> has no available beds` | Every bed in the room is taken. |
| `Room <n> is not available for check-in (Status: <status>)` | The room is occupied, in maintenance or out of order. |
| `Room <n> is not occupied` | The room has no guest to check out. |
| A room cannot be deleted | The room is occupied; check the guest out first. |
