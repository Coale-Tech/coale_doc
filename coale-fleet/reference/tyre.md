---
title: Tyre
order: 200
---

A Tyre is the record of one physical tyre: its specification, purchase details, tread depth, where it is fitted, how far it has run and what it has cost per kilometre.

![Tyre form for a spare tyre showing identification, specifications and purchase information](../images/tyre-01-form-a.png)

![Tyre form, performance tracking and cost amortization](../images/tyre-01-form-b.png)

- DocType: `Tyre` (module Fleet Management), standard.
- Naming: `naming_series:`.
- Title field: `serial_number`.
- Track changes: yes.
- Linked DocTypes: Vehicle, [Tyre Position](tyre-position.md), Supplier, Purchase Invoice, Item, Warehouse, [Tyre Installation History](tyre.md).

## How tyres are used

Create a Tyre once, when you buy it. After that you do not edit its status, vehicle or position by hand. Those fields are changed by the documents that describe what happens to the tyre:

- [Tyre Movement](tyre-movement.md) fits, removes, rotates, transfers, sends for retreading and disposes of tyres.
- [Tyre Inspection](tyre-inspection.md) records tread depth, pressure and condition on a vehicle's tyres.
- [Tyre Retread](tyre-retread.md) records a tyre going to a retreader and coming back.

The form shows a **Tyre Movement**, **Tyre Inspection** and **Tyre Retread** connection at the top, so you can see and add related documents from the tyre.

![The Tyre list filtered to demonstration tyres with status, condition, brand and size](../images/tyre-02-list.png)

### Status and condition

| Status | Meaning |
|---|---|
| New | Bought and not yet fitted |
| In Service | Fitted to a vehicle |
| Spare | Removed from a vehicle and available to fit again |
| Retreading | Away at a retreader |
| Scrap | Written off |
| Disposed | Disposed of through a Tyre Movement |

Condition is one of Excellent, Good, Fair, Poor or Condemned. It is set from the measurements you enter on movements and inspections.

## What happens when you save

- **Status guard.** If the old or the new status is In Service, Spare, Retreading or Disposed, a manual change is refused with `Tyre status cannot be changed directly from {0} to {1}. Use Tyre Movement to change tyre status.` Status changes made by Tyre Movement and Tyre Retread are allowed.
- **Warranty.** `warranty_expiry` is the purchase date plus the warranty months.
- **Tread depth.** On a new record the initial tread depth is copied to the current tread depth when you leave the current depth empty. The initial depth defaults to 16 mm and the minimum to 3 mm.
- **Minimum tread.** When the current tread depth is at or below the minimum, the condition is set to `Condemned` and the form shows `Tyre tread depth is at or below minimum ({0}mm). Condition set to Condemned.` Within 2 mm of the minimum you see `Warning: Tyre tread depth is within 2mm of minimum. Consider replacement soon.`
- **Cost per km.** Purchase cost plus the cost of submitted [Tyre Retread](tyre-retread.md) records, divided by total km traveled. It is 0 while total km traveled is 0.
- **Amortization.** Total retread cost is the sum of submitted retread costs. The amortization rate per km is total cost divided by expected life in km. Accumulated cost consumed is the rate multiplied by the km traveled. Remaining value is total cost minus the consumed cost, never below zero.

Total km traveled grows each time a [Tyre Movement](tyre-movement.md) removes the tyre: the odometer at removal minus the odometer at installation is added to it and written to the installation history row.

## Stock tracking

Set **Item Code** to track the tyre in stock. When the Item is serialised and its Serial Nos use the tyre serial numbers, [Tyre Movement](tyre-movement.md) creates and submits a Stock Entry as it fits and removes the tyre. Leave Item Code empty to manage tyres without stock entries.

## Installation history

