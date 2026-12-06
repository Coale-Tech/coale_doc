---
title: Vehicle Cost Summary
order: 140
---

A Vehicle Cost Summary adds up what one vehicle cost over a period, by category, and compares the cost per kilometre with a benchmark.

![Vehicle Cost Summary for KXX 101A in September 2026, showing distance, total cost and the efficiency indicator](../images/vehicle-cost-summary-01-form-summary.png)

- DocType: `Vehicle Cost Summary` (module Fleet Management), standard.
- Title field: `vehicle`.
- Track changes: yes.
- Linked DocTypes: Vehicle.

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes |  |  |  |  |  | Yes | Yes |

The record has no naming rule, so its name is a generated code. The form title shows the vehicle.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Vehicle & Period** | | Section | | |
| Vehicle | `vehicle` | Link | Yes | Vehicle the summary is for. Links to Vehicle. Shown in list view. |
| License Plate | `vehicle_license_plate` | Data |  | License plate, copied from the vehicle. Read-only. |
| Period Start | `period_start` | Date | Yes | First day of the period. Shown in list view. |
| Period End | `period_end` | Date | Yes | Last day of the period. It cannot be before the start. |
| **Summary** | | Section | | |
| Total Distance (KM) | `total_distance_km` | Float |  | Kilometres from completed Trips; when there are none, from the Vehicle Log odometer. Read-only. |
| Total Cost | `total_cost` | Currency |  | Fuel, maintenance and repairs, amortised tyre cost, inspection, compliance, driver, maintenance team, insurance, road tax, registration, overhead and depreciation added together. Tyre Cost is not added; Tyre Cost (Amortized) is. Read-only. |
| Cost Per KM | `cost_per_km` | Currency |  | Total cost divided by distance. Read-only. |
| Days in Period | `days_in_period` | Int |  | Number of days from start to end, inclusive. Read-only. |
| Cost Per Day | `cost_per_day` | Currency |  | Total cost divided by days. Read-only. |
| **Fuel Costs** | | Section | | |
| Fuel Cost | `fuel_cost` | Currency |  | Fuel on the period's Trips plus submitted fuel entries that are not linked to a Trip. Read-only. |
| Fuel Liters | `fuel_liters` | Float |  | Litres behind the fuel cost. Read-only. |
| Fuel Cost Per KM | `fuel_cost_per_km` | Currency |  | Fuel cost divided by distance. Read-only. |
| Fuel Cost % | `fuel_cost_percentage` | Percent |  | Not calculated; always 0. The share of fuel is in Fuel Cost % under Cost Breakdown. Read-only. |
| **Maintenance & Repairs** | | Section | | |
| Maintenance Cost | `maintenance_cost` | Currency |  | Submitted Fleet Work Orders counted as maintenance, by scheduled date. Read-only. |
| Repairs Cost | `repairs_cost` | Currency |  | Submitted Fleet Work Orders counted as repairs, by scheduled date. Read-only. |
| Tyre Cost | `tyre_cost` | Currency |  | Tyre purchase and retread cost in the period. Shown for information; not added to the total. Read-only. |
| Tyre Cost (Amortized) | `tyre_amortized_cost` | Currency |  | Tyre cost spread over the kilometres run. This is the tyre figure in the total. Read-only. |
| Maintenance Cost Per KM | `maintenance_cost_per_km` | Currency |  | Maintenance cost divided by distance. Read-only. |
| **Inspection & Compliance** | | Section | | |
| Inspection Cost | `inspection_cost` | Currency |  | Submitted Fleet Work Orders counted as inspections, by scheduled date. Read-only. |
| Inspection Cost Per KM | `inspection_cost_per_km` | Currency |  | Inspection cost divided by distance. Read-only. |
| Compliance/Documentation Cost | `compliance_cost` | Currency |  | Cost of Fleet Documents for the vehicle. Read-only. |
| **Driver Costs** | | Section | | |
| Driver Salary Cost | `driver_salary_cost` | Currency |  | Salary Slip salary of the driver. Read-only. |
| Driver Bonus Cost | `driver_bonus_cost` | Currency |  | Salary Slip bonus of the driver. Read-only. |
| Overtime Cost | `overtime_cost` | Currency |  | Salary Slip overtime of the driver. Read-only. |
| Driver License Cost | `driver_license_cost` | Currency |  | Cost of the driver's licence documents. Read-only. |
| Total Driver Cost | `driver_total_cost` | Currency |  | Sum of the driver cost lines. Read-only. |
| **Maintenance Team Cost** | | Section | | |
| Maintenance Team Cost (Apportioned) | `maintenance_team_cost` | Currency |  | Salary Slips of the vehicle's department divided by the number of active vehicles. Read-only. |
| **Insurance & Taxes** | | Section | | |
| Insurance Premium (Prorated) | `insurance_premium` | Currency |  | Vehicle insurance cost divided by 365 and multiplied by the days in the period. Read-only. |
| Insurance Cost Per Day | `insurance_cost_per_day` | Currency |  | Insurance premium divided by days. Read-only. |
| Road Tax (Prorated) | `road_tax` | Currency |  | Annual road tax divided by 365 and multiplied by the days. Read-only. |
| Registration Fee (Prorated) | `registration_fee` | Currency |  | Annual registration fee divided by 365 and multiplied by the days. Read-only. |
| **Overhead & Admin** | | Section | | |
| Allocated Overhead | `allocated_overhead` | Currency |  | Active Fleet Cost Centers that apply to the vehicle, plus Direct Fleet Expenses for the vehicle, plus Distributed Fleet Expenses divided by the number of active vehicles. Read-only. |
| Overhead Cost Per KM | `overhead_cost_per_km` | Currency |  | Allocated overhead divided by distance. Read-only. |
| Administrative Cost | `administrative_cost` | Currency |  | Part of the overhead that comes from Administrative cost centers. Read-only. |
| **Depreciation** | | Section | | |
| Depreciation Cost (Prorated) | `depreciation_cost` | Currency |  | Purchase cost multiplied by the depreciation rate, divided by 365 and multiplied by the days. Read-only. |
| Depreciation Per KM | `depreciation_per_km` | Currency |  | Depreciation divided by distance. Read-only. |
| **Cost Breakdown (%)** | | Section | | |
| Fuel Cost % | `fuel_cost_pct` | Percent |  | Fuel as a percentage of the total cost. Read-only. |
| Maintenance Cost % | `maintenance_cost_pct` | Percent |  | Maintenance and repairs as a percentage of the total cost. Read-only. |
| Driver Cost % | `driver_cost_pct` | Percent |  | Driver cost as a percentage of the total cost. Read-only. |
| Insurance Cost % | `insurance_cost_pct` | Percent |  | Insurance as a percentage of the total cost. Read-only. |
| Overhead Cost % | `overhead_cost_pct` | Percent |  | Overhead as a percentage of the total cost. Read-only. |
| Depreciation Cost % | `depreciation_cost_pct` | Percent |  | Depreciation as a percentage of the total cost. Read-only. |
| Tyre Cost % | `tyre_cost_pct` | Percent |  | Read-only. |
| Inspection Cost % | `inspection_cost_pct` | Percent |  | Read-only. |
| Compliance Cost % | `compliance_cost_pct` | Percent |  | Read-only. |
| Maintenance Team Cost % | `maintenance_team_cost_pct` | Percent |  | Read-only. |
| Other Cost % | `other_cost_pct` | Percent |  | Read-only. |
| **Analysis & Benchmarking** | | Section | | |
| Benchmark Cost Per KM | `benchmark_cost_per_km` | Currency |  | Target cost per km: the Fleet Settings benchmark, or 2.0 when that is 0. Read-only. |
| Variance | `variance` | Currency |  | Read-only. |
| Variance % | `variance_percentage` | Percent |  | Variance divided by the benchmark, as a percentage. Read-only. |
| Efficiency Rating | `efficiency_rating` | Select |  | Excellent when the variance is at most -10 percent, Good up to 0, Average up to 15, Poor up to 30, otherwise Critical. Options: (blank), `Excellent`, `Good`, `Average`, `Poor`, `Critical`. Read-only. |

