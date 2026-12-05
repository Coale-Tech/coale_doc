---
title: Service Category
order: 210
---

A **Service Category** groups [Legal Services](legal-service.md). Categories can be nested with *Parent Category* and ordered with *Sort Order*.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Category Name | `category_name` | Data | Yes | Unique. |
| Description | `description` | Small Text |  |  |
| Parent Category | `parent_category` | Link |  | Links to `Service Category`. |
| Is Active | `is_active` | Check |  | Default: `1`. |
| Sort Order | `sort_order` | Int |  |  |

## Naming and type

- DocType: `Service Category` (module Client Services), standard.
- Naming: `field:category_name`.
- Linked DocTypes: `Service Category`.
- Track changes: yes.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes |  |  |  |  |
