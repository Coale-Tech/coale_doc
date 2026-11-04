---
title: Occurrence Action Item
order: 130
---

**Occurrence Action Item** is the child table of [Occurrence](occurrence.md) (field `action_items`): a follow-up task with an owner and a due date.

![Action items grid on an Occurrence](../images/occurrence-action-item-01-grid.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Description** | `description` | Small Text | Yes | What must be done. |
| **Assigned To** | `assigned_to` | Link | Yes | Employee responsible. |
| **Assigned To Name** | `assigned_to_name` | Data |  | Name for display. Read-only. Fetched from `assigned_to.employee_name`. |
| **Due Date** | `due_date` | Date | Yes | Date the task is due. Tasks still `Pending` or `In Progress` after this date are flagged `Overdue` by the daily job. |
| **Status** | `status` | Select |  | `Pending`, `In Progress`, `Completed`, `Overdue`. Options: `Pending`, `In Progress`, `Completed`, `Overdue`. Default `Pending`. |
| **Completed Date** | `completed_date` | Date |  | Date the task was finished; set by hand. |
| **Notes** | `notes` | Small Text |  | Free-text notes. |

## Naming, type and linked DocTypes

Child table (`istable`). Rows have no name of their own that users see; they are edited inside the parent form. Submittable: no.

Child table (`istable = 1`, editable grid) of [Occurrence](occurrence.md). Links to the stock **Employee**.

## Permissions

The DocType JSON defines no permission rows. A row of this child table is read and written through its parent document, so access follows the parent's permissions.

## Behaviour

No controller. `tasks.flag_overdue_action_items` (daily) runs an SQL update over all action items with status `Pending` or `In Progress` and a **Due Date** before today and sets them to `Overdue` through `frappe.db.set_value`, which does not modify the parent occurrence. Nothing sets `Completed` or **Completed Date** automatically and no notification is sent.

## Related pages

- [Occurrence](occurrence.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
