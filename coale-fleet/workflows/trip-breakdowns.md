---
title: Trip breakdowns
order: 20
---

When a vehicle stops on the road, you record a Trip Breakdown. The trip moves to Breakdown status, an emergency work order is opened for the vehicle, and you either resolve the fault and continue the trip or hand the journey to another vehicle and driver with a resumption trip.

## Before you start

- A [Trip](../reference/trip.md) that is In Progress (see [Trip lifecycle](trip-lifecycle.md)).
- For a hand-over, at least one other vehicle with Availability Available and the same fleet type and vehicle type, and an Active [Driver](../reference/driver.md) who is not on a Planned or In Progress trip.

## 1. Record the breakdown

1. Open **Fleet Management > Accidents & Claims > Trip Breakdown** and click **Add Trip Breakdown** (or go to `/desk/trip-breakdown/new`).
2. Choose the **Trip**. The **Vehicle** and **Driver** fill in. **Breakdown Date** defaults to now and **Status** to Active.
3. Describe where the vehicle stopped in **Location Description**. Optionally set the map location.
4. Enter the **Breakdown Description**, the **Breakdown Type** (Mechanical, Electrical, Tyre, Accident or Other) and the **Severity**: `Minor (Vehicle Driveable)` or `Major (Vehicle Undriveable)`.
5. Add **Photos** and an **Estimated Cost** if you have them.

![New Trip Breakdown form for a mechanical fault](../images/trip-breakdowns-01-new-breakdown.png)

6. Click **Save**.

If the trip is not In Progress, the save stops with `Trip must be In Progress to create a breakdown record`.

## 2. What the system does

On save, the system:

- Sets the trip status to **Breakdown** and copies the breakdown date, location and status to the trip's **Trip Control** tab.
- Creates an Emergency [Fleet Work Order](../reference/fleet-work-order.md) for the vehicle (priority Urgent, status Pending) and links it in **Work Order**. The message `Emergency Work Order {0} created automatically` shows its number.

![The trip in Breakdown status](../images/trip-breakdowns-02-trip-in-breakdown.png)

![The emergency work order created for the breakdown](../images/trip-breakdowns-03-emergency-work-order.png)

The work order is a Draft. Plan the repair on it, add parts and costs, and submit it as described on the [Fleet Work Order](../reference/fleet-work-order.md) page.

## 3a. The vehicle is repaired: resolve the breakdown

1. Open the Trip Breakdown, set **Status** to **Resolved** and enter the **Actual Cost** and **Resolution Notes**.
2. Click **Save**.

The trip returns to **In Progress**, and its **Breakdown Status** reads Resolved. Complete the trip as usual.

## 3b. The vehicle cannot continue: reassign the trip

1. Open the Active Trip Breakdown, click **Actions** and then **Reassign Trip**.
2. Choose the replacement **Vehicle** and **Driver** from the lists. Only available vehicles of the same fleet and vehicle type, and Active drivers without a Planned or In Progress trip, are offered. If the dialog says `No available vehicles found for reassignment`, make a vehicle available first.
3. Click **Create Resumption Trip**.

![Breakdown reassigned, with the resumption trip and the work order linked](../images/trip-breakdowns-04-reassigned.png)

The breakdown status becomes **Reassigned**, **Resolution Date** is filled, and **Resumption Trip** shows the new trip.

The resumption trip is a **Draft** copy of the original: same route, origin, destination, planned dates, company and cost settings, with the chosen vehicle and driver, and without expenses, fuel entries or a Journal Entry.

![Resumption trip in Draft](../images/trip-breakdowns-05-resumption-trip.png)

Then:

1. Open the resumption trip and check **Start Odometer**. It is copied from the original trip's End Odometer or Start Odometer, not read from the new vehicle. Correct it to the new vehicle's odometer.
2. Submit and start the resumption trip, issue fuel for it, and complete it ([Trip lifecycle](trip-lifecycle.md)).
3. Cancel the original trip when it is no longer needed. It stays in Breakdown status until you do. Cancel it from its form as described in [Cancel a trip](trip-lifecycle.md#cancel-a-trip).

## Verify

- The trip shows the status **Breakdown** and, on the **Trip Control** tab, the breakdown location and status.
- The Trip Breakdown shows a **Work Order**, and that work order exists with maintenance type Emergency.
- After a hand-over, the breakdown reads **Reassigned** and the resumption trip number appears on both the breakdown and the original trip.

## Common errors

| Message | Cause and fix |
|---|---|
| `Trip must be In Progress to create a breakdown record` | The trip is not In Progress or Breakdown. Start it first. |
| `Can only create resumption for active breakdowns` | The breakdown is Resolved or Reassigned. Create the resumption trip while it is Active. |
| `Resumption trip already exists: {0}` | Open the existing resumption trip. |
| `No available vehicles found for reassignment` | No vehicle of the same fleet type and vehicle type is available. Free one, or create the trip by hand. |

## See also

- [Trip Breakdown](../reference/trip-breakdown.md)
- [Trip](../reference/trip.md), [Trip lifecycle](trip-lifecycle.md)
- [Fleet Work Order](../reference/fleet-work-order.md)
- [Fleet Accident Report](../reference/fleet-accident-report.md)
