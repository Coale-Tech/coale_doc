---
title: Briefing Assignment
order: 60
---

A **Briefing Assignment** gives one Traveler Briefing to one Contact for one Journey Plan and records when it was acknowledged. The Compliance Dashboard's briefing acknowledgement rate is calculated from these records.

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Journey Plan | `journey_plan` | Link | Yes | Link to Journey Plan. Shown in list view. |
| Traveler Briefing | `traveler_briefing` | Link | Yes | Link to Traveler Briefing. Shown in list view. |
| Assigned To | `assigned_to` | Link | No | Link to Contact. Shown in list view. |
| Acknowledged | `acknowledged` | Check | No |  |
| Acknowledged On | `acknowledged_on` | Datetime | No | Read-only (set by the system). |

## Naming and document type

Naming series `JG-BA-.YYYY.-.#####`. Not submittable.

## Permissions

| Role | Permlevel | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Share | Email |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | 0 | Yes | Yes | Yes | Yes | - | - | - | Yes | Yes | Yes | - | - |
| TRM Manager | 0 | Yes | Yes | Yes | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey Security Officer | 0 | Yes | Yes | - | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey Manager | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |

Roles and what they are used for are explained in [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- **Acknowledgement time.** `validate` sets `acknowledged_on` to the current time when `acknowledged` is ticked and the time is empty.
- The traveller portal acknowledges a briefing by setting a `status` value on this DocType; that field does not exist (see [Known issues](../administration/troubleshooting.md#known-issues-verified-on-the-sandbox)).

## Related pages

- [Reference index](./README.md)
- [Briefings](../workflows/briefings.md)
- [Command Center and Compliance Dashboard](../workflows/command-center-and-compliance-dashboard.md)
