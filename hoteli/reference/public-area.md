---
title: Public Area
order: 250
---

A Public Area is a shared space that is not a guest room (lobby, corridor, pool deck, shared toilet and so on) and that must be cleaned on a schedule. Each area has a cleaning frequency; Hoteli works out when the next cleaning is due, flags the area as **Due** or **Overdue**, and the hourly job creates a [Housekeeping Task](housekeeping-task.md) for it. The area is placed in a [Housekeeping Zone](housekeeping-zone.md) so that the task goes to the right housekeeper. See [Housekeeping](../workflows/housekeeping.md) for the workflow.

![The Public Area list filtered to the sample areas](../images/public-area-01-list.png)

![The Public Area form for the sample lobby, showing the cleaning schedule](../images/public-area-02-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Area Information** *(section break)* | | | | |
| Area Name | `area_name` | Data | Yes | Unique. |
| Area Code | `area_code` | Data | No | Short code for identification (e.g., CORR-1F, LOBBY). |
| Area Type | `area_type` | Select | Yes | Options: `Corridor`, `Shared Toilet`, `Lobby`, `Reception`, `Stairwell`, `Elevator Area`, `Parking`, `Garden`, `Pool Area`, `Gym`, `Restaurant Common`, `Conference Area`, `Other`. |
| Floor | `floor` | Data | No | Floor where the area is located. |
| Building | `building` | Data | No | Building or wing (if applicable). |
| Zone | `zone` | Link | No | Housekeeping zone responsible for this area. Link to **Housekeeping Zone**. |
| Is Active | `is_active` | Check | No | Default `1`. |
| **Cleaning Schedule** *(section break)* | | | | |
| Cleaning Frequency | `cleaning_frequency` | Select | Yes | Options: `Multiple Daily`, `Daily`, `Every 2 Days`, `Weekly`, `As Needed`. Default `Daily`. |
| Estimated Duration (minutes) | `cleaning_duration` | Int | No | Default `15`. |
| Last Cleaned | `last_cleaned` | Datetime | No | Read-only. |
| Next Cleaning Due | `next_cleaning_due` | Datetime | No | Read-only. |
| Cleaning Status | `cleaning_status` | Select | No | Options: `Clean`, `Due`, `Overdue`, `In Progress`. Default `Clean`. |
| **Details** *(section break)* | | | | |
| Description | `description` | Small Text | No |  |
| Special Instructions | `special_instructions` | Text | No | Special cleaning instructions or notes. |

## Naming, structure and links

Module `Hoteli`. Naming: `field:area_name`. Track changes is on (version history). Default sort `modified` DESC. Links to: **Housekeeping Zone**.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| Hotel Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Housekeeping | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |
| Front Desk | Yes |  |  |  |  |  |  |  |  |

## Controller behaviour

**Next cleaning due.** The hours between cleanings come from `cleaning_frequency`: Multiple Daily 4, Daily 24, Every 2 Days 48, Weekly 168. As Needed has no schedule (0). `next_cleaning_due` is `last_cleaned` plus that interval. An area that has never been cleaned has no `last_cleaned`, so `next_cleaning_due` is set to the current time and the area is immediately **Due**.

**Cleaning status.** Hoteli recalculates `cleaning_status` whenever the area is saved and every hour (job `update_public_area_statuses`, see [Scheduled jobs](../administration/scheduled-jobs.md)):

| Condition | `cleaning_status` |
|---|---|
| Status is already **In Progress** | Left as it is |
| Frequency is As Needed | **Clean** |
| Current time is more than one hour after `next_cleaning_due` | **Overdue** |
| Current time is at or after `next_cleaning_due` | **Due** |
| Otherwise | **Clean** |

**Marking an area as cleaned.** Completing a Public Area Cleaning [Housekeeping Task](housekeeping-task.md) (or its verification, when verification applies) calls `mark_as_cleaned`: it sets `last_cleaned` to now, `cleaning_status` to **Clean**, recalculates `next_cleaning_due` and shows `Area {area_name} marked as cleaned`. On the sample site the lobby (Multiple Daily) was cleaned through a task and its next cleaning became due four hours later.

**Tasks.** The hourly task generator creates one Public Area Cleaning task per active area that is **Due** or **Overdue** and has no open task for the date (cancelled, completed and verified tasks do not count). Priority is **High** for an overdue area, otherwise **Medium**; estimated duration is the area's `cleaning_duration`, or 15 minutes when empty. The task description reads `Cleaning for {area_name} ({area_type})`.

## Related pages

- [Housekeeping Zone](housekeeping-zone.md)
- [Housekeeping Task](housekeeping-task.md)
- [Housekeeping Checklist Template](housekeeping-checklist-template.md)
- [Maintenance Task](maintenance-task.md) (a faulty area can be reported with its `public_area`)
- [Housekeeping](../workflows/housekeeping.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
