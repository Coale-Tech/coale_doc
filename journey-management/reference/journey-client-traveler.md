---
title: Journey Client Traveler
order: 140
---

Child table of [Journey Plan](./journey-plan.md) (`client_travelers`). Each row links a Contact (the traveller) and, optionally, the Traveler Profile used for risk scoring.

## Screenshots

![Journey Client Traveler grid](../images/journey-client-traveler-01-grid.png)

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Contact | `contact` | Link | Yes | Link to Contact. Shown in list view. |
| Traveler Profile | `traveler_profile` | Link | No | Link to Traveler Profile. Shown in list view. |
| Role in Journey | `role_in_journey` | Data | No | Shown in list view. |

## Naming and document type

Child table (`istable`); rows have no name of their own and no permissions: access follows the parent document. Not submittable. Rows are editable in a grid.

## Permissions

None defined: this is a child table, so access follows the parent document.

## Controller behaviour

No controller logic: the controller class is empty (`pass`); the table is a plain data container.

## Related pages

- [Reference index](./README.md)
- [Journey Plan](./journey-plan.md)
