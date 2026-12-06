---
title: Fleet Utilization
order: 150
---

Fleet Utilization shows how many days each vehicle was on a trip in a period, how many it sat idle, and how many breakdowns it had.

![Fleet Utilization for four vehicles with active days, idle days and utilization percent](../images/fleet-utilization-01-report.png)

## Who uses it

[Fleet Manager and System Manager](../getting-started/roles-and-permissions.md) users. Open it from **Reports > Fleet Utilization**.

## Filters

| Filter | Description |
|---|---|
| From Date, To Date | The period. |
| Fleet Type | National or Local. |
| Vehicle | One vehicle. |

## Columns

Vehicle, License Plate, Fleet Type, Trips, Distance (KM), Avg Dist/Trip, Period Days, Active Days, Idle Days, Utilization % and Breakdowns.

## Calculation

The report reads submitted [Trips](../reference/trip.md) with status Completed that overlap the period. For each trip the days between start and end are clipped to the period. **Active Days** is the sum, capped at the period length, **Idle Days** is the period minus active days, and **Utilization %** is active divided by period times 100. **Breakdowns** counts [Trip Breakdown](../reference/trip-breakdown.md) records by breakdown date. Vehicles with no trips and no breakdowns are left out. Rows are sorted by utilization, highest first.

In the screenshot the period is 96 days. KXX 101A has 5 trips, 1,935 km and 5.2 percent; KXX 102A and KXX 103A have 4.2 percent, KXX 103A with one breakdown; KXP 301C has 3.1 percent.

## Export and scheduling

Use **Menu > Export**, or an Auto Email Report.

## See also

- [Vehicle TCO](vehicle-tco.md), [Trip lifecycle](../workflows/trip-lifecycle.md)
