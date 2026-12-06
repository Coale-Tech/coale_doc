---
title: SPA and API reports
order: 410
---

The Trip Reports screen of the web app and the whitelisted report methods behind it give trip, driver, vehicle, cost and efficiency figures for a period; this page lists each method with its parameters, calculation and result.

## Trip Reports screen

Open **Trip Management > Trip Reports** (`/coale-fleet/trip-reports`). The filters are **Date Range** (`last_7_days`, `last_30_days`, `last_90_days`, `this_month`, `last_month`), **Vehicle**, **Driver** and **Generate Reports**. All five report methods run when the page opens and again on **Generate Reports**. The tabs are Overview, Driver Performance, Vehicle Utilization, Cost Analysis and Operational Efficiency.

All filters in this group use the trip `creation` date and submitted trips only (`docstatus = 1`). `last_month` raises `ValueError` when it is used in January.

### Overview

![Overview tab cards: trips, distance, fuel, efficiency and telematics totals](../images/spa-and-api-reports-01-overview.png)

Cards: Total Trips, Total Distance, Total Fuel Used, Avg Fuel Efficiency, Active Telematics Devices, Telematics Events, Avg Speed (Telematics) and Telematics Distance. Charts: Fuel Efficiency Over Time, Expense Breakdown, Trip Status Distribution and Telematics Events. Method: `get_trip_report(date_range, vehicle, driver)`.

Returns `totalTrips`, `totalDistance`, `totalFuel`, `avgFuelEfficiency`, a `trips` list (distance, fuel, efficiency, variance, expenses), `expenseLabels` and `expenseData`, and `telematicsData`. Sample for one vehicle over 90 days: 3 trips, 636.0 km, 73.5 L, 8.7 km/L, expenses Toll 1500.0 and Parking 700.0. The telematics block is fleet-wide when the vehicle has no linked device, so do not read it as per-vehicle.

### Driver Performance

![Driver Performance tab cards](../images/spa-and-api-reports-02-drivers.png)

Cards: Top Fuel Efficiency, Avg Completion Rate, Total Expenses, Active Drivers; the table **Driver Performance Details** (Driver, Trips, Fuel Efficiency, Completion Rate, Behavior Score, Harsh Events) and a scatter plot. Method: `get_driver_performance_report(date_range, driver)` returns `drivers` and `stats`.

Behavior score = 100 minus (harsh braking + harsh acceleration + events above 80 km/h) divided by total events times 50. With no data the result has an empty `stats`.

### Vehicle Utilization

![Vehicle Utilization tab cards](../images/spa-and-api-reports-03-vehicles.png)

Cards: Avg Utilization, Top Fuel Efficiency, Active Vehicles, Period Days; table **Vehicle Utilization Details** (Vehicle, Trips, Utilization, Fuel Efficiency, Daily Distance, Odometer). Method: `get_vehicle_utilization_report(date_range, vehicle)`.

Utilization = operating days divided by period days. Rows include `total_distance`, `total_fuel`, `total_fuel_issued`, `total_expenses`, `operating_days`, `avg_daily_distance`, `fuel_efficiency`, `utilization_rate`, `telematics_odometer`, `engine_hours` and `last_location` (a GeoJSON string). The period length is returned as `total_period_days`; the **Period Days** card shows blank in the verified environment.

### Cost Analysis

![Cost Analysis tab cards](../images/spa-and-api-reports-04-cost.png)

Cards: Total Cost, Cost per km, Fuel Cost per km, Total Distance; charts Cost Breakdown by Category and Cost Trends Over Time. Method: `get_cost_analysis_report(date_range, vehicle, driver)`.

Sample (30 days, all vehicles): `total_distance` 5292.0, `total_fuel_cost` 300701.56, `total_expenses` 43100.0, `total_cost` 343201.56, `cost_per_km` 64.85, `fuel_cost_per_km` 56.82, `expense_cost_per_km` 8.14, a `fuel_cost_breakdown` (`total_qty`, `total_cost`, `avg_cost_per_liter`), an `expense_breakdown` by expense type and `cost_trends` grouped by month (`%Y-%m`). The cards show a `$` sign whatever the company currency.

### Operational Efficiency

![Operational Efficiency tab cards](../images/spa-and-api-reports-05-efficiency.png)

Cards: Completion Rate, On-Time Delivery, Avg Trip Duration (days), Total Trips, Idle Time, Harsh Driving, Avg Speed, Telematics Fuel Efficiency; chart Operational Efficiency Trends. Method: `get_operational_efficiency_report(date_range, vehicle, driver)`.

