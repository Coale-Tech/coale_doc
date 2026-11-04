---
title: Journey Destination
order: 150
---

Child table of [Journey Plan](./journey-plan.md) (`destinations`). Each row is one stop: a country, optionally a city, the arrival and departure dates, and an optional link to a Destination Risk Profile that provides the risk score.

## Screenshots

![Journey Destination grid](../images/journey-destination-01-grid.png)

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Destination Risk Profile | `destination_risk_profile` | Link | No | Provides the destination score. Without it the destination contributes nothing and the plan falls back to 50.0 when no row has a profile. Link to Destination Risk Profile. |
| Country | `country` | Link | Yes | Link to Country. Shown in list view. |
| City | `city` | Data | No | Shown in list view. |
| Arrival Date | `arrival_date` | Date | Yes | Shown in list view. |
| Departure Date | `departure_date` | Date | Yes | Shown in list view. |
| Purpose | `purpose` | Data | No |  |

## Naming and document type

Child table (`istable`); rows have no name of their own and no permissions: access follows the parent document. Not submittable. Rows are editable in a grid.

## Permissions

None defined: this is a child table, so access follows the parent document.

## Controller behaviour

No controller logic: the controller class is empty (`pass`); the table is a plain data container.

## Related pages

- [Reference index](./README.md)
- [Journey Plan](./journey-plan.md)
