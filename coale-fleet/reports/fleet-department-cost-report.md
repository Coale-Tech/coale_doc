---
title: Fleet Department Cost Report
order: 130
---

Fleet Department Cost Report totals every cost category for each fleet department and compares it with the department's budget.

![Fleet Department Cost Report for the Demo Fleet Ops department with vehicles, distance and cost categories](../images/fleet-department-cost-report-01-report.png)

## Who uses it

[Fleet Manager and System Manager](../getting-started/roles-and-permissions.md) users. Open it from **Reports > Fleet Department Cost Report**.

## Filters

| Filter | Description |
|---|---|
| Department | One department. Empty shows all. |
| Start Date, End Date | The period. |

## Columns

Department, Vehicles, Total KM, Fuel, Maintenance, Inspection, Driver, Tyres, Insurance, Compliance, Overhead, Depreciation, Maint. Team, Total Cost, Cost/KM, Budget and Variance %. A total row is added.

## Calculation

The report asks the cost engine for the department summary (see [Vehicle TCO and cost per km](vehicle-tco-and-cost-per-km.md)). Vehicles are grouped by the **Fleet Department** on the Vehicle; vehicles without one are grouped as `Unassigned`. Cost/KM is total cost divided by total km. **Budget** comes from the Budget Accounts of the department's payroll cost center for the default fiscal year, and Variance % compares the total cost with it.

In the screenshot Demo Fleet Ops - C has 5 vehicles, 5,454 km, a total cost of 1,809,569.69 and a cost per km of 331.79.

## Export and scheduling

Use **Menu > Export**, or an Auto Email Report.

## See also

- [Cost Per KM Report](cost-per-km-report.md), [Vehicle Cost Summary](../reference/vehicle-cost-summary.md)
