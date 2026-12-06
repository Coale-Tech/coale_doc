---
title: Vehicle TCO
order: 170
---

Vehicle TCO gives the total cost of owning and running each vehicle in a period: trips, maintenance and accident cost.

![Vehicle TCO for four vehicles with trip cost, maintenance, accident cost and cost per kilometre](../images/vehicle-tco-01-report.png)

## Who uses it

[Fleet Manager and System Manager](../getting-started/roles-and-permissions.md) users. Open it from **Reports > Vehicle TCO**.

## Filters

| Filter | Description |
|---|---|
| From Date, To Date | The period. Defaults to the last three months. |
| Vehicle | One vehicle. |
| Fleet Type | National or Local. |

## Columns

Vehicle, License Plate, Fleet Type, Trip Cost, Fuel Cost, Maintenance, Accident Cost, Total Cost, Distance (KM) and Cost/KM. A TOTAL row is added.

## Calculation

- **Trip Cost, Fuel Cost and Distance** come from submitted [Trips](../reference/trip.md) with status Completed whose Actual End is in the period.
- **Maintenance** is the total of submitted [Fleet Work Orders](../reference/fleet-work-order.md) by posting date.
- **Accident Cost** is, for each submitted [Fleet Insurance Claim](../reference/fleet-insurance-claim.md) that is Settled or Rejected with a filing date in the period, the claim amount minus the settlement plus the excess, never below 0.
- **Total Cost** is Trip Cost plus Maintenance plus Accident Cost. Fuel Cost is shown for information; it is already part of Trip Cost.
- **Cost/KM** is Total Cost divided by Distance.

Vehicles with no activity are left out.

In the screenshot four vehicles total 455,963.04 over 5,292 km, which is 86.16 per km; KXX 103A carries an accident cost of 40,000.

## Export and scheduling

Use **Menu > Export**, or an Auto Email Report.

## See also

- [Vehicle TCO and cost per km](vehicle-tco-and-cost-per-km.md), [Fleet Cost Analysis](fleet-cost-analysis.md)
