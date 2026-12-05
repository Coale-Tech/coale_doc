---
title: Legal Opinion Version
order: 30
---

A Legal Opinion Version is a saved copy of an opinion's text. It is created automatically when the opinion's content changes, or manually from the Sheria web app or API. Versions are a record: the web app shows them read-only.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Legal Opinion | `parent_opinion` | Link | Yes | The [Legal Opinion](legal-opinion.md) this copy belongs to. Required. |
| Version Number | `version_number` | Int | Yes | The opinion's version number when the copy was taken. Required. |
| Amendment Summary | `amendment_summary` | Text |  | Why the copy was taken. Automatic copies say `Auto-snapshot before save (content changed)`. |
| Created By | `created_by` | Link |  | User who saved the opinion. Read-only. |
| Created On | `version_created_on` | Datetime |  | When the copy was taken. Read-only. |
| Content Snapshot | `content_snapshot` | Long Text |  | The opinion text held in this version. Read-only. |

## Naming and type

- DocType: `Legal Opinion Version` (module Legal Advisory).
- Naming: series `OPNV-.YYYY.-.#####`.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes |  |  |  |

## Controller behaviour

- **Before insert:** `version_created_on` is set to now and `created_by` to the current user.
- The Sheria web app lists the DocType as read-only: create, edit and delete are refused with `DocType {0} is read-only via the Sheria SPA`.
- Because the automatic copy holds the text from before the change and carries the new version number, the text of version N is what the opinion said just before it moved to version N.

## Related pages

- [Legal Opinion](legal-opinion.md)
- [Legal advisory](../workflows/legal-advisory.md)
