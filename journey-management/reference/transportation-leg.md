---
title: Transportation Leg
order: 220
---

Child table of [Journey Plan](./journey-plan.md) (`transportation_details`). Each row is one leg of the trip (from, to, mode and booking details).

## Screenshots

![Transportation Leg grid](../images/transportation-leg-01-grid.png)

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| From | `from_location` | Data | Yes | Shown in list view. |
| To | `to_location` | Data | Yes | Shown in list view. |
| Mode | `mode` | Select | Yes | Options: Air, Road, Rail, Sea, Other. Shown in list view. |
| Carrier | `carrier` | Data | No |  |
| Booking Reference | `booking_reference` | Data | No |  |
| Departure | `departure_datetime` | Datetime | No |  |
| Arrival | `arrival_datetime` | Datetime | No |  |

## Naming and document type

Child table (`istable`); rows have no name of their own and no permissions: access follows the parent document. Not submittable. Rows are editable in a grid.

## Permissions

None defined: this is a child table, so access follows the parent document.

## Controller behaviour

No controller logic: the controller class is empty (`pass`); the table is a plain data container.

## Related pages

- [Reference index](./README.md)
- [Journey Plan](./journey-plan.md)
