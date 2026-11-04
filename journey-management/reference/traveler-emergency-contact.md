---
title: Traveler Emergency Contact
order: 250
---

Child table of [Traveler Profile](./traveler-profile.md) (`emergency_contacts`). Each row is a person to contact for the traveller.

## Screenshots

![Traveler Emergency Contact grid](../images/traveler-emergency-contact-01-grid.png)

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Contact Name | `contact_name` | Data | Yes | Shown in list view. |
| Relationship | `relationship` | Data | Yes | Shown in list view. |
| Phone | `phone` | Data | Yes | Shown in list view. |
| Email | `email` | Data | No |  |

## Naming and document type

Child table (`istable`); rows have no name of their own and no permissions: access follows the parent document. Not submittable.

## Permissions

None defined: this is a child table, so access follows the parent document.

## Controller behaviour

No controller logic: the controller class is empty (`pass`); the table is a plain data container.

## Related pages

- [Reference index](./README.md)
