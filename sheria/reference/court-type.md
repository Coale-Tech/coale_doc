---
title: Court Type
order: 90
---

A **Court Type** groups courts by level, for example Magistrate Court, High Court, Court of Appeal and Supreme Court (the four installed). Each [Court](court.md) is linked to one.

![Court Type form](../images/court-type-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Court Type | `court_type` | Data | Yes | Unique. |
| Description | `description` | Small Text |  |  |

## Naming and type

- DocType: `Court Type` (module Legal Practice), standard.
- Naming: `field:court_type`.
- Linked DocTypes: none.
- Track changes: yes.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes |  |  |  |  |
