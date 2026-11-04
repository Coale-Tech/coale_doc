---
title: Guard Team Member
order: 90
---

**Guard Team Member** is the child table of [Guard Team](guard-team.md) (field `members`): one row per guard, with a team-lead flag and an optional effective date range.

![Members grid on a Guard Team](../images/guard-team-member-01-members-grid.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Employee** | `employee` | Link | Yes | The guard. |
| **Employee Name** | `employee_name` | Data |  | Employee name shown in the grid. Read-only. Fetched from `employee.employee_name`. |
| **GW Number** | `gw_number` | Data |  | Badge number shown in the grid. Read-only. Fetched from `employee.gw_number`. |
| **Team Lead** | `is_team_lead` | Check |  | Marks the team lead. The team dashboard sorts leads first. Default: unchecked. |
| **Effective From** | `effective_from` | Date |  | Membership starts on this date. Used by the roster team lookup (empty means no lower limit). |
| **Effective To** | `effective_to` | Date |  | Membership ends on this date. Rows with a past date are skipped by the double-booking check; the roster lookup treats it as the last day (empty means open-ended). |

## Naming, type and linked DocTypes

Child table (`istable`). Rows have no name of their own that users see; they are edited inside the parent form. Submittable: no.

Child table (`istable = 1`) of [Guard Team](guard-team.md).

## Permissions

The DocType JSON defines no permission rows. A row of this child table is read and written through its parent document, so access follows the parent's permissions.

## Behaviour

No controller logic. The parent validates conflicts and the roster reads the effective dates (see [Guard Team](guard-team.md) and [Roster Schedule](roster-schedule.md)). `get_team_dashboard` joins these rows with deployments to show `is_team_lead` next to each guard.

## Related pages

- [Guard Team](guard-team.md)
- [Roster Schedule](roster-schedule.md)
