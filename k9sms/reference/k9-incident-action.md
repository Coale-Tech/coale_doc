---
title: K9 Incident Action
order: 100
---

Child table of [K9 Incident Report](k9-incident-report.md): follow-up actions with owner, due date and status.

**Module:** K9 Operations. **Kind:** child table.

![K9 Incident Action actions](../images/k9-incident-report-06-actions.png)

## Naming

Child table. Rows are named automatically by Frappe and are only reachable through the parent document.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Action** | `action_description` | Data | v |  |  | List view. |
| **Assigned To** | `assigned_to` | Link |  |  | -> User | List view. |
| **Due Date** | `due_date` | Date |  |  |  | List view. |
| **Status** | `status` | Select |  | Pending | `Pending`, `In Progress`, `Completed` | List view. |
| **Completed On** | `completion_date` | Date |  |  |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |

Used as a child table in: [K9 Incident Report](k9-incident-report.md).

## Linked DocTypes

- `User` (stock Frappe/ERPNext DocType): via `assigned_to`

## Behaviour

- No controller logic. The report's form script reacts to the `status` field of a row.

## Related pages

- [K9 Incident Report](k9-incident-report.md)
- [Reference index](README.md)
