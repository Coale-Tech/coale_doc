---
title: Accommodation
order: 10
---

Child table of [Journey Plan](./journey-plan.md) (`accommodation_details`). Each row is one stay. The `provider` text is matched against Approved Vendor names by the Vendor Performance report.

## Screenshots

![Accommodation grid](../images/accommodation-01-grid.png)

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Destination | `destination` | Data | Yes | Shown in list view. |
| Provider | `provider` | Data | No | Shown in list view. |
| Address | `address` | Small Text | No |  |
| Check-in Date | `check_in_date` | Date | No | Shown in list view. |
| Check-out Date | `check_out_date` | Date | No | Shown in list view. |
| Booking Reference | `booking_reference` | Data | No |  |

## Naming and document type

Child table (`istable`); rows have no name of their own and no permissions: access follows the parent document. Not submittable. Rows are editable in a grid.

## Permissions

None defined: this is a child table, so access follows the parent document.

## Controller behaviour

No controller logic: the controller class is empty (`pass`); the table is a plain data container.

## Related pages

- [Reference index](./README.md)
- [Journey Plan](./journey-plan.md)
