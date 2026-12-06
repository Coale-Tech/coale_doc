---
title: Tyre Inspection
order: 220
---

A Tyre Inspection records the tread depth, pressure, wear and damage of every tyre on a vehicle, works out whether the vehicle passes, and raises a corrective [Fleet Work Order](fleet-work-order.md) when something needs attention.

![Draft Tyre Inspection of six tyres with a Fail result and follow-up required](../images/tyre-inspection-01-form.png)

- DocType: `Tyre Inspection` (module Fleet Management), submittable.
- Naming: `naming_series:`.
- Track changes: yes.
- Linked DocTypes: Vehicle, Employee, [Tyre Inspection Item](tyre-inspection.md), [Fleet Work Order](fleet-work-order.md).

Inspection types are Routine, Pre-Trip, Post-Trip, Scheduled and Incident.

## Filling the inspection

1. Create the inspection, pick the vehicle and enter the odometer reading and inspector.
2. Save the document once. Choose **Actions > Fetch Vehicle Tyres** to add a row for every [Tyre](tyre.md) currently fitted to the vehicle, with its position and recommended pressure. If you change the vehicle on a document that already has rows, the form asks whether to clear them and fetch again.
3. Enter tread depth and pressure for each row, pick the condition, wear pattern and action required, and tick **Damage Found** with a description where relevant.
4. Save. The summary is calculated, then submit.

The button appears on draft documents that have a vehicle. The messages you can see are `Please save the document first before fetching tyres`, `Please select a vehicle first`, `No tyres found on vehicle {0}` and `{0} tyres added to inspection`.

## Calculations on save

- **Pressure Variance** is the measured pressure minus the recommended pressure.
- **Overall Condition**:
    - **Fail** when any row is `Condemned` or has the action `Replace`. Follow-up Required is ticked.
    - **Warning** when any row is Fair or Poor, has damage found, or has an action other than None or Inflate. Follow-up Required is ticked.
    - **Pass** otherwise.
- Each tyre must be fitted to the inspection's vehicle. Otherwise you see `Tyre {0} is not currently installed on vehicle {1}. It is on {2}`.

## What submit does

- Writes each row's tread depth and condition to the [Tyre](tyre.md).
- Raises the vehicle's last odometer when the reading is higher.
- When **Follow-up Required** is ticked, creates a [Fleet Work Order](fleet-work-order.md): Corrective, priority High after a Fail and Medium after a Warning, scheduled today and linked back through **Tyre Inspection**. It stores the work order in **Fleet Work Order** and shows `Fleet Work Order {0} created for tyre issues`.

![Tyre Inspection list for a vehicle](../images/tyre-inspection-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Inspection Details** | | Section | | |
| Naming Series | `naming_series` | Select | Yes | Series used to name the inspection. Options: `TINSP-.YYYY.-.####`. |
| Inspection Date | `inspection_date` | Date | Yes | Date of the inspection. Default `Today`. Shown in list view. |
| Inspection Type | `inspection_type` | Select | Yes | Reason for the inspection. Options: `Routine`, `Pre-Trip`, `Post-Trip`, `Scheduled`, `Incident`. Shown in list view. |
| Vehicle | `vehicle` | Link | Yes | Vehicle inspected. Links to Vehicle. Shown in list view. |
| Vehicle Plate | `vehicle_plate` | Data |  | Licence plate of the vehicle. Read-only. Fetched from `vehicle.license_plate`. |
| Odometer Reading (km) | `odometer_reading` | Float | Yes | Odometer at the inspection. Raises the vehicle odometer when higher. |
| Inspector | `inspector` | Link |  | Employee who carried out the inspection. Links to Employee. |
| Inspector Name | `inspector_name` | Data |  | Name of the inspector. Read-only. Fetched from `inspector.employee_name`. |
| **Inspection Items** | | Section | | |
| Tyre Inspection Items | `items` | Table | Yes | One row per tyre. Use Fetch Vehicle Tyres to fill it. Child table of [Tyre Inspection Item](tyre-inspection.md). |
| **Summary** | | Section | | |
| Overall Condition | `overall_condition` | Select |  | Pass, Warning or Fail, worked out from the rows on save. Options: `Pass`, `Warning`, `Fail`. Read-only. Shown in list view. |
| Follow-up Required | `follow_up_required` | Check |  | Set when the result is Warning or Fail. Read-only. |
| Recommended Action | `recommended_action` | Small Text |  | Your recommendation for the follow-up. |
| **Reference** | | Section | | |
| Fleet Work Order | `fleet_work_order` | Link |  | Work order created on submit when follow-up is required. Links to [Fleet Work Order](fleet-work-order.md). Read-only. |
| Amended From | `amended_from` | Link |  | Original document when this one is an amendment. Links to [Tyre Inspection](tyre-inspection.md). Read-only. |
| **Notes** | | Section | | |
| Notes | `notes` | Text Editor |  | Free notes. |

### Inspection items

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Tyre | `tyre` | Link | Yes | Tyre inspected. It must be on the inspection's vehicle. Links to [Tyre](tyre.md). Shown in list view. |
| Serial Number | `serial_number` | Data |  | Serial number of the tyre. Read-only. Fetched from `tyre.serial_number`. |
| Position | `position` | Data |  | Position of the tyre on the vehicle. Read-only. Fetched from `tyre.current_position`. Shown in list view. |
| Tread Depth (mm) | `tread_depth_mm` | Float | Yes | Measured tread depth in mm. Written to the tyre on submit. Shown in list view. |
| Pressure (PSI) | `pressure_psi` | Float |  | Measured pressure. Shown in list view. |
| Recommended Pressure (PSI) | `recommended_pressure_psi` | Float |  | Target pressure. |
| Pressure Variance | `pressure_variance` | Float |  | Measured pressure minus recommended pressure. Calculated on save. Read-only. |
| Condition | `condition` | Select | Yes | Condition found. Condemned makes the inspection fail. Options: `Excellent`, `Good`, `Fair`, `Poor`, `Condemned`. Shown in list view. |
| Wear Pattern | `wear_pattern` | Select |  | Wear pattern observed. Options: (blank), `Even`, `Center Wear`, `Edge Wear`, `One-Sided`, `Cupping`, `Feathering`, `Flat Spots`. |
| Damage Found | `damage_found` | Check |  | Tick if the tyre is damaged. |
| Damage Description | `damage_description` | Small Text |  | Describe the damage. Shown when `eval:doc.damage_found`. |
| Action Required | `action_required` | Select |  | Follow-up action. Replace makes the inspection fail; any action other than None or Inflate makes it a warning. Options: `None`, `Inflate`, `Rotate`, `Balance`, `Align`, `Repair`, `Replace`. Shown in list view. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes | Yes | Yes |  | Yes | Yes |

Inspection items:

Child table: access follows the parent document.

## See also

- [Tyre](tyre.md) and [Tyre Movement](tyre-movement.md)
- [Fleet Work Order](fleet-work-order.md)
- [Tyre inspections workflow](../workflows/tyre-inspections.md)
