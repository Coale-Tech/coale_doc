---
title: Tyre Position
order: 205
---

A Tyre Position is a named place for a tyre on a vehicle, such as Front Left (`FL`) or Drive 1 Right Outer (`D1RO`). Positions are the vocabulary used by [Vehicle Tyre Configuration](vehicle-tyre-configuration.md), [Tyre Movement](tyre-movement.md) and [Tyre Inspection](tyre-inspection.md).

![Tyre Position form for the Front Left position](../images/tyre-position-01-form.png)

- DocType: `Tyre Position` (module Fleet Management), standard.
- Naming: `field:position_code`.
- Title field: `position_name`.
- Track changes: yes.

The app ships with 29 positions: steering (`FL`, `FR`), drive axles (`D1L`, `D1R`, `D1LO`, `D1LI`, `D1RO`, `D1RI` and the same for `D2`), trailer axles (`T1` to `T3`, each with left/right and outer/inner codes) and the spare (`SP`). Add your own only when a vehicle has a wheel that none of them describes.

![Tyre Position list showing the standard codes with their type and axle](../images/tyre-position-02-list.png)

## Behaviour

- The position code is stripped of spaces and upper-cased, and it becomes the record name. Two positions cannot share a code.
- Untick **Is Active** to retire a position without deleting records that use it.
- A position does nothing on its own. It takes effect when you list it in a [Vehicle Tyre Configuration](vehicle-tyre-configuration.md) and assign that layout to a vehicle.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Position Code | `position_code` | Data | Yes | Short code, upper-cased on save. It is the record name. Used in vehicle configurations, for example FL or D1RO. Unique. Shown in list view. |
| Position Name | `position_name` | Data | Yes | Full name, for example Front Left. Shown in list view. |
| Position Type | `position_type` | Select | Yes | Group of the position. Options: (blank), `Steering`, `Drive`, `Trailer`, `Spare`. Default `Steering`. |
| Axle Number | `axle_number` | Int |  | Axle count from the front: 1 for the steer axle, 2 for the next. |
| Description | `description` | Text |  | Extra detail about the position. |
| **Configuration** | | Section | | |
| Is Active | `is_active` | Check |  | Untick to retire the position without deleting it. Default `1`. |
| Sort Order | `sort_order` | Int |  | Order used in lists. Default `0`. |
| Compatible With | `compatible_with` | Text |  | Vehicle types the position applies to. For information only. |
| **Notes** | | Section | | |
| Notes | `notes` | Text Editor |  | Free notes. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes |  |  |  | Yes | Yes |

## See also

- [Vehicle Tyre Configuration](vehicle-tyre-configuration.md)
- [Tyre](tyre.md) and [Tyre Movement](tyre-movement.md)
- [Tyre management workflow](../workflows/tyre-management.md)
