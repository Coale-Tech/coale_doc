---
title: Web app support records
order: 260
---

The Sheria web app at `/sheria` stores a few of its own settings as records. They are created when someone saves a view, a dashboard or a layout in the web app, and you normally never edit them by hand. They are listed here so administrators know what they are, and can clear a broken layout by deleting the record.

| DocType | Created when | Naming |
|---|---|---|
| Sheria View Settings | A user saves, pins or publishes a list, group-by or kanban view. | Auto-increment |
| Sheria Dashboard | A user saves a dashboard layout; it can be private to one user. | The dashboard title |
| Sheria Fields Layout | An administrator customises the side panel or quick-entry form of a DocType. | `<DocType>-<type>` |
| Sheria Note | A user adds a note to a case or other record in the web app. | Auto-increment |
| Sheria Task | A user adds a task in the web app. | Auto-increment |

For the web app itself see [Frontend access](../getting-started/frontend-access.md).

## Sheria View Settings

Stores one saved view. `type` is `list`, `group_by` or `kanban`; `filters`, `order_by`, `columns`, `rows` and the kanban fields hold JSON written by the web app. Only System Manager and Legal Admin can read the records directly.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Label | `label` | Data |  |  |
| Icon | `icon` | Data |  |  |
| User | `user` | Link |  | Links to `User`. |
| Is Default | `is_default` | Check |  | Default: `0`. |
| Pinned | `pinned` | Check |  | Default: `0`. |
| Public | `public` | Check |  | Default: `0`. |
| Reference DocType | `reference_doctype` | Link |  | Links to `DocType`. |
| Type | `type` | Select |  | Options: `list`, `group_by`, `kanban`. Default: `list`. |
| Route Name | `route_name` | Data |  |  |
| Filters | `filters` | Code |  |  |
| Order By | `order_by` | Code |  |  |
| Load Default Columns | `load_default_columns` | Check |  | Default: `0`. |
| Columns | `columns` | Code |  |  |
| Rows | `rows` | Code |  |  |
| Group By Field | `group_by_field` | Data |  |  |
| Column Field | `column_field` | Data |  |  |
| Title Field | `title_field` | Data |  |  |
| Kanban Columns | `kanban_columns` | Code |  |  |
| Kanban Fields | `kanban_fields` | Code |  |  |

## Sheria Dashboard

Layout JSON for a dashboard. A private dashboard is shown only to its **User**. Lawyers can read dashboards but not change them.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Name | `title` | Data |  | Unique. |
| Private | `private` | Check |  | Default: `0`. |
| User | `user` | Link |  | Links to `User`. Shown when `private`. Required when `private`. |
| Layout | `layout` | Code |  | Default: `[]`. |

## Sheria Fields Layout

Layout JSON for the **Side Panel** or **Quick Entry** form of one DocType. Lawyers can read layouts but not change them.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Document Type | `dt` | Link | Yes | Links to `DocType`. |
| Type | `type` | Select | Yes | Options: `Side Panel`, `Quick Entry`. Default: `Side Panel`. |
| Layout | `layout` | Code |  |  |

## Sheria Note

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Title | `title` | Data | Yes |  |
| Content | `content` | Text Editor |  |  |
| Reference Document Type | `reference_doctype` | Link |  | Links to `DocType`. Default: `Legal Case`. |
| Reference Doc | `reference_docname` | Dynamic Link |  | Dynamic link; the DocType comes from `reference_doctype`. |

## Sheria Task

Lawyers can create and edit their own notes and tasks as well as read them.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Title | `title` | Data | Yes |  |
| Priority | `priority` | Select |  | Options: `Low`, `Medium`, `High`. |
| Start Date | `start_date` | Date |  |  |
| Reference Document Type | `reference_doctype` | Link |  | Links to `DocType`. |
| Reference Doc | `reference_docname` | Dynamic Link |  | Dynamic link; the DocType comes from `reference_doctype`. |
| Assigned To | `assigned_to` | Link |  | Links to `User`. |
| Status | `status` | Select |  | Options: `Backlog`, `Todo`, `In Progress`, `Done`, `Canceled`. Default: `Backlog`. |
| Due Date | `due_date` | Datetime |  |  |
| Description | `description` | Text Editor |  |  |
