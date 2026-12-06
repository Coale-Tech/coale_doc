---
title: Trip Breakdown
order: 40
---

A Trip Breakdown records a vehicle fault or accident during a [Trip](trip.md). Saving it puts the trip in Breakdown status, opens an emergency [Fleet Work Order](fleet-work-order.md) for the vehicle and lets you create a resumption trip with another vehicle or driver.

![Trip Breakdown form for a mechanical fault](../images/trip-breakdown-01-form.png)

- DocType: `Trip Breakdown` (module Fleet Management), standard.
- Naming: `naming_series:`.
- Track changes: yes.
- Linked DocTypes: [Trip](trip.md), Vehicle, [Driver](driver.md), [Breakdown Photo](trip-breakdown.md), [Fleet Work Order](fleet-work-order.md).

![Trip Breakdown list](../images/trip-breakdown-02-list.png)

The Trip Breakdown is not submittable: it stays editable, and its status field drives what happens to the trip. For the full procedure see [Trip breakdowns](../workflows/trip-breakdowns.md).

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Series | `naming_series` | Select | Yes | Options: `BRK-.YYYY.-.####`. Default `BRK-.YYYY.-.####`. |
| **Trip Details** | | Section | | |
| Trip | `trip` | Link | Yes | Required. The trip must be In Progress or Breakdown when the record is created. Links to [Trip](trip.md). Shown in list view. |
| Vehicle | `vehicle` | Link |  | Fetched from the trip. Links to Vehicle. Read-only. Fetched from `trip.vehicle`. Shown in list view. |
| Driver | `driver` | Link |  | Fetched from the trip. Links to [Driver](driver.md). Read-only. Fetched from `trip.driver`. |
| Breakdown Date | `breakdown_date` | Datetime | Yes | Defaults to the current date and time. Default `Now`. Shown in list view. |
| Status | `status` | Select | Yes | Active puts the trip in Breakdown. Resolved returns it to In Progress. Reassigned is set when a resumption trip is created. Options: `Active`, `Resolved`, `Reassigned`. Default `Active`. Shown in list view. |
| Resolution Date | `resolution_date` | Datetime |  | Set when a resumption trip is created. Shown when `eval:doc.status!='Active'`. Required when `eval:doc.status=='Resolved'`. |
| **Location** | | Section | | |
| Location Description | `location` | Data |  | Free-text description of where the vehicle stopped. Shown in list view. |
| Latitude | `latitude` | Float |  |  |
| Longitude | `longitude` | Float |  |  |
| Map Location | `geolocation` | Geolocation |  | Map pin of the breakdown. |
| **Details** | | Section | | |
| Breakdown Description | `description` | Small Text | Yes | Required. |
| Breakdown Type | `breakdown_type` | Select |  | Options: `Mechanical`, `Electrical`, `Tyre`, `Accident`, `Other`. Shown in list view. |
| Severity | `severity` | Select | Yes | Required. Minor means the vehicle can still be driven; Major means it cannot. Options: `Minor (Vehicle Driveable)`, `Major (Vehicle Undriveable)`. Shown in list view. |
| Photos | `photos` | Table |  | Photos of the fault. Child table of [Breakdown Photo](trip-breakdown.md). |
| Resolution Notes | `resolution_notes` | Small Text |  | Shown when `eval:doc.status!='Active'`. |
| **Costs & Follow-up** | | Section | | |
| Estimated Cost | `cost_estimate` | Currency |  | Expected repair cost. |
| Actual Cost | `actual_cost` | Currency |  | Final repair cost, entered by hand. Shown when `eval:doc.status!='Active'`. |
| Resumption Trip | `resumption_trip` | Link |  | The Draft trip created by Reassign Trip. Links to [Trip](trip.md). Read-only. |
| Work Order | `work_order` | Link |  | The Emergency Fleet Work Order created automatically when the record is saved for the first time. Links to [Fleet Work Order](fleet-work-order.md). |

### Child table: Breakdown Photo

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Photo | `photo` | Attach Image | Yes | Required image. Shown in list view. |
| Caption | `caption` | Data |  | Optional description. Shown in list view. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes |  |  |  |  | Yes |

## What happens when you save

- **A new breakdown needs a trip that is In Progress or already in Breakdown.** Any other status stops the save with `Trip must be In Progress to create a breakdown record`.
- **On the first save**, an Emergency [Fleet Work Order](fleet-work-order.md) is created for the vehicle with status Pending and priority Urgent. Its problem description reads `Breakdown ({type}): {description}`, it is linked back in the **Work Order** field and to the trip as its source, and a message shows its number. The work order stays Draft until you submit it.
- **Every save** copies the breakdown status to the trip:

| Breakdown status | Effect on the trip |
|---|---|
| Active | Trip status becomes Breakdown. Breakdown Date, Breakdown Location and Breakdown Status (Active) are copied to the Trip Control tab. |
| Resolved | Trip status returns to In Progress and Breakdown Status becomes Resolved. |
| Reassigned | Breakdown Status becomes Reassigned and the Resumption Trip field is copied to the trip. |

Set the status to Resolved yourself when the vehicle is repaired and the trip continues. Enter the **Actual Cost** by hand; it is not calculated from the work order.

## Reassign Trip

On an Active breakdown that has no resumption trip, the form shows **Reassign Trip** under **Actions**. The dialog asks for a **Vehicle** and a **Driver**. It lists only vehicles that are available, have the same fleet type and vehicle type as the vehicle that stopped, and drivers with status Active who are not on a Planned or In Progress trip. When nothing qualifies, the message is `No available vehicles found for reassignment`.

**Create Resumption Trip** then:

1. Copies the original trip into a new Draft trip: same route, origin, destination, planned dates, company and cost settings. The new trip has no expense rows, fuel entries, Journal Entry, actual start or end.
2. Uses the vehicle and driver you chose.
3. Sets the new trip's Start Odometer to the original trip's End Odometer, or its Start Odometer when there is no end reading. The value is not taken from the new vehicle, so check it before you start the new trip.
4. Sets this breakdown to Reassigned, fills **Resolution Date** and **Resumption Trip**.

The original trip keeps status Breakdown. Cancel it when it is no longer needed; cancelling frees its vehicle. Submit the resumption trip and start it as usual.

Errors: `Can only create resumption for active breakdowns` and `Resumption trip already exists: {0}`.

## Other ways to create a breakdown

A [Fleet Accident Report](fleet-accident-report.md) on a trip in which the vehicle cannot be driven creates a Trip Breakdown and its work order automatically. A script or integration can also call `coale_fleet.fleet_management.doctype.trip_breakdown.trip_breakdown.create_breakdown_from_trip`, which requires the trip to be In Progress: `Trip must be In Progress to mark as breakdown`.

## See also

- [Trip breakdowns](../workflows/trip-breakdowns.md)
- [Trip](trip.md), [Fleet Work Order](fleet-work-order.md), [Driver](driver.md)
- [Fleet Accident Report](fleet-accident-report.md)
