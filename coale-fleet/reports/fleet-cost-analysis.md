---
title: Fleet Cost Analysis
order: 120
---

Fleet Cost Analysis totals the cost of completed trips by vehicle and route, with subtotals for each fleet type.

![Fleet Cost Analysis with a row for each vehicle and route and a subtotal](../images/fleet-cost-analysis-01-report.png)

## Who uses it

[Fleet Manager and System Manager](../getting-started/roles-and-permissions.md) users. Open it from **Reports > Fleet Cost Analysis**.

## Filters

| Filter | Description |
|---|---|
| From Date, To Date | Date range on the trip end. Defaults to the last month. |
| Fleet Type | National or Local. |
| Vehicle | One vehicle. |
| Route | One [Route](../reference/route.md). |

## Columns

Vehicle, License Plate, Fleet Type, Route, Trips, Distance (KM), Fuel Cost, Trip Expenses, Maintenance, Total Cost and Cost/KM. Each fleet type ends with a row labelled `Subtotal: <fleet type>`.

## Calculation

The report reads submitted [Trips](../reference/trip.md) with status Completed whose **Actual End** is in the range, grouped by vehicle, fleet type and route. Fuel Cost and Trip Expenses come from the Trip. Maintenance is the total of submitted [Fleet Work Orders](../reference/fleet-work-order.md) for the vehicle, by posting date, and is shown on every route row of that vehicle. Total Cost is the sum of the three and Cost/KM is the total divided by the distance.

In the screenshot there are 11 rows, 17 trips and 5,454 km. Because maintenance is repeated on each route row of a vehicle, add the vehicle's rows with care; use [Vehicle TCO](vehicle-tco.md) for one figure per vehicle.

## Export and scheduling

Use **Menu > Export**, or an Auto Email Report.

## See also

- [Vehicle TCO](vehicle-tco.md), [Route Profitability](route-profitability.md)
