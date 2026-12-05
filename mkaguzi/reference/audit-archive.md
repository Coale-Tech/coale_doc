---
title: Audit Archive
order: 190
---

Audit Archive keeps a permanent snapshot of an audit record at the moment it is deleted, so deleted evidence stays recoverable. Records are written by the system, not by users, and cannot be edited or deleted afterwards. Auditors and managers can read them to see what was removed and by whom.

**Module:** Audit. **Kind:** standard.

![Audit Archive list view with a sample record](../images/audit-archive-01-list.png)

## Naming

Naming rule `default`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Original DocType** | `original_doctype` | Data | v |  |  | DocType of the deleted record. |
| **Original Document Name** | `original_name` | Data | v |  |  | Document name of the deleted record. |
| **Archived Data** | `archived_data` | Code | v |  |  | JSON dump of the deleted document, including child rows. |
| **Archived By** | `archived_by` | Link | v |  | -> `User` | User who performed the deletion. |
| **Archived On** | `archived_on` | Datetime | v |  |  | Date and time of the deletion. |
| **Archive Reason** | `archive_reason` | Text |  |  |  | Always Deleted when written by the system. |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| Chief Audit Executive | v | v | v | v | v | v | v |
| Audit Manager | v | v | v |  | v | v | v |
| Auditor | v | v | v |  | v | v | v |
| Quality Reviewer | v | v |  |  | v | v | v |
| Audit Reviewer | v |  |  |  | v | v | v |
| Audit Committee Member | v |  |  |  | v |  | v |
| System Manager | v | v | v | v | v | v | v |

## Linked DocTypes

- `User` (stock Frappe/ERPNext DocType): via `archived_by`

## Behaviour

- A snapshot is written when an Audit Finding, Audit Report, Audit Engagement, Working Paper or Corrective Action Plan is deleted: Original DocType, Original Document Name, the full document as JSON in Archived Data, the deleting user in Archived By, the time in Archived On, and Archive Reason `Deleted`.
- Saving an existing archive record raises `Audit Archive records cannot be edited.`
- Deleting an archive record raises `Audit Archive records cannot be deleted.`
- Audit Archive is not submittable.

## Related pages

- [Reference index](README.md)