Every fitting adds a row to **Installation History**: vehicle, position, installation and removal dates, odometer readings and km traveled, with a link to the movement. You do not edit these rows; the movements maintain them.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Tyre Identification** | | Section | | |
| Naming Series | `naming_series` | Select | Yes | Series used to name the tyre record. Options: `TYRE-.YYYY.-.####`. |
| Serial Number | `serial_number` | Data | Yes | Manufacturer serial number or your own unique identifier. It is the title of the tyre and the serial number passed to stock entries. Unique. Shown in list view. |
| Status | `status` | Select | Yes | Lifecycle state. Tyre Movement and Tyre Retread change it; a direct change between In Service, Spare, Retreading and Disposed is blocked. Options: `New`, `In Service`, `Spare`, `Retreading`, `Scrap`, `Disposed`. Default `New`. Shown in list view. |
| Condition | `condition` | Select |  | Overall condition. Set to Condemned automatically when the tread depth reaches the minimum. Options: `Excellent`, `Good`, `Fair`, `Poor`, `Condemned`. Default `Excellent`. Shown in list view. |
| Current Vehicle | `current_vehicle` | Link |  | Vehicle the tyre is fitted to. Set by Tyre Movement. Links to Vehicle. Read-only. |
| Current Position | `current_position` | Link |  | Position on the vehicle, for example FL or D1RO. Set by Tyre Movement. Links to [Tyre Position](tyre-position.md). Read-only. |
| **Specifications** | | Section | | |
| Brand | `brand` | Data | Yes | Manufacturer. Shown in list view. |
| Model | `model` | Data |  | Tyre model or pattern name. |
| Size | `size` | Data | Yes | Tyre size, for example 295/80R22.5. Shown in list view. |
| Ply Rating | `ply_rating` | Data |  | Ply rating marked on the sidewall, for example 16PR. |
| Load Index | `load_index` | Data |  | Load index marked on the sidewall, for example 152/148. |
| Speed Rating | `speed_rating` | Data |  | Speed rating letter marked on the sidewall. |
| Tyre Type | `tyre_type` | Select |  | Intended use of the tyre. Options: (blank), `All Season`, `Summer`, `Winter`, `All Terrain`, `Mud Terrain`, `Highway`. |
| **Purchase Information** | | Section | | |
| Purchase Date | `purchase_date` | Date |  | Date of purchase. Also the start of the warranty period. |
| Purchase Cost | `purchase_cost` | Currency |  | Purchase price of one tyre. Used for cost per km and amortization. |
| Supplier | `supplier` | Link |  | Supplier the tyre was bought from. Links to Supplier. |
| Warranty (Months) | `warranty_months` | Int |  | Warranty length in months. With the purchase date it gives the warranty expiry. |
| Warranty Expiry | `warranty_expiry` | Date |  | Purchase date plus the warranty months. Calculated on save. Read-only. |
| Purchase Invoice | `purchase_invoice` | Link |  | Purchase Invoice for the tyre, for reference. Links to Purchase Invoice. |
| **Stock Integration** | | Section | | |
| Item Code | `item_code` | Link |  | Item used for stock tracking. Leave empty if you do not track tyres in stock; Tyre Movement then creates no Stock Entry. Links to Item. |
| Warehouse | `warehouse` | Link |  | Warehouse holding the tyre while it is not on a vehicle. Cleared on installation. Links to Warehouse. |
| **Performance Tracking** | | Section | | |
| Initial Tread Depth (mm) | `initial_tread_depth_mm` | Float |  | Tread depth of the new tyre in mm. Default 16. Default `16`. |
| Current Tread Depth (mm) | `current_tread_depth_mm` | Float |  | Latest tread depth in mm. Updated by Tyre Movement and Tyre Inspection. |
| Minimum Tread Depth (mm) | `minimum_tread_depth_mm` | Float |  | Replacement threshold in mm. At or below this depth the tyre is set to Condemned. Default 3. Default `3`. |
| Total Km Traveled | `total_km_traveled` | Float |  | Distance covered on vehicles, added up each time the tyre is removed. Read-only. |
| Expected Life (km) | `expected_life_km` | Float |  | Manufacturer expected life in km. Used for the amortization rate. |
| Cost per Km | `cost_per_km` | Currency |  | Purchase cost plus submitted retread costs, divided by the total km traveled. Zero while the km is zero. Read-only. |
| Retread Count | `retread_count` | Int |  | Number of completed retreads. Increased when a passed Tyre Retread is submitted. Default `0`. Read-only. |
| Max Retreads Allowed | `max_retreads` | Int |  | Retreads allowed before the tyre can no longer be sent. Default 2. Default `2`. |
| **Cost Amortization** | | Section | | |
| Amortization Rate Per KM | `amortization_rate_per_km` | Currency |  | Total cost (purchase plus retreads) divided by the expected life in km. Read-only. |
| Total Retread Cost | `total_retread_cost` | Currency |  | Sum of the costs of submitted Tyre Retread records for this tyre. Read-only. |
| Accumulated Cost Consumed | `accumulated_cost_consumed` | Currency |  | Amortization rate multiplied by the km traveled. Read-only. |
| Remaining Value | `remaining_value` | Currency |  | Total cost minus the cost consumed, never below zero. Read-only. |
| **Installation History** | | Section | | |
| Installation History | `installation_history` | Table |  | One row per fitting: vehicle, position, dates and odometer readings. Maintained by Tyre Movement. Child table of [Tyre Installation History](tyre.md). Read-only. |
| **Notes** | | Section | | |
| Notes | `notes` | Text Editor |  | Free notes about the tyre. |

### Installation History

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Vehicle | `vehicle` | Link |  | Vehicle the tyre was fitted to. Links to Vehicle. Read-only. Shown in list view. |
| Position | `position` | Data |  | Position code on that vehicle. Read-only. Shown in list view. |
| Installed On | `installed_on` | Date |  | Posting date of the installation movement. Read-only. Shown in list view. |
| Removed On | `removed_on` | Date |  | Posting date of the removal movement. Read-only. Shown in list view. |
| Odometer at Install (km) | `odometer_at_install` | Float |  | Vehicle odometer when fitted. Read-only. |
| Odometer at Removal (km) | `odometer_at_removal` | Float |  | Vehicle odometer when removed. Read-only. |
| Km Traveled | `km_traveled` | Float |  | Odometer at removal minus odometer at install. Read-only. Shown in list view. |
| **Reference** | | Section | | |
| Tyre Movement | `tyre_movement` | Link |  | Tyre Movement that recorded the installation. Links to [Tyre Movement](tyre-movement.md). Read-only. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes |  |  |  | Yes | Yes |

Installation History:

Child table: access follows the parent document.

## See also

- [Tyre Movement](tyre-movement.md), [Tyre Inspection](tyre-inspection.md) and [Tyre Retread](tyre-retread.md)
- [Tyre Position](tyre-position.md) and [Vehicle Tyre Configuration](vehicle-tyre-configuration.md)
- [Tyre management workflow](../workflows/tyre-management.md)
- [Roles and Permissions](../getting-started/roles-and-permissions.md)
