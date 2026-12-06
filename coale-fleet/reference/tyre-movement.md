---
title: Tyre Movement
order: 215
---

A Tyre Movement is the submitted record of what happens to one or more tyres: fitting, removal, rotation, transfer to a warehouse, transfer to a retreader or disposal. Submitting it updates the tyres, their installation history, the vehicle odometer and, when stock is tracked, the stock ledger.

![Submitted Tyre Movement installing six tyres on a prime mover](../images/tyre-movement-01-form-installation.png)

- DocType: `Tyre Movement` (module Fleet Management), submittable.
- Naming: `naming_series:`.
- Track changes: yes.
- Linked DocTypes: Company, Vehicle, [Tyre Movement Item](tyre-movement.md), Warehouse, [Fleet Work Order](fleet-work-order.md), Stock Entry.

## Movement types

| Type | What you enter | What submit does |
|---|---|---|
| Installation | Vehicle, odometer, and for each tyre a **To Position** | Adds an installation history row, sets the tyre to In Service with its vehicle and position, clears its warehouse |
| Removal | Vehicle, odometer, and the tyres to remove (**From Position** is filled in for you) | Closes the history row, adds the kilometres run to total km traveled, sets the tyre to Spare and records the **To Warehouse** |
| Rotation | Vehicle, odometer, and a new **To Position** per tyre | Changes the tyre's position |
| Transfer to Warehouse | From and To Warehouse | Sets the tyre's warehouse |
| Transfer to Retread | The tyres | Sets the tyre to Retreading, ready for a [Tyre Retread](tyre-retread.md) |
| Disposal | The tyres and a reason | Sets the tyre to Disposed |

![Submitted Removal movement](../images/tyre-movement-02-form-removal.png)

## Checks on save

| Message | Cause |
|---|---|
| `Vehicle is required for {0}` | An Installation, Removal or Rotation has no vehicle |
| `To Position is required for tyre {0} in {1}` | An Installation or Rotation row has no target position |
| `Invalid tyre position '{0}' for vehicle {1}. Valid positions: {2}` | The vehicle has a [Vehicle Tyre Configuration](vehicle-tyre-configuration.md) that does not list the position |
| `Tyre {0} is not available for installation. Current status: {1}` | The tyre is not New or Spare |
| `Tyre {0} is already installed on vehicle {1}` | The tyre is already In Service |
| `Tyre {0} is not in service. Current status: {1}` | A Removal or Rotation uses a tyre that is not In Service |
| `Tyre {0} is not installed on vehicle {1}` | The tyre is fitted to a different vehicle |
| `Tyre {0} cannot be sent for retread. Current status: {1}` | A Transfer to Retread uses a tyre that is not Spare or In Service |
| `Tyre {0} has reached maximum retread count ({1})` | The tyre has used all its allowed retreads |

![Draft Transfer to Retread movement waiting to be submitted](../images/tyre-movement-03-form-draft.png)

## What submit changes

For every tyre row the movement writes the tread depth and condition you entered, if any, to the [Tyre](tyre.md). It raises the vehicle's last odometer when your reading is higher.

When removing, the kilometres run are the removal odometer minus the odometer at installation. They are added to the tyre's **Total Km Traveled**, which drives its cost per km and amortization.

### Stock entries

If a movement has the right warehouses and the tyre has an **Item Code**, submitting also creates and submits a Stock Entry, shows `Stock Entry {0} created`, and stores it in **Stock Entry**:

| Movement | Stock Entry type | Warehouse used |
|---|---|---|
| Installation | Material Issue | From Warehouse |
| Removal | Material Receipt | To Warehouse |
| Transfer to Warehouse | Material Transfer | From Warehouse to To Warehouse |

The Item must be serialised and have a Serial No with the same name as the tyre serial number. Leave the warehouses empty, or leave the tyre's Item Code empty, to record the movement without a stock entry.

> **Unverified:** A Removal that receives the tyre into a warehouse, followed later by an Installation of the same tyre from stock, could not be completed on the verification site. The removal and the stock entry worked; use a removal without a warehouse if you do not need the stock receipt.

Transfer to Retread and Disposal clear the tyre's vehicle, position and warehouse. They do not close the tyre's installation history row, so use a Removal first when you want the kilometres run recorded.

## Cancelling

Cancelling reverses the changes to the tyres and cancels the linked Stock Entry. Reversing an Installation returns the tyre to Spare if it has been retreaded, otherwise to New. Reversing a Disposal sets the tyre's status to `Scrap`.

