---
title: Court
order: 60
---

A **Court** is a place where hearings are held. Pick it on the [Legal Case](legal-case.md) and the [Case Hearing](case-hearing.md). Installation creates six courts; add your own as needed. The e-filing import also creates a Court for any station it has not seen before.

![Court form](../images/court-01-form.png)

Each court belongs to a [Court Type](court-type.md).

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Court Name | `court_name` | Data | Yes | Unique. |
| Court Type | `court_type` | Link |  | Links to `Court Type`. |
| Court Location | `court_location` | Data |  |  |
| Jurisdiction | `jurisdiction` | Data |  |  |
| Court Description | `court_description` | Small Text |  |  |
| Phone | `phone` | Data |  | Format: Phone. |
| Email | `email` | Data |  | Format: Email. |
| Website | `website` | Data |  |  |
| Physical Address | `physical_address` | Small Text |  |  |

## Naming and type

- DocType: `Court` (module Legal Practice), standard.
- Naming: `field:court_name`.
- Linked DocTypes: `Court Type`.
- Track changes: yes.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes |  |  |  |  |
