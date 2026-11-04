---
title: Corrective Action Item
order: 70
---

Child table of [Incident Report](./incident-report.md) (`corrective_actions`). Each row is one follow-up action. Completing a journey adds a `Review incident:` row automatically to every submitted incident of that journey.

## Screenshots

![Corrective Action Item grid](../images/corrective-action-item-01-grid.png)

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Action Description | `action_description` | Data | Yes | Shown in list view. |
| Assigned To | `assigned_to` | Link | No | Link to User. Shown in list view. |
| Due Date | `due_date` | Date | No | Shown in list view. |
| Status | `status` | Select | No | Options: Open, In Progress, Completed, Cancelled; the first (empty) option is blank. Default: `Open`. Shown in list view. |

## Naming and document type

Child table (`istable`); rows have no name of their own and no permissions: access follows the parent document. Not submittable. Rows are editable in a grid.

## Permissions

None defined: this is a child table, so access follows the parent document.

## Controller behaviour

No controller logic: the controller class is empty (`pass`); the table is a plain data container.

## Related pages

- [Reference index](./README.md)
