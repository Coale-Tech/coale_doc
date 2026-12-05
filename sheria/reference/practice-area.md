---
title: Practice Area
order: 100
---

A **Practice Area** is a field of law the firm works in (installation creates ten). It is set on a [Legal Case](legal-case.md), a Lead or Opportunity, and a [Legal Document Template](legal-document-template.md), it is listed on the Employee's practice-area table, and it is a filter on the [Case Status Report](../reports/case-status-report.md). The *Cases by Practice Area* chart groups by it.

![Practice Area form](../images/practice-area-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Practice Area Name | `practice_area_name` | Data | Yes | Unique. |
| Description | `description` | Small Text |  |  |

## Naming and type

- DocType: `Practice Area` (module Legal Practice), standard.
- Naming: `field:practice_area_name`.
- Linked DocTypes: none.
- Track changes: yes.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes |  |  |  |  |
