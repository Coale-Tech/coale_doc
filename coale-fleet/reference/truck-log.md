---
title: Truck Log
order: 255
---

A Truck Log is a one-line status entry for a vehicle on a date: Idle, Under Maintenance, On Trip or Disabled. It is a manual log that no other part of Coale Fleet reads or writes.

![Truck Log form with vehicle, status and date](../images/truck-log-01-form.png)

- DocType: `Truck Log` (module Fleet Maintainance), standard.
- Naming: `autoincrement`.
- Track changes: yes.
- Linked DocTypes: Vehicle, Trips.

## Behaviour

- **Truck** links to a Vehicle, **Status** is one of Idle, Under Maintenance, On Trip and Disabled, and **Date** defaults to today.
- Logs are numbered 1, 2, 3 in order of creation.
- **Current Trip** points at a DocType called `Trips`. The Coale Fleet trip record is named `Trip`, so choose the trip by typing its name only if your site has a `Trips` DocType.
- Vehicle availability is not changed by a Truck Log. Work orders and trips update the vehicle's status; see [Fleet Work Order](fleet-work-order.md).

![Truck Log list](../images/truck-log-02-list.png)

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Truck | `truck` | Link | Yes | Links to Vehicle. Shown in list view. |
| Vehicle Status | `vehicle_status` | Select | Yes | Options: `Idle`, `Under Maintenance`, `On Trip`, `Disabled`. Shown in list view. |
| Date | `date` | Date | Yes | Default `Today`. Read-only. |
| Current Trip | `current_trip` | Link |  | Links to Trips. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes |  |  |  |  | Yes |

## See also

- [Fleet Work Order](fleet-work-order.md)
- [Truck and Trailer Inspection](truck-and-trailer-inspection.md)
