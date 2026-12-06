---
title: Trip
order: 10
---

A Trip is one journey of a vehicle and driver, from planning through completion. It holds the schedule, odometer readings, fuel issued, expenses and the cost of the journey, and it posts the expense Journal Entry when you complete it.

![Completed trip with schedule, odometer, fuel entries and expenses](../images/trip-01-form.png)

- DocType: `Trip` (module Route Management), submittable.
- Naming: `naming_series:`.
- Track changes: yes.
- Linked DocTypes: Vehicle, [Driver](driver.md), [Route](route.md), [Fleet Location](fleet-location.md), [Fuel Entry](fuel-entry.md), [Trip Fuel Entry](trip.md), User, Vehicle Log, [Trip Expense Item](trip.md), Journal Entry, Company, Cost Center, Account.

The form has three tabs: **Details** (vehicle, route, schedule, odometer, fuel, expenses and accounting), **Telematics** (fuel readings reported by the vehicle's tracking device) and **Trip Control** (who started and completed the trip, maps of the start and end positions, and the Vehicle Log).

![Trip list filtered to one vehicle](../images/trip-02-list.png)

Follow [Trip lifecycle](../workflows/trip-lifecycle.md) for the step-by-step procedure. This page describes every field and what the system does on each event.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Series | `naming_series` | Select | Yes | Number series. Trips are named TRIP-YYYY-####. Options: `TRIP-.YYYY.-.####`. Default `TRIP-.YYYY.-.####`. |
| **Trip Details** | | Section | | |
| Vehicle | `vehicle` | Link | Yes | The vehicle (or truck) that makes the trip. A warning shows if its availability status is not Available or Reserved. Links to Vehicle. Shown in list view. |
| Vehicle Plate | `vehicle_plate` | Data |  | Read-only. Fetched from `vehicle.license_plate`. |
| Trailer | `trailer` | Link |  | Optional. Choosing a truck fills its default trailer. Only vehicles of type Trailer are accepted, and only trucks can have a trailer. Links to Vehicle. |
| Trailer Plate | `trailer_plate` | Data |  | Read-only. Fetched from `trailer.license_plate`. |
| Fleet Type | `fleet_type` | Select |  | Copied from the vehicle (National or Local) when empty. Options: `National`, `Local`. Fetched from `vehicle.fleet_type`. Shown in list view. |
| Driver | `driver` | Link | Yes | Required. The driver must have status Active. Links to [Driver](driver.md). Shown in list view. |
| Driver Name | `driver_name` | Data |  | Read-only. Fetched from `driver.full_name`. |
| Status | `status` | Select |  | Set by the system. Draft on a new document, Planned when submitted, In Progress after Start Trip, Completed after Complete Trip, Breakdown while a Trip Breakdown is active. You cannot change it by hand. Options: `Draft`, `Planned`, `In Progress`, `Breakdown`, `Completed`, `Cancelled`. Default `Draft`. Shown in list view. |
| Route | `route` | Link |  | Optional. Choosing a route fills Origin, Destination, Planned Distance and Fuel Allocated, and adds the route's mandatory fixed expenses to a new trip. Links to [Route](route.md). |
| Route Name | `route_name` | Data |  | Read-only. Fetched from `route.route_name`. |
| Origin | `origin` | Link |  | Filled from the route when empty. Must differ from Destination. Links to [Fleet Location](fleet-location.md). |
| Origin Name | `origin_name` | Data |  | Read-only. Fetched from `origin.location_name`. |
| Destination | `destination` | Link |  | Filled from the route when empty. Must differ from Origin. Links to [Fleet Location](fleet-location.md). |
| Destination Name | `destination_name` | Data |  | Read-only. Fetched from `destination.location_name`. |
| Purpose | `purpose` | Data |  |  |
| **Schedule** | | Section | | |
| Planned Start | `planned_start` | Datetime | Yes | Required. The Planned End must not fall on an earlier date. Shown in list view. |
| Planned End | `planned_end` | Datetime |  | Compared with Planned Start by date, not time. |
| Actual Start | `actual_start` | Datetime |  | Set by Start Trip. |
| Actual End | `actual_end` | Datetime |  | Set by Complete Trip. |
| **Odometer** | | Section | | |
| Start Odometer (Km) | `start_odometer` | Float |  | Filled from the vehicle's Last Odometer when you choose the vehicle on a draft trip. A Vehicle Log is created at submit when it is filled. Start Trip replaces it with the odometer of the vehicle's active telematics device, when there is one. |
| End Odometer (Km) | `end_odometer` | Float |  | Entered in the Complete Trip dialog. Also written to the vehicle's Last Odometer. |
| Planned Distance (Km) | `planned_distance` | Float |  | Fetched from the route's Distance (Km). Fetched from `route.distance_km`. |
| Actual Distance (Km) | `actual_distance` | Float |  | End Odometer minus Start Odometer. Read-only. |
| **Fuel** | | Section | | |
| Fuel Allocated (L) | `fuel_allocated` | Float |  | Fetched from the route's Standard Fuel (L). Fetched from `route.standard_fuel_liters`. |
| Fuel Consumed (L) | `fuel_consumed` | Float |  | Entered in the Complete Trip dialog. |
| Fuel Efficiency (Km/L) | `fuel_efficiency` | Float |  | Actual Distance divided by Fuel Consumed, in km per litre. Read-only. |
| **Fuel Issuance** | | Section | | |
| Fuel Entry | `fuel_entry` | Link |  | Legacy single link to the first Fuel Entry. Hidden on new forms; use the Fuel Entries table. Links to [Fuel Entry](fuel-entry.md). Read-only. Hidden. |
| Fuel Entries | `fuel_entries` | Table |  | One row per submitted Fuel Entry linked to the trip. Rows are added and removed by the system when a Fuel Entry is submitted or cancelled. Child table of [Trip Fuel Entry](trip.md). Read-only. |
| Total Fuel Issued (L) | `fuel_issued` | Float |  | Sum of the quantities in Fuel Entries. Read-only. |
| **Trip Expenses & Accounting** | | Section | | |
| Expenses | `expenses` | Table |  | Trip Expense Item rows. Mandatory route expenses are added when a new trip is saved. Child table of [Trip Expense Item](trip.md). |
| Total Expenses | `total_expenses` | Currency |  | Sum of the expense rows. Read-only. |
| Fuel Cost | `fuel_cost` | Currency |  | Sum of the amounts in the Fuel Entries table, at the stock valuation rate for internal-tank fuel. Read-only. |
| Total Cost | `total_cost` | Currency |  | Total Expenses plus Fuel Cost, as calculated when the document is saved. Read-only. Shown in list view. |
| Cost Per KM | `cost_per_km` | Currency |  | Total Cost divided by Actual Distance, calculated when the document is saved. It stays 0 when the distance is only known after Complete Trip. Read-only. |
| Journal Entry | `journal_entry` | Link |  | The Journal Entry posted when the trip is completed. Not created when the expense total and the external-station fuel are both zero. Links to Journal Entry. Read-only. |
| Company | `company` | Link | Yes | Required. Used for the Journal Entry and the default cash account. Links to Company. |
| Cost Center | `default_cost_center` | Link |  | Cost center for expense rows that have none, and for the credit line of the Journal Entry. Links to Cost Center. |
| Payable Account | `payable_account` | Link |  | Credit account of the Journal Entry. When empty, the company's Default Cash Account is used. Links to Account. |
| **Telematics** | | Tab | | |
| **Fuel Telematics** | | Section | | |
| Tank at Start (L) | `fuel_level_at_start` | Float |  | Tank level reported by the telematics device when the trip started. Read-only. |
| Consumed (Telematics) (L) | `fuel_consumed_telematics` | Float |  | Tank level at start minus tank level at end. Read-only. |
| Variance (L) | `fuel_variance` | Float |  | Fuel Issued minus fuel consumed according to telematics. Read-only. |
| Tank at End (L) | `fuel_level_at_end` | Float |  | Tank level reported by the telematics device when the trip completed. Read-only. |
| Fuel Balance (L) | `fuel_balance` | Float |  | Tank level at completion. Read-only. |
| Variance Status | `fuel_variance_status` | Select |  | OK up to 5 percent of fuel issued, Warning up to 10 percent, Critical above 10 percent. Critical raises a Fleet Alert. Options: (blank), `OK`, `Warning`, `Critical`. Read-only. |
| **Telematics Data** | | Section | | |
| Max Speed (Km/h) | `max_speed` | Float |  | Read-only. |
| Avg Speed (Km/h) | `avg_speed` | Float |  | Read-only. |
| Harsh Braking Events | `harsh_braking_count` | Int |  | Default `0`. Read-only. |
| Harsh Acceleration Events | `harsh_acceleration_count` | Int |  | Default `0`. Read-only. |
| Idling Time (Min) | `idling_minutes` | Int |  | Default `0`. Read-only. |
| **Ruptela Integration** | | Section | | |
| Enable Ruptela Auto-Sync | `enable_ruptela_sync` | Check |  | Reserved for automatic telematics sync. Default `0`. |
| Sync from Ruptela | `sync_from_ruptela_btn` | Button |  | Shown when `eval:doc.vehicle`. |
| Last Synced | `last_ruptela_sync` | Datetime |  | Read-only. |
| Trip Type | `trip_type` | Select |  | Classification reported by the telematics provider. Options: `Business`, `Private`, `Work`, `Unknown`, `None`. |
| Origin Location (GeoJSON) | `origin_location` | Long Text |  | GeoJSON written by the telematics sync. Hidden. |
| Destination Location (GeoJSON) | `destination_location` | Long Text |  | GeoJSON written by the telematics sync. Hidden. |
| **Trip Control** | | Tab | | |
| **Trip Control** | | Section | | |
| Started By | `started_by` | Link |  | The user who pressed Start Trip. Links to User. Read-only. |
| Start Method | `start_method` | Select |  | Always Dispatcher when started from the form. Options: (blank), `Dispatcher`, `Driver Mobile`, `Auto (Telematics)`. Read-only. |
| Completed By | `completed_by` | Link |  | The user who pressed Complete Trip. Links to User. Read-only. |
| Complete Method | `complete_method` | Select |  | Always Dispatcher when completed from the form. Options: (blank), `Dispatcher`, `Driver Mobile`, `Auto (Telematics)`. Read-only. |
| Start Location | `start_location` | Geolocation |  | Last position of the telematics device at start, when there is one. Read-only. |
| End Location | `end_location` | Geolocation |  | Last position of the telematics device at completion, when there is one. Read-only. |
| Vehicle Log | `vehicle_log` | Link |  | The HRMS Vehicle Log created at submit when Start Odometer was already entered and the driver has a linked employee. Links to Vehicle Log. Read-only. Shown when `eval:doc.vehicle_log`. |
| Amended From | `amended_from` | Link |  | Set when you amend a cancelled trip. Links to [Trip](trip.md). Read-only. |
| Notes | `notes` | Text Editor |  |  |
| **Breakdown** | | Section | | |
| Breakdown Date | `breakdown_date` | Datetime |  | Filled from the active Trip Breakdown. Read-only. |
| Breakdown Location | `breakdown_location` | Data |  | Filled from the active Trip Breakdown. Read-only. |
| Breakdown Status | `breakdown_status` | Select |  | Active, Resolved or Reassigned, copied from the Trip Breakdown. Options: (blank), `Active`, `Resolved`, `Reassigned`. Read-only. |
| Resumption Trip | `resumption_trip` | Link |  | The trip created to finish the journey after a breakdown. Links to [Trip](trip.md). Read-only. |
| **Trip Completion** | | Section | | |
| Start Odometer Image | `odometer_image` | Attach Image |  | Photo of the odometer at start, normally uploaded from the mobile app. |
| End Odometer Image | `end_odometer_image` | Attach Image |  | Photo of the odometer at completion. |

### Child table: Trip Expense Item

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Expense Type | `expense_type` | Link | Yes | Required. Its expense account is used for the Journal Entry. Links to [Trip Expense Type](trip-expense-type.md). Shown in list view. |
| Description | `description` | Data |  | Shown in list view. |
| Amount | `amount` | Currency | Yes | Shown in list view. |
| Expense Account | `expense_account` | Link |  | Copied from the Trip Expense Type. Links to Account. Read-only. Fetched from `expense_type.expense_account`. |
| Cost Center | `cost_center` | Link |  | When empty, the trip's Cost Center is used. Links to Cost Center. |
| Expense Date | `date` | Date |  | Set to today by the Add Expense button. |
| Added By | `added_by` | Link |  | The user who added the row with the Add Expense button. Links to User. Read-only. |
| Receipt | `receipt` | Attach |  | Optional proof of payment. |

### Child table: Trip Fuel Entry

The system fills this table; you cannot edit it. A row appears when a [Fuel Entry](fuel-entry.md) linked to the trip is submitted and disappears when that entry is cancelled.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Fuel Entry | `fuel_entry` | Link |  | Link to the Fuel Entry that created this row. Links to [Fuel Entry](fuel-entry.md). Read-only. Shown in list view. |
| Source | `source_type` | Data |  | Internal Tank or External Station. Read-only. Shown in list view. |
| Date | `posting_date` | Date |  | Read-only. Shown in list view. |
| Qty (L) | `qty` | Float |  | Read-only. Shown in list view. |
| Amount | `amount` | Currency |  | Fuel Entry total amount. Read-only. Shown in list view. |
| Station | `station_name` | Data |  | Read-only. |
| Fuel Pump | `fuel_pump` | Data |  | Read-only. |
| Receipt No | `receipt_no` | Data |  | Read-only. |

### Trip Fuel Request

The Trip Fuel Request DocType (a request for fuel with an approval status) exists in the app but no form, button or process in this release uses it. It does not appear on the Trip form.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Request Date | `request_date` | Date |  | Default `Today`. Shown in list view. |
| Fuel Item | `fuel_item` | Link | Yes | Links to Item. Shown in list view. |
| Qty Requested (L) | `qty_requested` | Float | Yes | Shown in list view. |
| Qty Approved (L) | `qty_approved` | Float |  | Shown in list view. |
| Supplier | `supplier` | Link |  | Links to Supplier. |
| Status | `status` | Select |  | Open, Requested, Approved, Rejected or Fulfilled. Options: `Open`, `Requested`, `Approved`, `Rejected`, `Fulfilled`. Default `Open`. Shown in list view. |
| Purchase Order | `purchase_order` | Link |  | Reserved for a future purchase request flow. Links to Purchase Order. Read-only. |
| Fuel Entry | `fuel_entry` | Link |  | Links to [Fuel Entry](fuel-entry.md). Read-only. |
| Stock Entry | `stock_entry` | Link |  | Reserved for a future stock issue flow. Links to Stock Entry. Read-only. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes | Yes | Yes |  |  | Yes |

## Status

| Status | How it is reached |
|---|---|
| Draft | A new trip |
| Planned | You submit the trip |
| In Progress | **Start Trip** on a Planned trip |
| Completed | **Complete Trip** on an In Progress trip |
| Breakdown | A [Trip Breakdown](trip-breakdown.md) with status Active is saved for the trip |
| Cancelled | You cancel the submitted trip (see below) |

You cannot edit the status field. If you try to change it, the form shows `Invalid status transition from {0} to {1}. Use the Start Trip or Complete Trip buttons.`

## What happens when you save

- **Fleet type** is copied from the vehicle when it is empty.
- **Origin and Destination** must differ: `Origin and Destination cannot be the same location`.
- **Planned End** must not fall on an earlier date than Planned Start: `Planned End Date cannot be before Planned Start Date`. Only the date is compared, not the time.
- **Driver** must have status Active: `Driver {0} is not active (Status: {1})`. The license expiry date is not checked on the trip; it is enforced on the [Driver](driver.md) record.
- **Vehicle availability.** When the vehicle's availability status is not Available or Reserved, an orange alert shows `Warning: Vehicle {0} status is '{1}'`. The save continues.
- **Trailer.** Only vehicles of type Truck can have a trailer. For any other vehicle the trailer is cleared with the alert `Trailer removed - only Trucks can have trailers assigned`. The trailer must have vehicle type Trailer: `Vehicle {0} is not a Trailer (Type: {1})`. Alerts warn when the trailer's status is not Available or Reserved, or when it is already on another Planned or In Progress trip.
- **Fuel double counting.** With linked Fuel Entries, an expense row of type `Fuel` is rejected: `Trip already has linked Fuel Entries. Remove the 'Fuel' expense row to avoid double-counting fuel costs.`
- **Route details.** With a route selected, Origin, Destination and Planned Distance are filled when empty. On a new trip with no expense rows, every route expense flagged **Auto-add to Trip** is added with the description `Standard route expense`.
- **Calculations.** Actual Distance (End Odometer minus Start Odometer), Fuel Efficiency (Actual Distance divided by Fuel Consumed), Total Expenses, Fuel Cost, Total Cost (expenses plus fuel) and Cost Per KM (Total Cost divided by Actual Distance, 0 when there is no distance).

## What happens when you submit

1. A Draft trip becomes **Planned**.
2. The vehicle's availability status changes to On Trip and its Current Trip is set. The trailer is updated the same way and paired with the truck.
3. If Start Odometer is filled and the driver is linked to an employee, a draft HRMS **Vehicle Log** is created and linked in the Vehicle Log field. The form fills Start Odometer from the vehicle's Last Odometer when you choose the vehicle on a draft; if it is empty at submit, no Vehicle Log is created.

## Buttons

The form shows these buttons on a submitted trip, grouped in menus.

| Menu | Button | Available when | Effect |
|---|---|---|---|
| Actions | Start Trip | Status is Planned | Asks for confirmation, then sets status In Progress, Actual Start, Started By and Start Method (Dispatcher). The odometer comes from the vehicle's active telematics device when it has one; otherwise from the vehicle's Last Odometer when Start Odometer is empty. The vehicle is marked unavailable. |
| Actions | Complete Trip | Status is In Progress | Opens a dialog (see below). |
| Expenses | Add Expense | Status is In Progress | Adds an expense row. |
| Fuel | Issue Fuel | Draft, Planned or In Progress | Creates and submits a [Fuel Entry](fuel-entry.md) for the trip. |

Start Trip shows `Trip must be submitted before starting` or `Trip must be in Planned status to start` when the trip is in another state.

### Complete Trip dialog

The dialog shows the telematics odometer and the odometer on record, and asks for **End Odometer (km)**, **Fuel Consumed (L)** and **Completion Notes**. Without a telematics device you must type the End Odometer. When you confirm, the system:

1. Sets status Completed, Actual End, Completed By and Complete Method.
2. Stores End Odometer and updates the vehicle's Last Odometer.
3. Calculates Actual Distance and Fuel Efficiency, and the telematics fuel variance (Warning above 5 percent, Critical above 10 percent of fuel issued). A Critical variance creates a [Fleet Alert](fleet-alert.md) and notifies Fleet Managers.
4. Posts the expense **Journal Entry**: a debit per expense account and cost center, a debit for fuel bought at external stations to the account of the Trip Expense Type named Fuel, and one credit line to the trip's Payable Account or the company's Default Cash Account. Internal-tank fuel is not in this Journal Entry; its stock entry already booked it. No Journal Entry is made when both amounts are zero.
5. Marks the vehicle and trailer Available.
6. Refreshes the driver's performance statistics, the route's averages and the vehicle's lifetime cost statistics.
7. Creates a post-trip [Truck and Trailer Inspection](truck-and-trailer-inspection.md) for the vehicle (and the trailer) when an inspection template exists for its type; otherwise an alert says `No inspection template found for vehicle {0}. Skipping auto-inspection.`

Errors you may see at this step: `Trip must be In Progress to complete`, `Row {0}: No expense account found for expense type '{1}'. Please set an expense account on the Trip Expense Type.` (title Missing Expense Account), `No payable/cash account found. Please set 'Payable Account' on the Trip or 'Default Cash Account' on Company {0}.` (title Missing Credit Account) and `Trip Expense Type 'Fuel' is required for external station fuel accounting. Please create a Trip Expense Type named 'Fuel' with an expense account.`

## What happens when you cancel

- The vehicle and trailer Availability returns to Available. When the trip was In Progress, the vehicle's **Is Available** check box (which Start Trip clears) stays cleared; tick it on the Vehicle form, otherwise the vehicle is not offered in the Reassign Trip dialog of a [Trip Breakdown](trip-breakdown.md).
- A Journal Entry already posted for the trip stays submitted. Cancel it yourself from the Journal Entry if the expenses did not happen.
- The Status field keeps its previous value (Planned or Completed, for example) while the document shows as Cancelled.
- Cancelling a trip that has submitted Fuel Entries does not complete from the trip form: the dialog **Cancel All Documents** lists the Fuel Entry and its Stock Entry, and the entries and the trip each refuse to cancel while the other exists (`Cannot delete or cancel because Trip {0} is linked with Fuel Entry {1}`). Cancel the Fuel Entries from the Fuel Entry list first (select the rows, **Actions**, **Cancel**), then cancel the trip. See [Trip lifecycle](../workflows/trip-lifecycle.md#cancel-a-trip).

## See also

- [Trip lifecycle](../workflows/trip-lifecycle.md)
- [Trip breakdowns](../workflows/trip-breakdowns.md)
- [Trip Breakdown](trip-breakdown.md), [Route](route.md), [Trip Expense Type](trip-expense-type.md)
- [Fuel Entry](fuel-entry.md), [Driver](driver.md)
- [Custom fields added to Vehicle](custom-fields.md#vehicle-fields)
- [Trip to accounting](../developer/trip-to-accounting.md)
