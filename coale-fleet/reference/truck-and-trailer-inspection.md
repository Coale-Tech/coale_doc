---
title: Truck and Trailer Inspection
order: 235
---

A Truck and Trailer Inspection is a pre-trip or periodic safety check of a truck or trailer: you go through a checklist built from a [Truck Inspections Template](truck-inspections-template.md), mark each point Pass, Fail or N/A, and an inspection with a Fail result raises a corrective [Fleet Work Order](fleet-work-order.md).

![Completed Truck and Trailer Inspection with a Fail result and its corrective work order](../images/truck-and-trailer-inspection-01-form-a.png)

![Inspection checklist sections of the same inspection](../images/truck-and-trailer-inspection-01-form-b.png)

![Remaining sections of the same inspection](../images/truck-and-trailer-inspection-01-form-c.png)

- DocType: `Truck and Trailer Inspection` (module Fleet Maintainance), submittable.
- Naming: `TTI-.####`.
- Track changes: yes.
- Linked DocTypes: Vehicle, Company, [Trip](trip.md), [Truck Inspections Template](truck-inspections-template.md), [Driver](driver.md), [Fleet Inspection Item](fleet-work-order.md), [Truck Lighting](truck-inspection-checklists.md), [Truck Engine](truck-inspection-checklists.md), [Truck Brakes](truck-inspection-checklists.md), [Truck Fuel System](truck-inspection-checklists.md), [Truck Power Train](truck-inspection-checklists.md), [Truck Electronics](truck-inspection-checklists.md), [Truck Electrical Checklist](truck-inspection-checklists.md), [Truck Steering Checklist](truck-inspection-checklists.md), [Truck Tire Checklist](truck-inspection-checklists.md), [Truck Tires Checklist](truck-inspection-checklists.md), [Truck Air System](truck-inspection-checklists.md), [Truck Suspension Checklist](truck-inspection-checklists.md), [Fleet Work Order](fleet-work-order.md), User.

## Lifecycle

| Status | How it is reached |
|---|---|
| Draft | A new document |
| Submitted | You submit the document |
| In Progress | **Start Inspection** on a submitted inspection |
| Completed | **Complete Inspection** on a Submitted or In Progress inspection |
| Cancelled | You cancel the document |

Both buttons are on the Desk form: **Start Inspection** appears on a submitted inspection with status Submitted, and **Complete Inspection** is under **Actions** while the status is In Progress. **View Source Trip** and **View Corrective Work Order** appear when those links are set.

## Loading the checklist

When you pick a vehicle the form looks for the template whose name matches the vehicle type (Truck or Trailer). If it finds one it loads the points with the message `{0} inspection points loaded`. If it does not, you see `No default inspection template found for vehicle type {0}. Please select a template manually or create one.` and you can choose a template yourself; the **Inspection Template** list is limited to the vehicle type.

The shipped Truck template loads 67 points and the Trailer template 30. Each point is a row in **Inspection Items** with its area (Lighting, Brake System, Engine, Fuel System, Power Train, Electronics, Electrical, Steering, Tires, Suspension, Air System or Tire Status), the point itself, a critical flag, a result and remarks. The **Critical** flag starts unticked on every loaded row because templates do not carry it; tick it on the rows whose failure should raise the work order priority.

## Results

On save the form counts the Pass, Fail and N/A rows and sets **Inspection Overall Result**:

- **Incomplete** when there are no rows or any row has no result.
- **Fail** when any row is Fail.
- **Pass** when every row has a result and none is marked Fail.

## Start and complete

- **Start Inspection** needs a submitted document, otherwise `Inspection must be submitted before starting`. It sets the status to In Progress.
- **Complete Inspection** needs a Submitted or In Progress document, otherwise `Inspection must be Submitted or In Progress to complete`. It sets Completed, **Completed By** and **Completed On**.
- When the result is Fail, completing creates a corrective [Fleet Work Order](fleet-work-order.md): scheduled for tomorrow, priority High when a point marked Fail is critical and Medium otherwise, with **Source Inspection** and **Source Trip** filled in. The inspection stores it in **Corrective Work Order** and shows `Corrective Work Order {0} created for failed inspection items`.

