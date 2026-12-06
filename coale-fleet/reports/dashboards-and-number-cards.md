---
title: Dashboards and number cards
order: 400
---

The Fleet Management workspace in the Desk shows nine number cards and nine charts that summarise fleet size, trips, fuel, drivers, tyres, alerts and cost, all as totals and trends rather than record lists.

## Open the dashboard

Open **Fleet Management** from the Desk home. The workspace is public, so it is visible to every user; each card and chart still applies the viewer's permissions on the underlying DocType.

![Fleet Overview section of the Fleet Management workspace with nine number cards](../images/dashboards-and-number-cards-01-number-cards.png)

The numbers in the screenshot are example values; your site shows its own counts.

## Number cards

All nine cards are public.

| Card | Source | Filter | Refresh |
|---|---|---|---|
| Active Drivers | Driver count | status = Active | Monthly |
| Active Trips | Trip count | status = In Progress | Daily |
| Avg Cost Per KM | Custom method `coale_fleet.fleet_management.api.dashboard_api.get_avg_cost_per_km` | none | Monthly |
| Critical Fleet Alerts | Fleet Alert count | severity = Critical, status = Open | Daily |
| Devices Online | Telematics Device count | status = Active | Daily |
| Open Fleet Alerts | Fleet Alert count | status = Open | Daily |
| Open Work Orders | Fleet Work Order count | docstatus = 0 | Weekly |
| Total Vehicles | Vehicle count | none | Monthly |
| Tyres In Service | Tyre count | status = In Service | Monthly |

**Devices Online** counts devices with the status `Active`, not devices that reported recently. **Avg Cost Per KM** returns the average cost per km from the last month's running cost report and opens the Cost Per KM Report when clicked. Related pages: [Fleet Alert](../reference/fleet-alert.md), [Fleet Work Order](../reference/fleet-work-order.md), [Tyre](../reference/tyre.md), [Driver](../reference/driver.md), [Telematics Device](../reference/telematics-device.md).

## Charts

All nine charts are public.

| Chart | Type | Source | Notes |
|---|---|---|---|
| Alert Severity Breakdown | Donut, group by severity | Fleet Alert | status = Open |
| Cost Per KM by Vehicle | Bar, custom | Chart source `Cost Per KM Analysis` | Top 15 vehicles |
| Driver Score Trend | Line, custom | Chart source `Driver Score Timeline` | Last year, monthly |
| Event Type Distribution | Bar, group by event type | Telematics Event | |
| Fuel Variance Trend | Line, custom | Chart source `Fuel Variance Timeline` | Last year, monthly |
| Monthly Fuel Consumption | Bar, sum of `total_qty` by `posting_date` | Fuel Entry | Submitted entries, last year, monthly |
| Monthly Trips | Line, count by `planned_start` | Trip | Last year, monthly |
| Trip Status Distribution | Donut, group by status | Trip | |
| Tyre Status Distribution | Donut, group by status | Tyre | |

![Monthly Trips and Monthly Fuel Consumption charts](../images/dashboards-and-number-cards-02-trips-fuel-charts.png)

### Chart sources

Three charts use whitelisted chart sources. Each checks read permission on its DocType and caches its result.

| Source | Calculation |
|---|---|
| `cost_per_km_analysis` | Average `cost_per_km` per vehicle from Vehicle Cost Summary, top 15, bar |
| `driver_score_timeline` | Monthly average `overall_score` and `fuel_efficiency_score` from Driver Behavior Log, last 6 months by default, labels `MMM YYYY` |
| `fuel_variance_timeline` | Monthly average `variance_liters` and `variance_percent` from submitted Daily Fuel Reconciliation, last 6 months by default |

## Workspace layout

| Section | Content |
|---|---|
| Fleet Overview | The nine number cards, four per row |
| Trips & Fuel | Monthly Trips and Monthly Fuel Consumption (half width each), Trip Status Distribution, Fuel Variance Trend |
| Driver Performance | Driver Score Trend, Event Type Distribution |
| Fleet Health | Tyre Status Distribution, Alert Severity Breakdown, Cost Per KM by Vehicle |

The link cards **Fleet Operations** (Vehicle, Driver, Trip, Fuel Entry, Telematics Device), **Maintenance** (Fleet Work Order, Truck and Trailer Inspection, Tyre, Tyre Movement) and **Setup** (Fleet Settings, Fleet Location, Route and more) sit below the charts.

> **Unverified:** the Cost Per KM by Vehicle chart and the Fleet Health section were not captured, because they display per-vehicle figures from live fleet records. Their configuration comes from the chart and chart-source definitions.

## Whole-dashboard method

`dashboard_api.get_dashboard_data` returns the same figures in one call (`kpis` plus lists such as `monthly_trips`, `driver_scores`, `recent_alerts`). The web app does not use it. See [SPA and API reports](spa-and-api-reports.md) and the [API reference](../administration/api-reference.md).

## See also

- [SPA and API reports](spa-and-api-reports.md)
- [Driver Behavior Log](../reference/driver-behavior-log.md) and [Daily Fuel Reconciliation](../reference/daily-fuel-reconciliation.md)
- [Vehicle Cost Summary](../reference/vehicle-cost-summary.md)
