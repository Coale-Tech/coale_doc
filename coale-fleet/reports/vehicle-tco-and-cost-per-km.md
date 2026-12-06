---
title: Vehicle TCO and cost per km
order: 180
---

Several reports and the Vehicle Cost Summary show a cost per kilometre, but they do not all use the same source; this page explains where each figure comes from.

## Two calculations

| Calculation | Used by | Source |
|---|---|---|
| Cost engine (`fleet_cost_analytics.py`) | [Cost Per KM Report](cost-per-km-report.md), [Fleet Running Cost Report](fleet-running-cost-report.md), [Fleet Department Cost Report](fleet-department-cost-report.md) | One function totals ten cost categories for a vehicle and period |
| Vehicle Cost Summary | [Vehicle Cost Summary](../reference/vehicle-cost-summary.md) document | Recalculated on every save of the record |
| Trip-based reports | [Fleet Cost Analysis](fleet-cost-analysis.md), [Route Profitability](route-profitability.md), [Vehicle TCO](vehicle-tco.md) | Completed Trips, plus work orders and claims in Vehicle TCO |

## What the cost engine totals

For one vehicle and period it totals fuel, maintenance and repairs, tyres, inspection, compliance, driver, maintenance team, insurance, overhead and depreciation, and divides the total by the kilometres.

- **Driver cost** is the Salary Slip of the first driver on the period's Trips. If there is none, the Employee's cost to company is prorated by days over 30.
- **Insurance** includes the vehicle's annual inspection cost.
- **Maintenance** includes tyre purchases and retreads, and the amortised tyre cost is added as well.
- **Fleet totals:** for all vehicles it returns the sum, plus the highest, lowest and average cost per km and the number of vehicles above the average.
- **Trends:** the cost trend runs the calculation month by month, for 12 months by default.

## How it differs from the Vehicle Cost Summary

The Vehicle Cost Summary document keeps its own calculation. It adds the amortised tyre cost but leaves the tyre purchase cost out of the total, works out distance from Trips (or the Vehicle Log), and rates the result against a benchmark. Both read the same Trips, work orders, Salary Slips, cost centers and expenses, but the two can give different totals for the same vehicle and period, so use one source when you compare periods.

## Other references

The report names, filters and the `generate_cost_summary` entry points are listed in [SPA and API reports](spa-and-api-reports.md); this page does not repeat them. Report pages such as [Vehicle TCO](vehicle-tco.md) show the columns and a worked example for each report.

## See also

- [Fleet costs workflow](../workflows/fleet-costs.md)
- [Fleet Cost Center](../reference/fleet-cost-center.md), [Fleet Expense](../reference/fleet-expense.md)