![Truck and Trailer Inspection list showing draft, in progress and completed inspections](../images/truck-and-trailer-inspection-02-list.png)

## Older checklist tables

The form also carries twelve checklist tables from the previous version of the inspection (lighting, engine, brakes and so on) together with legacy fields for driver name, plate, trailer number, truck type and mileage. New inspections use **Inspection Items**. The old tables are described in [Truck inspection checklists](truck-inspection-checklists.md).

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Truck Inspection** | | Section | | |
| Vehicle | `vehicle` | Link | Yes | Vehicle inspected. Choosing it selects the template for its vehicle type. Links to Vehicle. Shown in list view. |
| Vehicle Plate | `vehicle_plate` | Data |  | Licence plate. Read-only. Fetched from `vehicle.license_plate`. |
| Vehicle Type | `vehicle_type` | Data |  | Vehicle type, used to find the template. Read-only. Fetched from `vehicle.vehicle_type`. |
| Status | `status` | Select |  | Draft, Submitted, In Progress, Completed or Cancelled. Changed by submit, Start Inspection and Complete Inspection. Options: `Draft`, `Submitted`, `In Progress`, `Completed`, `Cancelled`. Default `Draft`. Shown in list view. |
| Company | `company` | Link | Yes | Company. Links to Company. Default `__user_company`. |
| Source Trip | `source_trip` | Link |  | Trip that triggered the inspection. Links to [Trip](trip.md). Read-only. |
| Inspection Template | `inspection_template` | Link |  | Truck Inspections Template whose points are loaded into the checklist. Links to [Truck Inspections Template](truck-inspections-template.md). |
| Driver | `driver` | Link |  | Driver present at the inspection. Links to [Driver](driver.md). |
| Driver Name | `driver_name` | Data |  | Name of the driver. Read-only. Fetched from `driver.full_name`. |
| Odometer Reading (Km) | `odometer_reading` | Float |  | Odometer at the inspection. |
| Inspection Date | `inspection_date` | Date |  | Date of the inspection. |
| **Legacy Trip Reference** | | Section | | |
| Trip Reference | `trip` | Link |  | Trip the inspection relates to. Links to [Trip](trip.md). |
| Truck Driver | `truck_driver` | Data |  | Legacy field: driver name as text. Fetched from `trip.driver`. |
| Truck Plate No | `truck_plate_number` | Data |  | Legacy field: plate as text. Fetched from `trip.trailer_plate`. |
| Trailer No | `trailer_no` | Data |  | Legacy field: trailer number. Fetched from `trip.trailer`. |
| Expected Trip | `expected_trip` | Data |  | Free-text reference to the trip the vehicle is expected to run. |
| Mileage | `mileage` | Data |  | Legacy field: mileage as text. |
| Truck Type | `truck_type` | Link |  | Legacy field. Links to Vehicle. |
| **Inspection Checklist** | | Section | | |
| Inspection Items | `inspection_items` | Table |  | The checklist: one row per inspection point. Child table of [Fleet Inspection Item](fleet-work-order.md). |
| **Inspection Summary** | | Section | | |
| Overall Result | `inspection_overall_result` | Select |  | Incomplete while any row has no result, Fail if any row failed, otherwise Pass. Calculated on save. Options: (blank), `Pass`, `Fail`, `Incomplete`. Read-only. Shown in list view. |
| Pass Count | `inspection_pass_count` | Int |  | Rows marked Pass. Read-only. |
| Fail Count | `inspection_fail_count` | Int |  | Rows marked Fail. Read-only. |
| N/A Count | `inspection_na_count` | Int |  | Rows marked N/A. Read-only. |
| **Truck Lighting Checklist** | | Section | | |
| truck_lighting | `truck_lighting` | Table |  | Legacy checklist table. New inspections use the Inspection Items table instead. Child table of [Truck Lighting](truck-inspection-checklists.md). |
| **Truck Engine Checklist** | | Section | | |
| truck_engine | `truck_engine` | Table |  | Legacy checklist table. New inspections use the Inspection Items table instead. Child table of [Truck Engine](truck-inspection-checklists.md). |
| **Brake System Checklist** | | Section | | |
| truck_brakes | `truck_brakes` | Table |  | Legacy checklist table. New inspections use the Inspection Items table instead. Child table of [Truck Brakes](truck-inspection-checklists.md). |
| **Truck Fuel System** | | Section | | |
| truck_fuel_system | `truck_fuel_system` | Table |  | Legacy checklist table. New inspections use the Inspection Items table instead. Child table of [Truck Fuel System](truck-inspection-checklists.md). |
| **Truck Power Train** | | Section | | |
| truck_power_train | `truck_power_train` | Table |  | Legacy checklist table. New inspections use the Inspection Items table instead. Child table of [Truck Power Train](truck-inspection-checklists.md). |
| **Electronics Checkings** | | Section | | |
| truck_electronics | `truck_electronics` | Table |  | Legacy checklist table. New inspections use the Inspection Items table instead. Child table of [Truck Electronics](truck-inspection-checklists.md). |
| **Electrical Checkings** | | Section | | |
| truck_electrical_checklist | `truck_electrical_checklist` | Table |  | Legacy checklist table. New inspections use the Inspection Items table instead. Child table of [Truck Electrical Checklist](truck-inspection-checklists.md). |
| **Truck Steering Checklist** | | Section | | |
| truck_steering_checklist | `truck_steering_checklist` | Table |  | Legacy checklist table. New inspections use the Inspection Items table instead. Child table of [Truck Steering Checklist](truck-inspection-checklists.md). |
| **Truck Tire Checklist** | | Section | | |
| truck_tire_checklist | `truck_tire_checklist` | Table |  | Legacy checklist table. New inspections use the Inspection Items table instead. Child table of [Truck Tire Checklist](truck-inspection-checklists.md). |
| **Truck Tires Checklist** | | Section | | |
| truck_tires_checklist | `truck_tires_checklist` | Table |  | Legacy checklist table. New inspections use the Inspection Items table instead. Child table of [Truck Tires Checklist](truck-inspection-checklists.md). |
| **Truck Air System Check** | | Section | | |
| truck_air_system | `truck_air_system` | Table |  | Legacy checklist table. New inspections use the Inspection Items table instead. Child table of [Truck Air System](truck-inspection-checklists.md). |
| **Truck Suspension Checklist** | | Section | | |
| truck_suspension_checklist | `truck_suspension_checklist` | Table |  | Legacy checklist table. New inspections use the Inspection Items table instead. Child table of [Truck Suspension Checklist](truck-inspection-checklists.md). |
| **Completion** | | Section | | |
| Corrective Work Order | `corrective_work_order` | Link |  | Work order created when a failed inspection is completed. Links to [Fleet Work Order](fleet-work-order.md). Read-only. |
| Completed By | `completed_by` | Link |  | User who completed the inspection. Links to User. Read-only. |
| Completed On | `completed_on` | Datetime |  | When the inspection was completed. Read-only. |
| **Truck Status** | | Section | | |
| Upload Respective Truck Image | `upload_respective_truck_image` | Attach |  | Photo of the truck. |
| Amended From | `amended_from` | Link |  | Original document when this one is an amendment. Links to [Truck and Trailer Inspection](truck-and-trailer-inspection.md). Read-only. |

### Inspection items

The same child table is described on the [Fleet Work Order](fleet-work-order.md#inspection-items) page.

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes | Yes | Yes |  |  | Yes |

## See also

- [Truck Inspections Template](truck-inspections-template.md) and [Truck inspection checklists](truck-inspection-checklists.md)
- [Fleet Work Order](fleet-work-order.md)
- [Truck and trailer inspections workflow](../workflows/truck-and-trailer-inspections.md)
