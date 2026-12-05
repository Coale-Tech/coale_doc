---
title: Housekeeping Zone
order: 170
---

A Housekeeping Zone groups the floors that one housekeeper (and one supervisor) is responsible for. When a [Housekeeping Task](housekeeping-task.md) is saved for a room or a [Public Area](public-area.md), Hoteli looks up the active zone that covers the floor, stores it on the task and, for most task types, assigns the task to the zone's `assigned_housekeeper`. Zones are set up once by a Hotel Manager; see [Housekeeping](../workflows/housekeeping.md) for the full procedure and how the assignment is used day to day.

![The Housekeeping Zone list filtered to the sample zone](../images/housekeeping-zone-01-list.png)

![The Housekeeping Zone form for the sample zone, with one floor and the coverage counts](../images/housekeeping-zone-02-form.png)

The form shows connections to **Housekeeping Task** and **Public Area** at the top with the number of linked documents.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Zone Information** *(section break)* | | | | |
| Zone Name | `zone_name` | Data | Yes | Unique. |
| Zone Code | `zone_code` | Data | No | Short code for the zone (e.g., Z1, NORTH-WING). |
| Assigned Housekeeper | `assigned_housekeeper` | Link | No | Primary housekeeper responsible for this zone. Link to **User**. |
| Backup Housekeeper | `backup_housekeeper` | Link | No | Backup housekeeper when primary is unavailable. Link to **User**. |
| Supervisor | `supervisor` | Link | No | Supervisor who approves / verifies completed tasks in this zone. Link to **User**. |
| Is Active | `is_active` | Check | No | Default `1`. |
| **Assigned Floors** *(section break)* | | | | |
| Floors | `floors` | Table | No | Floors covered by this zone. Rows of **Housekeeping Zone Floor**. |
| **Coverage Statistics** *(section break)* | | | | |
| Total Rooms | `total_rooms` | Int | No | Auto-calculated from assigned floors. Read-only. |
| Total Public Areas | `total_public_areas` | Int | No | Auto-calculated from assigned public areas. Read-only. |
| Description | `description` | Small Text | No |  |

## Child table: Floors (`floors`, DocType Housekeeping Zone Floor)

Each row is one floor label. A room belongs to the zone when the `floor` value on the **Hotel Room** is exactly equal to a `floor_number` in this table (text match, so type it the same way as on the room).

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Floor Number | `floor_number` | Data | Yes |  |

## Naming, structure and links

Module `Hoteli`. Naming: `field:zone_name`. Track changes is on (version history). Default sort `modified` DESC. Links to: **User**.

`Housekeeping Zone Floor`: Module `Hoteli`. Child table: rows live inside a parent document, they have no list or form of their own. Track changes is on (version history). Default sort `modified` DESC.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| Hotel Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Housekeeping | Yes |  |  |  | Yes | Yes | Yes | Yes | Yes |

## Controller behaviour

On save the zone does two things.

- **Coverage counts.** `total_rooms` is set to the number of rooms whose `floor` is listed in the zone's floors, and `total_public_areas` to the number of public areas assigned to this zone. On the sample site the zone `DOCS Zone A` (floor `DOCS-1`) shows 6 rooms and 3 public areas. Rooms or areas created after the zone was saved are not counted until you save the zone again.
- **Overlap warning.** If a floor is already listed on another active zone, an orange message appears and the save still succeeds: `Floor {0} is also assigned to zone {1}`. Remove the floor from one of the zones so that each floor has a single responsible zone.

Where a task's room floor is not covered by any active zone, a new task shows `No active Housekeeping Zone covers floor {0}. Task was created without an assignee — set a zone for this floor to enable auto-assignment.`

## Related pages

- [Public Area](public-area.md)
- [Housekeeping Task](housekeeping-task.md)
- [Housekeeping Checklist Template](housekeeping-checklist-template.md)
- [Housekeeping](../workflows/housekeeping.md)
- [Housekeeping Settings](housekeeping-settings.md)