![Tyre Movement list with draft and submitted movements](../images/tyre-movement-04-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Movement Details** | | Section | | |
| Naming Series | `naming_series` | Select | Yes | Series used to name the movement. Options: `TM-.YYYY.-.####`. |
| Movement Type | `movement_type` | Select | Yes | What happens to the tyres: Installation, Removal, Rotation, Transfer to Warehouse, Transfer to Retread or Disposal. Options: `Installation`, `Removal`, `Rotation`, `Transfer to Warehouse`, `Transfer to Retread`, `Disposal`. Shown in list view. |
| Posting Date | `posting_date` | Date | Yes | Date of the movement. Used for installation history dates. Default `Today`. Shown in list view. |
| Posting Time | `posting_time` | Time |  | Time of the movement. |
| Company | `company` | Link | Yes | Company that owns the stock entry created for the movement. Links to Company. Default `__user_company`. |
| Vehicle | `vehicle` | Link |  | Vehicle concerned. Required for Installation, Removal and Rotation. Links to Vehicle. Shown when `eval:['Installation', 'Removal', 'Rotation'].includes(doc.movement_type)`. Shown in list view. |
| Vehicle Plate | `vehicle_plate` | Data |  | Licence plate of the vehicle. Read-only. Fetched from `vehicle.license_plate`. Shown when `eval:doc.vehicle`. |
| Odometer Reading (km) | `odometer_reading` | Float |  | Vehicle odometer at the time of the movement. Used for km traveled; raises the vehicle odometer when higher. Shown when `eval:doc.vehicle`. |
| Reason | `reason` | Select |  | Why the movement is made. Options: (blank), `New Installation`, `Scheduled Rotation`, `Damage`, `Wear`, `Puncture`, `Retread`, `Scrap`, `Other`. |
| **Tyres** | | Section | | |
| Tyres | `tyres` | Table | Yes | Tyres moved by this document. Child table of [Tyre Movement Item](tyre-movement.md). |
| **Warehouse** | | Section | | |
| From Warehouse | `from_warehouse` | Link |  | Warehouse the tyres leave. Used by Installation and Transfer to Warehouse. Links to Warehouse. Shown when `eval:['Installation', 'Transfer to Warehouse'].includes(doc.movement_type)`. |
| To Warehouse | `to_warehouse` | Link |  | Warehouse the tyres go to. Used by Removal and Transfer to Warehouse. Links to Warehouse. Shown when `eval:['Removal', 'Transfer to Warehouse'].includes(doc.movement_type)`. |
| **Reference** | | Section | | |
| Fleet Work Order | `fleet_work_order` | Link |  | Fleet Work Order the movement belongs to, if any. Links to [Fleet Work Order](fleet-work-order.md). |
| Stock Entry | `stock_entry` | Link |  | Stock Entry created on submit when warehouses are set and the tyre has an Item. Links to Stock Entry. Read-only. |
| Amended From | `amended_from` | Link |  | Original document when this one is an amendment. Links to [Tyre Movement](tyre-movement.md). Read-only. |
| **Notes** | | Section | | |
| Notes | `notes` | Text Editor |  | Free notes. |

### Tyres table

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Tyre | `tyre` | Link | Yes | Tyre being moved. Links to [Tyre](tyre.md). Shown in list view. |
| Serial Number | `serial_number` | Data |  | Serial number of the tyre. Read-only. Fetched from `tyre.serial_number`. Shown in list view. |
| From Position | `from_position` | Link |  | Current position. Filled from the tyre for Removal and Rotation. Links to [Tyre Position](tyre-position.md). Shown in list view. |
| To Position | `to_position` | Link |  | Target position. Required for Installation and Rotation; checked against the vehicle's tyre configuration. Links to [Tyre Position](tyre-position.md). Shown in list view. |
| Tread Depth (mm) | `tread_depth_mm` | Float |  | Tread depth measured at the movement. Written to the tyre on submit. Shown in list view. |
| Condition | `condition` | Select |  | Condition at the movement. Written to the tyre on submit. Options: (blank), `Excellent`, `Good`, `Fair`, `Poor`, `Condemned`. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes | Yes | Yes |  | Yes | Yes |

Tyres table:

Child table: access follows the parent document.

## See also

- [Tyre](tyre.md), [Tyre Inspection](tyre-inspection.md) and [Tyre Retread](tyre-retread.md)
- [Vehicle Tyre Configuration](vehicle-tyre-configuration.md)
- [Fleet Work Order](fleet-work-order.md)
- [Tyre management workflow](../workflows/tyre-management.md)
