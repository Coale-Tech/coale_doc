---
title: Occurrence Attachment
order: 140
---

**Occurrence Attachment** is the child table of [Occurrence](occurrence.md) (field `attachments`) for evidence: photos, statements and documents.

![Attachments grid on an Occurrence](../images/occurrence-attachment-01-grid.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **File** | `file` | Attach |  | The uploaded file. |
| **Description** | `description` | Small Text |  | What the file shows. |
| **Uploaded By** | `uploaded_by` | Link |  | Employee who added it. Not filled automatically. |
| **Uploaded At** | `uploaded_at` | Datetime |  | Time of upload. Not filled automatically. |

## Naming, type and linked DocTypes

Child table (`istable`). Rows have no name of their own that users see; they are edited inside the parent form. Submittable: no.

Child table (`istable = 1`, editable grid) of [Occurrence](occurrence.md). Links to the stock **Employee**.

## Permissions

The DocType JSON defines no permission rows. A row of this child table is read and written through its parent document, so access follows the parent's permissions.

## Behaviour

No controller and no automation: **Uploaded By** and **Uploaded At** stay empty unless someone fills them. The mobile `report_occurrence` call does not create attachment rows.

## Related pages

- [Occurrence](occurrence.md)
