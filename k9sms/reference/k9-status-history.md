---
title: K9 Status History
order: 300
---

Child table of [K9 Profile](k9-profile.md): one row per status change (from, to, date, user, reason, context). Written by the profile controller; the client script makes all fields read-only.

**Module:** K9 Management. **Kind:** child table.

## Naming

Child table. Rows are named automatically by Frappe and are only reachable through the parent document.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **From Status** | `from_status` | Data | v |  |  | Read-only, list view. |
| **To Status** | `to_status` | Data | v |  |  | Read-only, list view. |
| **Changed By** | `changed_by` | Link | v |  | -> User | Read-only, list view. |
| **Changed On** | `changed_on` | Datetime | v |  |  | Read-only, list view. |
| **Reason** | `reason` | Text |  |  |  | List view. |
| **Context/Additional Info** | `context_info` | Small Text |  |  |  | Additional context about the status change |
| **IP Address** | `ip_address` | Data |  |  |  | Read-only. |
| **User Role** | `user_role` | Data |  |  |  | Primary role of user at time of change Read-only. |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |
| K9 System Manager | v |  |  |  |  |  |  |
| K9 Unit Commander | v |  |  |  |  |  |  |
| K9 Handler | v |  |  |  |  |  |  |
| K9 Auditor | v |  |  |  |  |  |  |

Used as a child table in: [K9 Profile](k9-profile.md).

## Linked DocTypes

- `User` (stock Frappe/ERPNext DocType): via `changed_by`

## Behaviour

- `on_doctype_update()` adds a database index on (`changed_on`, `parent`).

## Related pages

- [K9 Profile](k9-profile.md)
- [Reference index](README.md)
