---
title: Response Team Member
order: 190
---

Child table of [Incident Report](./incident-report.md) (`response_team`). Each row names an Employee who responded and the role they played.

## Screenshots

![Response Team Member grid](../images/response-team-member-01-grid.png)

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Employee | `employee` | Link | Yes | Link to Employee. Shown in list view. |
| Employee Name | `employee_name` | Data | No | Fetched from `employee.employee_name`. Shown in list view. |
| Role in Response | `role_in_response` | Data | No | Shown in list view. |

## Naming and document type

Child table (`istable`); rows have no name of their own and no permissions: access follows the parent document. Not submittable.

## Permissions

None defined: this is a child table, so access follows the parent document.

## Controller behaviour

No controller logic: the controller class is empty (`pass`); the table is a plain data container.

## Related pages

- [Reference index](./README.md)
