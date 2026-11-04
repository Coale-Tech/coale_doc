---
title: Treatment Action
order: 280
---

Child table of [Risk Treatment Plan](./risk-treatment-plan.md) (`treatment_actions`). Each row is one action with a responsible user, a deadline and a status.

## Screenshots

![Treatment Action grid](../images/treatment-action-01-grid.png)

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Action | `action` | Small Text | Yes | Shown in list view. |
| Responsible Person | `responsible_person` | Link | No | Link to User. Shown in list view. |
| Deadline | `deadline` | Date | No | Shown in list view. |
| Status | `status` | Select | No | Options: Pending, In Progress, Completed. Default: `Pending`. Shown in list view. |

## Naming and document type

Child table (`istable`); rows have no name of their own and no permissions: access follows the parent document. Not submittable. Rows are editable in a grid.

## Permissions

None defined: this is a child table, so access follows the parent document.

## Controller behaviour

No controller logic: the controller class is empty (`pass`); the table is a plain data container.

## Related pages

- [Reference index](./README.md)
