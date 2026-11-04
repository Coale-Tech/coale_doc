---
title: Journey Team Member
order: 170
---

Child table of [Journey Plan](./journey-plan.md) (`security_team`). Each row assigns an Employee from your own security team to the journey. The Employee link also decides whether that user may see tracking data in the API.

## Screenshots

![Journey Team Member grid](../images/journey-team-member-01-grid.png)

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Employee | `employee` | Link | Yes | Link to Employee. Shown in list view. |
| Employee Name | `employee_name` | Data | No | Fetched from `employee.employee_name`. Read-only (set by the system). Shown in list view. |
| Team Role | `team_role` | Select | Yes | Options: Team Lead, Security Officer, Medic, Driver, Other. Shown in list view. |

## Naming and document type

Child table (`istable`); rows have no name of their own and no permissions: access follows the parent document. Not submittable. Rows are editable in a grid.

## Permissions

None defined: this is a child table, so access follows the parent document.

## Controller behaviour

No controller logic: the controller class is empty (`pass`); the table is a plain data container.

## Related pages

- [Reference index](./README.md)
- [Journey Plan](./journey-plan.md)
