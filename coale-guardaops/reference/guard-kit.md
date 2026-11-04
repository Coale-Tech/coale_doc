---
title: Guard Kit
order: 150
---

A **Guard Kit** is a template list of the items (uniform, radio, torch and so on) issued to a new guard, with a replacement cycle per item. It is used to pre-fill a [Guard Asset Issue](guard-asset-issue.md) and, when an employee becomes Active, to raise a purchase request.

![Guard Kit form with kit items](../images/guard-kit-01-form.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Kit Name** | `kit_name` | Data | Yes | Name of the kit. The DocType is named from this field, so it must be unique. Unique. |
| **Company** | `company` | Link |  | Company the kit belongs to. The Employee hook uses the kit of the employee's company; a kit with an empty company is the fallback. |
| **Items** | `items` | Table |  | The items in the kit. See [Kit Item](kit-item.md). |

Sections on the form, in order: **Kit Items**.

## Naming, type and linked DocTypes

Named by the value of the `kit_name` field (`autoname = field:kit_name`); that value must therefore be unique. Submittable: no. Track changes: off. Title field: `kit_name`. Default sort: `modified` DESC.

Child table: [Kit Item](kit-item.md) (`items`). Links to the stock **Company**. Referenced by [Guard Asset Issue](guard-asset-issue.md) (`kit`). The grid is editable.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| GuardForce Admin | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| GuardForce Ops Manager | Yes | Yes | Yes |  | Yes |  |  |  |  |
| GuardForce Country Manager | Yes |  |  |  | Yes |  |  |  |  |
| GuardForce Regional Director | Yes |  |  |  | Yes |  |  |  |  |

The DocType is not submittable, so Submit and Cancel do not apply.

## Behaviour

The controller has no logic (`class GuardKit(Document): pass`). The kit is read in two places:
- `Guard Asset Issue.populate_from_kit` copies the kit items into an issue.
- `events.employee.on_update` (an Employee `doc_events` hook) looks for the kit of the employee's company, or else the first kit with no company, and creates a **Material Request** of type `Purchase` for its items. See [Custom fields on stock DocTypes](custom-fields-on-stock-doctypes.md) for the hook, its conditions and the known failure on saving an Active Employee.

## Related pages

- [Kit Item](kit-item.md)
- [Guard Asset Issue](guard-asset-issue.md)
- [Uniform and asset issue](../workflows/uniform-and-asset-issue.md)
- [Custom fields on stock DocTypes](custom-fields-on-stock-doctypes.md)
