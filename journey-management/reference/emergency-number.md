---
title: Emergency Number
order: 100
---

Child table of [Destination Risk Profile](./destination-risk-profile.md) (`emergency_numbers`). Each row is one local emergency service and its number. The traveller portal lists these on its Emergency screen.

## Screenshots

![Emergency Number grid](../images/emergency-number-01-grid.png)

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Service | `service` | Select | Yes | Options: Police, Ambulance, Fire, Embassy, Other. Shown in list view. |
| Number | `number` | Data | Yes | Shown in list view. |
| Notes | `notes` | Small Text | No |  |

## Naming and document type

Child table (`istable`); rows have no name of their own and no permissions: access follows the parent document. Not submittable.

## Permissions

None defined: this is a child table, so access follows the parent document.

## Controller behaviour

No controller logic: the controller class is empty (`pass`); the table is a plain data container.

## Related pages

- [Reference index](./README.md)
