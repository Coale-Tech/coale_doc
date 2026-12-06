---
title: Route
order: 20
---

A Route is a reusable journey between two locations: its distance, expected hours and fuel, planned stops, and the costs that normally come with it. Choosing a route on a [Trip](trip.md) fills the trip and adds the route's standard expenses.

![Route form with waypoints and fixed expenses](../images/route-01-form.png)

- DocType: `Route` (module Route Management), standard.
- Naming: `naming_series:`.
- Title field: `route_name`.
- Track changes: yes.
- Linked DocTypes: [Fleet Location](fleet-location.md), [Route Waypoint](route.md), [Route Expense](route.md), [Fleet Region](fleet-region.md).

![Route list](../images/route-02-list.png)

Origin, destination and waypoints are [Fleet Location](fleet-location.md) records. The procedure to build routes is in [Routes and locations](../workflows/routes-and-locations.md).

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Series | `naming_series` | Select | Yes | Options: `RT-.YYYY.-.####`. Default `RT-.YYYY.-.####`. |
| Route Name | `route_name` | Data | Yes | Required. Shown as the title. Shown in list view. |
| Route Code | `route_code` | Data |  | Optional short code. Unique. |
| Status | `status` | Select |  | Active, Inactive or Under Review. Options: `Active`, `Inactive`, `Under Review`. Default `Active`. Shown in list view. |
| Origin | `origin` | Link | Yes | Required. Must differ from Destination. Links to [Fleet Location](fleet-location.md). Shown in list view. |
| Origin Name | `origin_name` | Data |  | Name of the origin location. Read-only. Fetched from `origin.location_name`. |
| Destination | `destination` | Link | Yes | Required. Must differ from Origin. Links to [Fleet Location](fleet-location.md). Shown in list view. |
| Destination Name | `destination_name` | Data |  | Name of the destination location. Read-only. Fetched from `destination.location_name`. |
| Route Type | `route_type` | Select |  | Options: (blank), `One Way`, `Round Trip`. |
| Description | `description` | Small Text |  |  |
| **Metrics** | | Section | | |
| Distance (Km) | `distance_km` | Float | Yes | Required. Must be greater than 0. Shown in list view. |
| Estimated Time (Hours) | `estimated_hours` | Float |  |  |
| Standard Fuel Consumption (L) | `standard_fuel_liters` | Float |  | Fuel normally needed for one trip. Copied to Fuel Allocated on trips. |
| Toll Cost | `toll_cost` | Currency |  | Informational total of tolls. Add the toll as a fixed expense for it to reach a trip. Hidden. |
| **Waypoints & Path** | | Section | | |
| Waypoints | `waypoints` | Table |  | Planned stops along the route. Child table of [Route Waypoint](route.md). |
| Route Path | `route_path` | Geolocation |  | Optional map path. |
| Allowed Deviation (Km) | `allowed_deviation_km` | Float |  | Distance a vehicle may stray from the route before it counts as a deviation. Default `2`. |
| Notes | `notes` | Text |  |  |
| **Fixed Expenses** | | Section | | |
| Fixed Expenses | `fixed_expenses` | Table |  | Costs that normally occur on this route. Rows flagged Auto-add to Trip are copied to new trips. Child table of [Route Expense](route.md). |
| Total Fixed Expenses | `total_expenses` | Currency |  | Sum of the fixed expenses flagged Auto-add to Trip. Read-only. |
| **Region** | | Section | | |
| Fleet Region | `fleet_region` | Link |  | Optional grouping. Links to [Fleet Region](fleet-region.md). |
| **Route Analytics** | | Section | | |
| Avg Cost Per KM | `avg_cost_per_km` | Currency |  | Updated when a trip on this route is completed: total cost of completed trips divided by their distance. Read-only. |
| Avg Fuel Per KM (L) | `avg_fuel_per_km` | Float |  | Updated when a trip on this route is completed: fuel consumed divided by distance. Read-only. |
| Total Trips Completed | `total_trips_completed` | Int |  | Count of submitted, completed trips on this route. Read-only. |

### Child table: Route Waypoint

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Location | `location` | Link | Yes | Required. A Fleet Location. Links to [Fleet Location](fleet-location.md). Shown in list view. |
| Latitude | `latitude` | Float |  | Shown in list view. |
| Longitude | `longitude` | Float |  | Shown in list view. |
| Stop Duration (Min) | `stop_duration` | Int |  | Planned stop in minutes. Default `0`. Shown in list view. |
| Mandatory Stop | `is_mandatory` | Check |  | Marks stops the driver must make. Default `0`. Shown in list view. |

### Child table: Route Expense

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Expense Type | `expense_type` | Link | Yes | Required. Links to [Trip Expense Type](trip-expense-type.md). Shown in list view. |
| Amount | `amount` | Currency | Yes | Shown in list view. |
| Party Type | `party_type` | Select |  | Options: (blank), `Employee`, `Supplier`. Shown in list view. |
| Party | `party` | Dynamic Link |  | Optional payee: an employee or a supplier. Dynamic link: the DocType comes from `party_type`. |
| Auto-add to Trip | `is_mandatory` | Check |  | Shown as Auto-add to Trip. When ticked, the row is copied to every new trip on the route and counts in the route total. Default `1`. Shown in list view. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes |  |  |  |  | Yes |

## What happens when you save

- **Distance** must be greater than 0: `Distance must be greater than 0 km`.
- **Origin and Destination** must differ: `Origin and Destination cannot be the same location`.
- **Total Expenses** is recalculated as the sum of the fixed expense rows flagged **Auto-add to Trip**. Rows that are not flagged do not count.

## How trips use a route

- When you save a new [Trip](trip.md) with the route selected, the trip takes Origin, Destination, Planned Distance and Fuel Allocated from the route.
- If the new trip has no expense rows, one row is added for each fixed expense flagged **Auto-add to Trip**, with the description `Standard route expense`. Rows not flagged are left for you to add by hand on the trip.
- When a trip on the route is completed, **Total Trips Completed**, **Average Cost Per Km** and **Average Fuel Per Km** are recalculated from all completed trips on the route.
- The Route Profitability report (see [Route Profitability](../reports/route-profitability.md)) groups trip costs by route.

The Toll Cost field is informational. It is not copied to trips; enter the toll as a fixed expense row to have it charged.

## See also

- [Routes and locations](../workflows/routes-and-locations.md)
- [Fleet Location](fleet-location.md), [Fleet Region](fleet-region.md)
- [Trip](trip.md), [Trip Expense Type](trip-expense-type.md)