![Cost breakdown and benchmark sections of a Vehicle Cost Summary](../images/vehicle-cost-summary-02-form-breakdown.png)

## How the costs are worked out

All figures are recalculated every time you save.

| Category | Source |
|---|---|
| Distance | Completed Trips: actual distance, else planned distance. With no Trips, the odometer movement in the Vehicle Log |
| Fuel | Fuel cost of the period's [Trips](trip.md) plus submitted [Fuel Entries](fuel-entry.md) not linked to a Trip |
| Maintenance, repairs, inspection | Submitted [Fleet Work Orders](fleet-work-order.md) by scheduled date and maintenance type |
| Tyres | Tyre cost is shown for information. The amortised tyre cost is what enters the total |
| Compliance | Fleet Documents of the vehicle |
| Driver | Salary Slip of the driver |
| Maintenance team | Salary Slips of the vehicle's department divided by the number of active vehicles |
| Insurance, road tax, registration | The yearly amount on the Vehicle divided by 365, times the days in the period |
| Overhead | Active [Fleet Cost Centers](fleet-cost-center.md) that apply to the vehicle, plus Direct [Fleet Expenses](fleet-expense.md) for it, plus Distributed Fleet Expenses divided by the number of active vehicles |
| Depreciation | Purchase cost times the depreciation rate, divided by 365, times the days |