Sample (30 days): `total_trips` 18, `completed_trips` 16, `completion_rate` 88.9, `on_time_rate` 88.9, `avg_trip_duration` 1.0 and `telematics_efficiency` (`idle_percentage`, `harsh_driving_percentage`, `avg_speed`, `telematics_fuel_efficiency`, `total_telematics_events`). A trip is on time when `actual_end` is at most one day after `planned_end`. Trends group by week (`%Y-%U`). Fuel burned and distance come from drops in fuel level and positive odometer differences between consecutive [Telematics Track Points](../reference/telematics-track-point.md).

> **Unverified:** the chart areas on every tab were empty in the verified environment, so the chart rendering is described from the page code only. In the Driver and Vehicle tables the name cells were blank; use the method output above for names.

## Route management reports

Module `coale_fleet.route_management.trip_reports`; all take dates as `from_date` and `to_date`.

| Method | Parameters | Returns |
|---|---|---|
| `get_trip_summary_report` | dates, optional vehicle and driver | `filters`, `summary` (`total_trips`, `total_distance`, `total_fuel_consumed`, `average_fuel_efficiency`, `total_expenses`, `total_fuel_cost`, `grand_total_cost`, `on_time_completion_rate`, `average_trip_duration`) and `trips`. Filters on `actual_start`, status Completed or In Progress, not cancelled; on time means a duration of at most 9.6 hours |
| `get_fuel_efficiency_report` | dates, `group_by="vehicle"` | `fleet_average_efficiency`, `groups`, `variance_summary`, `total_trips_analyzed` |
| `get_expense_report` | dates, `group_by="trip"` (`trip`, `expense_type`, `vehicle`, `driver`) | `total_expenses`, `groups`, `total_items`; fuel is added as a virtual `Fuel` line for trip and expense type grouping |
| `get_driver_performance_report` | dates, `driver` | `drivers`, `total_drivers`; completed trips only; score = min(100, efficiency x 10) minus 5 per speeding, 3 per harsh braking and 1 per idling event |
| `export_report` | `report_type` (`trip_summary`, `fuel_efficiency`, `expenses`, `driver_performance`), dates, `format="xlsx"` | `report_type`, `data`, `export_format`, `message: "Report data prepared for export"`; an unknown type gives `Invalid report type`; `format` has no effect on the data |

## Dashboard and cost analytics

| Method | Parameters | Returns |
|---|---|---|
| `dashboard_api.get_dashboard_data` | none | `kpis` (`total_vehicles`, `active_drivers`, `active_trips`, `completed_trips`, `critical_alerts`, `open_alerts`, `avg_fleet_score`, `total_fuel_liters`, `tyres_in_service`, `total_tyres`, `open_work_orders`, `devices_online`) and lists for trip status, monthly trips and fuel, fuel variance, driver scores, behavior grades, event types, alert severity and types, tyre status and condition, cost per km, recent alerts and trips, top drivers. Needs read permission on the DocTypes it reads |
| `dashboard_api.get_avg_cost_per_km` | none | `{value, fieldtype: "Currency", route_options, route}` |
| `fleet_cost_analytics.get_fleet_running_cost_report` | `start_date`, `end_date`, `group_by` | `period`, `fleet_totals` (total cost, distance, cost per km, categories: fuel, maintenance, tyre amortized, inspection, compliance, driver, maintenance team, insurance, overhead, depreciation), `vehicle_costs` (per vehicle: distance, costs, summary, breakdown percentages) and `summary` (highest, lowest and average cost per km, vehicle count, vehicles above average). Results are always grouped per vehicle |
| `fleet_cost_analytics.get_cost_trends` | `vehicle`, `months` | List of `{month, cost_per_km, total_cost, distance, breakdown}` |
| `fleet_department_analytics.get_department_cost_summary` | `department`, `start`, `end` | `departments` (vehicle count, total km, cost by category, `cost_per_km`, `budget`, `variance_pct`) and `period` |

See the [API reference](../administration/api-reference.md) for paths and roles, [Vehicle Cost Summary](../reference/vehicle-cost-summary.md) for the stored cost records, and [Dashboards and number cards](dashboards-and-number-cards.md).

## See also

- [Dashboards and number cards](dashboards-and-number-cards.md)
- [Web app guide](../workflows/spa-guide.md)
- [Trip](../reference/trip.md)
