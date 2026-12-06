---
title: Cost Per KM Report
order: 110
---

Cost Per KM Report shows, for each vehicle, every cost category for a period and the total cost per kilometre.

![Cost Per KM Report listing vehicles with their distance and cost categories for September to December 2026](../images/cost-per-km-report-01-report.png)

## Who uses it

[Fleet Manager and System Manager](../getting-started/roles-and-permissions.md) users. Open it from **Reports > Cost Per KM Report**, or from **Actions > View Cost Trends** on a [Vehicle Cost Summary](../reference/vehicle-cost-summary.md).

## Filters

| Filter | Description |
|---|---|
| From Date | Start of the period. Defaults to the start of the year. Internal name `period_start`. |
| To Date | End of the period. Internal name `period_end`. When either date is empty the report uses the previous month. |
| Vehicle | One vehicle. |
| Fleet Type | National or Local, taken from the vehicle's submitted Trips. |
| Vehicle Type | Free text match on the vehicle type. |

The report also reads `department` and `region` when they are passed in a link, but the form shows no field for them.

## Columns

Vehicle, Plate, Fleet Type, Veh. Type, Trips, KM, Fuel, Maintenance, Repairs, Tyres, Inspection, Compliance, Driver, Maint. Team, Insurance, Overhead, Depreciation, Total Cost and KES/KM. The last row is **TOTAL**.

## Calculation

The report asks the cost engine in `fleet_cost_analytics.py` for the cost of every active vehicle in the period (see [Vehicle TCO and cost per km](vehicle-tco-and-cost-per-km.md)) and then applies your filters. Trailers are left out. Vehicles with no kilometres are listed last. A vehicle's fleet type is National when any of its submitted Trips is National. The TOTAL row adds the rows and divides the total cost by their total distance.

In the screenshot the period is 01-09-2026 to 05-12-2026 with Fleet Type National: five vehicles and 5,454 km in total. KXD 904A has one trip and 0 km, so it sorts last.

## Slow runs and background reports

The report calculates all active vehicles, so a run can take 10 seconds or more. When a run is slow, Frappe can mark the report as a background (prepared) report and show `This is a background report. Please set the appropriate filters and then generate a new one.` Choose **Generate New Report**, wait for the notification and open the result.

![Background report notice with the Generate New Report button](../images/cost-per-km-report-02-background-report.png)

> **Unverified:** The background-report notice appeared after slow runs on the test site. Whether it appears on your site depends on how long the report takes there.

## Export and scheduling

Use **Menu > Export**, or an Auto Email Report. A background report keeps its saved results in Prepared Report.

## See also

- [Vehicle Cost Summary](../reference/vehicle-cost-summary.md)
- [Fleet Running Cost Report](fleet-running-cost-report.md)