**Total Cost** is fuel, maintenance, repairs, amortised tyres, inspection, compliance, driver, maintenance team, insurance, road tax, registration, overhead and depreciation added together. For KXX 101A in September 2026 the demo summary shows 799 km, a total of Sh 141,097.51 and Sh 176.59 per km over 30 days.

### Benchmark and rating

The benchmark is **Benchmark Cost per KM** in [Fleet Settings](../getting-started/fleet-settings.md); when it is 0 the summary uses 2.0. The variance is cost per km minus the benchmark, and the percentage is that variance divided by the benchmark.

| Variance % | Efficiency rating |
|---|---|
| -10 or lower | Excellent |
| Up to 0 | Good |
| Up to 15 | Average |
| Up to 30 | Poor |
| Above 30 | Critical |

The form shows the rating as a coloured indicator and, when the total is above 0, a pie chart of fuel, maintenance and repairs, driver, insurance, overhead and depreciation.

> **Unverified:** The chart did not appear in the captured form because the Stats section was collapsed, so its appearance is described from the form script.

Two fields hold the fuel share. **Fuel Cost %** under Cost Breakdown (`fuel_cost_pct`) is calculated. **Fuel Cost %** in the Fuel Costs section (`fuel_cost_percentage`) is always 0.

## What happens when you save

- `Period Start cannot be after Period End` (the form also shows `Period End cannot be before Period Start`).
- Vehicle licence plate is copied from the vehicle.
- Every cost line, percentage, benchmark variance and rating is recalculated.

## Actions

| Action | What it does |
|---|---|
| Actions > Recalculate Costs | Saves the document, which recalculates it |
| Actions > View Cost Trends | Opens the [Cost Per KM Report](../reports/cost-per-km-report.md) with the vehicle and the period |

![The Actions menu of a Vehicle Cost Summary](../images/fleet-costs-08-summary-actions.png)

![Vehicle Cost Summary list with vehicle, period, total cost and rating](../images/vehicle-cost-summary-03-list.png)

## Server methods and schedule

`generate_cost_summary(vehicle, period_start, period_end)` creates a summary. A scheduled job, `generate_daily_cost_summaries`, creates one for today for every vehicle that is not Inactive. Scheduled jobs run only when the site scheduler is on.

## See also

- [Fleet costs workflow](../workflows/fleet-costs.md)
- [Vehicle TCO and cost per km](../reports/vehicle-tco-and-cost-per-km.md)
- [Fleet Cost Center](fleet-cost-center.md), [Fleet Expense](fleet-expense.md)
