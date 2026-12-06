---
title: Fleet Region
order: 60
---

A Fleet Region is a named area, such as a branch territory, that you can attach to routes to group them.

![Fleet Region form](../images/fleet-region-01-form.png)

- DocType: `Fleet Region` (module Fleet Management), standard.
- Naming: `field:region_name`.
- Title field: `region_name`.
- Track changes: yes.
- Linked DocTypes: Company.

![Fleet Region list](../images/fleet-region-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Region Name | `region_name` | Data | Yes | Unique name. The document is named after it. Unique. Shown in list view. |
| Company | `company` | Link |  | Optional. Links to Company. |
| Description | `description` | Small Text |  |  |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes |  |  |  | Yes | Yes |

## Behaviour

The Fleet Region has no validation or automatic action. It is a label: the **Fleet Region** field on a [Route](route.md) and the **Operating Region** field on a Vehicle ([custom fields](custom-fields.md#vehicle-fields)) link to it.

## See also

- [Route](route.md)
- [Routes and locations](../workflows/routes-and-locations.md)
