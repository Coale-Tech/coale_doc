---
title: Affected Team Member
order: 20
---

Child table of [Incident Report](./incident-report.md) (`affected_team_members`). Each row names an Employee affected by the incident and the injury status.

## Screenshots

![Affected Team Member grid](../images/affected-team-member-01-grid.png)

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Employee | `employee` | Link | Yes | Link to Employee. Shown in list view. |
| Employee Name | `employee_name` | Data | No | Fetched from `employee.employee_name`. Read-only (set by the system). Shown in list view. |
| Injury Status | `injury_status` | Select | No | Options: Uninjured, Minor, Serious, Critical; the first (empty) option is blank. Shown in list view. |
| Medical Attention Required | `medical_attention_required` | Check | No | Shown in list view. |

## Naming and document type

Child table (`istable`); rows have no name of their own and no permissions: access follows the parent document. Not submittable. Rows are editable in a grid.

## Permissions

None defined: this is a child table, so access follows the parent document.

## Controller behaviour

No controller logic: the controller class is empty (`pass`); the table is a plain data container.

## Related pages

- [Reference index](./README.md)
