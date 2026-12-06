---
title: Route Profitability
order: 160
---

Route Profitability compares each route's planned and actual distance, fuel use and cost per kilometre, and notes routes that run long.

![Route Profitability with trips, distance variance, fuel and cost per kilometre for three routes](../images/route-profitability-01-report.png)

## Who uses it

[Fleet Manager and System Manager](../getting-started/roles-and-permissions.md) users. Open it from **Reports > Route Profitability**.

## Filters

| Filter | Description |
|---|---|
| From Date, To Date | Range applied to the date the Trip was created. |
| Route | One [Route](../reference/route.md). |
| Fleet Type | National or Local. |

## Columns

Route, Total Trips, Planned Distance (Km), Actual Distance (Km), Distance Variance %, Total Fuel (L), Fuel Per KM (L), Total Cost, Cost Per KM and Note.

## Calculation

The report reads submitted [Trips](../reference/trip.md) with status Completed, grouped by route and ordered by total cost, highest first. Distance Variance % is actual minus planned, divided by planned. Fuel Per KM is litres divided by actual distance and Cost Per KM is total cost divided by actual distance. **Note** reads `Actual distance exceeds planned by more than 10%` when the variance is above 10 percent.

In the screenshot RT-2026-0002, -0003 and -0004 have 6, 5 and 6 trips with total costs of 200,254.13, 89,428.10 and 53,519.33.

## Export and scheduling

Use **Menu > Export**, or an Auto Email Report.

## See also

- [Fleet Cost Analysis](fleet-cost-analysis.md), [Route](../reference/route.md)
