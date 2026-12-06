---
title: Fleet Cost Center
order: 150
---

A Fleet Cost Center is a recurring overhead, such as a garage, an office or a software licence, together with the rule that spreads it over vehicles.

![Fleet Cost Center for a garage facility charged per kilometre to specific vehicles](../images/fleet-cost-center-01-form.png)

- DocType: `Fleet Cost Center` (module Fleet Management), standard.
- Title field: `cost_center_name`.
- Track changes: yes.
- Linked DocTypes: Company, Cost Center, Vehicle Type, [Route](route.md).

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes |  |  |  | Yes | Yes |

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Basic Information** | | Section | | |
| Cost Center Name | `cost_center_name` | Data | Yes | Name of the cost center. Shown in list view. |
| Company | `company` | Link | Yes | Company the cost center belongs to. Links to Company. |
| Is Active | `is_active` | Check |  | Only active cost centers are charged to vehicles. Default `1`. |
| Cost Center Type | `cost_center_type` | Select |  | Garage Facility, Administrative, IT Software, Management or Other. Used for reporting. Options: (blank), `Garage Facility`, `Administrative`, `IT Software`, `Management`, `Other`. |
| Linked ERPNext Cost Center | `linked_cost_center` | Link |  | ERPNext Cost Center this one is booked against. Links to Cost Center. |
| **Allocation Method** | | Section | | |
| Allocation Method | `allocation_method` | Select | Yes | How the cost reaches a vehicle: Per KM, Per Day, Fixed Amount Per Vehicle (monthly amount divided by 30, multiplied by the days) or Percentage of Total Cost (returns 0). Options: (blank), `Fixed Amount Per Vehicle`, `Per KM`, `Per Day`, `Percentage of Total Cost`. Default `Per KM`. |
| Allocation Based On | `allocation_based_on` | Select |  | Which vehicles are charged: All Vehicles, Specific Vehicles (named in Vehicle List), Vehicle Type, or Route (the vehicle has a Trip on the route). Options: (blank), `All Vehicles`, `Specific Vehicles`, `Vehicle Type`, `Route`. Default `All Vehicles`. |
| Vehicle Type Filter | `vehicle_type` | Link |  | Vehicle Type charged when Allocation Based On is Vehicle Type. Links to Vehicle Type. Shown when `eval:doc.allocation_based_on=='Vehicle Type'`. |
| Route Filter | `route` | Link |  | Route charged when Allocation Based On is Route. Links to [Route](route.md). Shown when `eval:doc.allocation_based_on=='Route'`. |
| Vehicle List (comma-separated) | `vehicle_list` | Small Text |  | Comma separated vehicle names for Specific Vehicles. Shown when `eval:doc.allocation_based_on=='Specific Vehicles'`. |
| **Cost Rates** | | Section | | |
| Monthly Overhead Cost | `monthly_overhead_cost` | Currency |  | Monthly amount per vehicle. Required for Fixed Amount Per Vehicle. Shown when `eval:doc.allocation_method=='Fixed Amount Per Vehicle'`. |
| Cost Per Vehicle | `cost_per_vehicle` | Currency |  | Amount per vehicle. Shown when `eval:doc.allocation_method=='Fixed Amount Per Vehicle'`. |
| Cost Per KM | `cost_per_km` | Currency |  | Rate per km. Required for Per KM. Shown when `eval:doc.allocation_method=='Per KM'`. |
| Cost Per Day | `cost_per_day` | Currency |  | Rate per day. Required for Per Day. Shown when `eval:doc.allocation_method=='Per Day'`. |
| Actual Monthly Cost | `actual_monthly_cost` | Currency |  | Actual monthly cost, for reference. Read-only. |
| **Details** | | Section | | |
| Description | `description` | Text |  | What the cost center covers. |
| Notes | `notes` | Text Editor |  | Free text. |

The form shows only the rate fields that belong to the Allocation Method you choose.

## How a cost center is charged to a vehicle

First the cost center must apply to the vehicle, by **Allocation Based On**:

| Allocation Based On | The vehicle is charged when |
|---|---|
| All Vehicles | Always |
| Specific Vehicles | The vehicle name appears in Vehicle List |
| Vehicle Type | The vehicle has the chosen Vehicle Type |
| Route | The vehicle has a [Trip](trip.md) on the chosen [Route](route.md) |

Then the amount comes from the **Allocation Method**:

| Allocation Method | Amount for the period |
|---|---|
| Per KM | Cost Per KM multiplied by the kilometres |
| Per Day | Cost Per Day multiplied by the days |
| Fixed Amount Per Vehicle | Monthly Overhead Cost divided by 30, multiplied by the days |
| Percentage of Total Cost | 0 |

Only active cost centers are used. Example: Demo Garage Facility charges 2.5 per km, so 1,000 km costs 2,500. Demo Tracking Software charges 40 per day, so 30 days cost 1,200. Demo Fleet Office charges 3,000 per month, so 30 days cost 3,000. The sum for a vehicle is the cost-center part of **Allocated Overhead** in the [Vehicle Cost Summary](vehicle-cost-summary.md).

![Fleet Cost Center list with type, method and status](../images/fleet-cost-center-02-list.png)

## What happens when you save

- `Monthly Overhead Cost is required for Fixed Amount allocation`
- `Cost Per KM is required for Per KM allocation`
- `Cost Per Day is required for Per Day allocation`

## Actions

**Actions > Test Allocation** is shown on active records. It asks the server for the cost of 1,000 km over 30 days and shows `Allocated Cost: {0}`.

> **Unverified:** On the test site the Test Allocation button returned a server message, `TypeError: FleetCostCenter.test_allocation() missing 1 required positional argument: 'vehicle'`, instead of a result. The example amounts above were taken from the same calculation run directly on the server.

![The Actions menu with Test Allocation](../images/fleet-costs-02-actions-menu.png)

## See also

- [Fleet costs workflow](../workflows/fleet-costs.md)
- [Fleet Expense](fleet-expense.md), [Vehicle Cost Summary](vehicle-cost-summary.md)
