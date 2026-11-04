---
title: Roster Line
order: 50
---

**Roster Line** is the child table of [Roster Schedule](roster-schedule.md) (field `roster_lines`). One row assigns one employee to one post on a set of weekdays, optionally within an effective date range.

![Roster lines grid with weekday check boxes](../images/roster-line-01-lines-grid.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Guard Post** | `guard_post` | Data | Yes | Post name as free text (it is a Data field, not a link). It is copied to `guard_post` on the generated deployment, so it must match the **Post Name** in the site's [Guard Post](guard-post.md) rows. |
| **Employee** | `employee` | Link | Yes | Guard assigned to the post. Becomes both `employee` and `planned_employee` on the generated deployment. |
| **Employee Name** | `employee_name` | Data |  | Read-only. Fetched from `employee.employee_name`. |
| **Shift Type** | `shift_type` | Link |  | Shift for the line. Copied to the deployment; contracted hours and the no-show check depend on it. |
| **Guard Team** | `guard_team` | Link |  | Optional team. If empty, `generate_deployments` looks for the employee's active team at the site. |
| **Mon** | `monday` | Check |  | Generate a deployment on Mondays. Default: unchecked. |
| **Tue** | `tuesday` | Check |  | Generate a deployment on Tuesdays. Default: unchecked. |
| **Wed** | `wednesday` | Check |  | Generate a deployment on Wednesdays. Default: unchecked. |
| **Thu** | `thursday` | Check |  | Generate a deployment on Thursdays. Default: unchecked. |
| **Fri** | `friday` | Check |  | Generate a deployment on Fridays. Default: unchecked. |
| **Sat** | `saturday` | Check |  | Generate a deployment on Saturdays. Default: unchecked. |
| **Sun** | `sunday` | Check |  | Generate a deployment on Sundays. Default: unchecked. |
| **Effective From** | `effective_from` | Date |  | Lines with this date after the day being generated are skipped. |
| **Effective To** | `effective_to` | Date |  | Lines with this date before the day being generated are skipped. |

## Naming, type and linked DocTypes

Child table (`istable`). Rows have no name of their own that users see; they are edited inside the parent form. Submittable: no.

Child table (`istable = 1`) of [Roster Schedule](roster-schedule.md). Links to [Guard Team](guard-team.md) and the stock **Employee** and **Shift Type**.

## Permissions

The DocType JSON defines no permission rows. A row of this child table is read and written through its parent document, so access follows the parent's permissions.

## Behaviour

No controller of its own; the parent reads the rows:
- `validate_no_duplicate_assignments` raises `Employee {0} is assigned to multiple posts on {1} for shift {2}` for a repeated employee, weekday and shift type.
- `generate_deployments` honours the weekday boxes and the effective dates (see [Roster Schedule](roster-schedule.md)).
- Only the weekday columns, post, employee and name are visible in the grid; open the row editor for shift, team and dates.

## Related pages

- [Roster Schedule](roster-schedule.md)
- [Guard Deployment](guard-deployment.md)
- [Guard Team](guard-team.md)
- [Guard Post](guard-post.md)
