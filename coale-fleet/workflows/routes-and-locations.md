---
title: Routes and locations
order: 30
---

Build the places your vehicles go and the routes between them once, so every trip starts with the right distance, expected fuel and standard costs. You create Fleet Locations first, then a Route that joins two of them, with optional stops and fixed expenses.

## Before you start

- [Trip Expense Types](../reference/trip-expense-type.md) with an expense account, for each cost you will attach to the route (for example Toll and Parking).
- Optional: a [Fleet Region](../reference/fleet-region.md) to group routes.
- The coordinates of each place, if you want a circular geozone.

## 1. Create the locations

1. Open **Fleet Management > Setup > Fleet Location** and click **Add Fleet Location**.
2. Enter the **Location Name**. It becomes the record name.
3. Leave **Geozone Type** at **Circle** and enter **Latitude**, **Longitude** and **Radius (meters)**, or choose **Polygon** and paste the outline into **Polygon Coordinates**.
4. Click **Save**.

![Fleet Location with a circular geozone and its map](../images/routes-and-locations-02-location-form.png)

The map under **Location Details** is built from the values you enter when you save. A Circle needs latitude, longitude and a radius greater than 0; a Polygon needs at least three `[longitude, latitude]` pairs. The messages are listed on [Fleet Location](../reference/fleet-location.md#what-happens-when-you-save).

Repeat for the origin, the destination and any stops, such as a fuel station or a weighbridge.

## 2. Create the route

1. Open **Fleet Management > Route** and click **Add Route** (or go to `/desk/route/new`).
2. Enter the **Route Name**. Optionally add a **Route Code**, **Route Type** (One Way or Round Trip) and **Description**.
3. Choose the **Origin** and **Destination**. The two names fill in. They must be different locations.
4. Under **Metrics**, enter the **Distance (Km)** (greater than 0), the **Estimated Time (Hours)** and the **Standard Fuel Consumption (L)**.

![New Route form with origin, destination and metrics](../images/routes-and-locations-03-new-route.png)

5. Optionally choose a **Fleet Region**.

## 3. Add stops and fixed expenses

1. Expand **Waypoints & Path**. In **Waypoints**, add a row per stop: choose the **Location**, enter the **Stop Duration (Min)** and tick **Mandatory Stop** for stops the driver must make. Optionally draw the **Route Path** on the map and set the **Allowed Deviation (Km)**.
2. Expand **Fixed Expenses**. Add a row per usual cost: **Expense Type**, **Amount** and, if you know the payee, **Party Type** and **Party**.
3. Tick **Auto-add to Trip** on the rows that every trip must carry, such as a toll. Leave it clear for costs that only sometimes occur, such as parking.
4. Click **Save**.

![Route with two waypoints and two fixed expenses; only the toll is added to trips automatically](../images/routes-and-locations-01-route-form.png)

**Total Fixed Expenses** shows the sum of the rows flagged **Auto-add to Trip** (1,500 in the screenshot, although parking adds 300).

![Route list](../images/route-02-list.png)

## What the route does for a trip

When you save a new [Trip](../reference/trip.md) with this route:

- Origin, Destination, Planned Distance (from **Distance (Km)**) and Fuel Allocated (from **Standard Fuel Consumption (L)**) are filled in.
- Each fixed expense flagged **Auto-add to Trip** is added to the trip's Expenses with the description `Standard route expense`. The trip's **Total Expenses** includes them, and the Journal Entry posted at completion debits them.
- When a trip on the route is completed, the route's **Total Trips Completed**, **Avg Cost Per KM** and **Avg Fuel Per KM** (under **Route Analytics**) are recalculated.

The **Toll Cost** field on the route is not copied to trips. Add the toll as a fixed expense to charge it.

## Verify

- Create a trip with the route: Planned Distance and Fuel Allocated match the route and the flagged expense rows are present.
- After completing a trip, the route's **Total Trips Completed** increases by one.

## Common errors

| Message | Cause and fix |
|---|---|
| `Distance must be greater than 0 km` | Enter a positive distance. |
| `Origin and Destination cannot be the same location` | Choose two different locations. |
| `Latitude and Longitude are required for Circle geozones` | Fill both coordinates on the location. |
| `Radius must be greater than 0 for Circle geozones` | Enter a radius in meters. |
| `Polygon Coordinates are required for Polygon geozones` | Paste the outline, or switch to Circle. |
| `Invalid polygon coordinates JSON: {0}` | The text is not a JSON list of at least three coordinate pairs. |

## See also

- [Route](../reference/route.md), [Fleet Location](../reference/fleet-location.md), [Fleet Region](../reference/fleet-region.md)
- [Trip lifecycle](trip-lifecycle.md)
- [Trip Expense Type](../reference/trip-expense-type.md)
