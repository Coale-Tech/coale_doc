---
title: Standby Guard
order: 110
---

**Standby Guard** is the child table of [Standby Pool](standby-pool.md) (field `guards`): one row per on-call guard, with the current availability and, once used, the deployment the guard filled.

![Guards grid on a Standby Pool](../images/standby-guard-01-guards-grid.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Employee** | `employee` | Link | Yes | The standby guard. |
| **Employee Name** | `employee_name` | Data |  | Name for display. Read-only. Fetched from `employee.employee_name`. |
| **GW Number** | `gw_number` | Data |  | Badge number for display. Read-only. Fetched from `employee.gw_number`. |
| **Rank** | `guard_rank` | Data |  | Rank for display. Read-only. Fetched from `employee.guard_rank`. |
| **Status** | `status` | Select |  | `Available` guards can be assigned; assignment sets `Deployed`. `Off-Duty` is set by hand. Options: `Available`, `Deployed`, `Off-Duty`. Default `Available`. |
| **Skills** | `skills` | Small Text |  | Free-text skills of the guard (for example armed, first aid). |
| **Deployed To** | `deployed_to` | Link |  | Deployment the guard was assigned to. Set by `StandbyPool.assign_guard`. |

## Naming, type and linked DocTypes

Child table (`istable`). Rows have no name of their own that users see; they are edited inside the parent form. Submittable: no.

Child table (`istable = 1`, editable grid) of [Standby Pool](standby-pool.md). Links to the stock **Employee** and to [Guard Deployment](guard-deployment.md).

## Permissions

The DocType JSON defines no permission rows. A row of this child table is read and written through its parent document, so access follows the parent's permissions.

## Behaviour

No controller of its own. `StandbyPool.assign_guard` checks `status == "Available"` and then writes `Deployed` and `deployed_to`. The row is never reset to `Available` automatically, for example when the deployment is later cancelled or the replacement is rejected; do it by hand.

## Related pages

- [Standby Pool](standby-pool.md)
- [Guard Deployment](guard-deployment.md)
- [Standby and replacement](../workflows/standby-and-replacement.md)
