---
title: Case Type
order: 80
---

A **Case Type** classifies a [Legal Case](legal-case.md) (for example an originating summons or an arbitration). Installation creates ten case types. Add types that match the way your firm files matters; the e-filing import creates a Case Type for any portal case type it has not met before. The *Cases by Case Type* chart on the workspace groups by it.

![Case Type form](../images/case-type-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Case Type | `case_type` | Data | Yes | Unique. |
| Description | `description` | Small Text |  |  |

## Naming and type

- DocType: `Case Type` (module Legal Practice), standard.
- Naming: `field:case_type`.
- Linked DocTypes: none.
- Track changes: yes.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes |  |  |  |  |
