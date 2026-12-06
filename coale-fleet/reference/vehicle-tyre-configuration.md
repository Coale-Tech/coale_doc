---
title: Vehicle Tyre Configuration
order: 210
---

A Vehicle Tyre Configuration is a reusable tyre layout, such as `6x4 Prime Mover` with eleven positions, that you assign to vehicles so that movements and inspections accept only positions the vehicle really has.

![Vehicle Tyre Configuration for a 6x4 prime mover with eleven tyre positions](../images/vehicle-tyre-configuration-01-form.png)

- DocType: `Vehicle Tyre Configuration` (module Fleet Management), standard.
- Naming: `field:vehicle_type`.
- Track changes: yes.
- Linked DocTypes: [Vehicle Tyre Position](vehicle-tyre-configuration.md).

The app includes layouts for 4x2 single and dual rear trucks, 6x4 and 6x2 trucks, and 2-axle and 3-axle semi-trailers. Create another for any vehicle type that differs.

## Behaviour

- Add one row per wheel position in **Positions**. The table is required, and each position code must be unique within the layout. If a code is repeated you see `Duplicate position code '{pos.position_code}'. Each position must have a unique code.`
- **Total Positions** and **Includes Spare Positions** are calculated on save from the rows.
- Assign the layout in the **Tyre Configuration** field of the Vehicle, in its **Tyre Management** section. After that, a [Tyre Movement](tyre-movement.md) that fits or rotates a tyre to a position outside the layout is refused with `Invalid tyre position '{0}' for vehicle {1}. Valid positions: {2}`.
- A vehicle without a configuration accepts any position code.

### Positions table

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Position Code | `position_code` | Data | Yes | Code of the position, for example D1LO. Must be unique within the configuration. Shown in list view. |
| Position Name | `position_name` | Data | Yes | Full name, for example Drive 1 Left Outer. Shown in list view. |
| Axle | `axle` | Select | Yes | Axle the position belongs to. Options: `Steer`, `Drive 1`, `Drive 2`, `Trailer 1`, `Trailer 2`, `Trailer 3`, `Spare`. Shown in list view. |
| Side | `side` | Select |  | Side of the vehicle. Options: `Left`, `Right`, `Center`, `N/A`. Shown in list view. |
| Is Spare | `is_spare` | Check |  | Tick for a spare wheel position. Default `0`. |
| Display Order | `display_order` | Int |  | Order used when listing positions. |

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Vehicle Type | `vehicle_type` | Data | Yes | Name of the layout, for example 6x4 Prime Mover. It is the record name and is what you pick on the Vehicle. Unique. Shown in list view. |
| Description | `description` | Small Text |  | What the layout covers. |
| Total Positions | `total_positions` | Int |  | Number of rows in Positions. Calculated on save. Read-only. Shown in list view. |
| Includes Spare Positions | `includes_spare` | Check |  | Ticked automatically when at least one position is a spare. Calculated on save. Read-only. |
| **Tyre Positions** | | Section | | |
| Positions | `positions` | Table | Yes | The tyre positions of the layout. At least one row is required and position codes must be unique. Child table of [Vehicle Tyre Position](vehicle-tyre-configuration.md). |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes |  |  |  | Yes | Yes |

## See also

- [Tyre Position](tyre-position.md)
- [Tyre Movement](tyre-movement.md)
- [Tyre management workflow](../workflows/tyre-management.md)
