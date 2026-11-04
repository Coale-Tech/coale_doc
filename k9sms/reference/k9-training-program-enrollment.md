---
title: K9 Training Program Enrollment
order: 380
---

Child table of [K9 Training Program](k9-training-program.md): one row per enrolled K9 with handler, status, current week, sessions and progress percentage.

**Module:** K9 Training. **Kind:** child table.

![K9 Training Program Enrollment enrolled k9s](../images/k9-training-program-03-enrolled-k9s.png)

## Naming

Child table. Rows are named automatically by Frappe and are only reachable through the parent document.

Title field: `k9_profile`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **K9 Profile** | `k9_profile` | Link | v |  | -> K9 Profile | List view. |
| **Handler** | `handler` | Link |  |  | -> Employee | List view. |
| **Status** | `enrollment_status` | Select |  | Active | `Active`, `On Hold`, `Completed`, `Withdrawn` | List view. |
| **Current Week** | `current_week` | Int |  | 1 |  | Read-only, list view. |
| **Sessions Completed** | `sessions_completed` | Int |  | 0 |  | Read-only, list view. |
| **Sessions Attended** | `sessions_attended` | Int |  | 0 |  | Read-only, list view. |
| **Progress** | `progress_percentage` | Percent |  | 0 |  | Read-only, list view. |
| **Enrollment Date** | `enrollment_date` | Date |  | Today |  |  |
| **Completion Date** | `completion_date` | Date |  |  |  | Read-only. |
| **Withdrawal Reason** | `withdrawal_reason` | Text |  |  |  | Depends on: `eval:doc.enrollment_status === 'Withdrawn'`. |
| **Notes** | `notes` | Small Text |  |  |  |  |

## Permissions

No permission rows are defined in the DocType JSON (child table: access follows the parent document).

Used as a child table in: [K9 Profile](k9-profile.md), [K9 Training Program](k9-training-program.md).

## Linked DocTypes

- [K9 Profile](k9-profile.md): via `k9_profile`
- `Employee` (stock Frappe/ERPNext DocType): via `handler`

## Behaviour

- No controller logic. Progress is updated by `events.training_program.update_enrollment_progress` when training logs are submitted.

## Related pages

- [K9 Training Program](k9-training-program.md)
- [Reference index](README.md)
