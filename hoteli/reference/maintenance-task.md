---
title: Maintenance Task
order: 210
---

A Maintenance Task records a repair or fault in a guest room or a public area and tracks it from report to completion and verification. Tasks come from two places: a Hotel Manager, Maintenance, Housekeeping or Front Desk user creates one in Desk, or Hoteli creates one automatically when a housekeeper finishes a [Housekeeping Task](housekeeping-task.md) with issues found and follow-up required. When the work is completed Hoteli releases a room that was under maintenance back to housekeeping. See [Maintenance](../workflows/maintenance.md) for the workflow.

![The Maintenance Task list filtered to the sample tasks](../images/maintenance-task-01-list.png)

![A completed Maintenance Task for a room plumbing repair, with dates, costs and verification](../images/maintenance-task-02-form.png)

![A Maintenance Task created automatically from a housekeeping task, showing the housekeeping reference and the reporter](../images/maintenance-task-03-from-housekeeping.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Series | `naming_series` | Select | Yes | Options: `MAINT-.YYYY.-`. Set only once. |
| Title | `title` | Data | No | Hidden. |
| **Issue Details** *(section break)* | | | | |
| Issue Description | `issue_description` | Text | Yes |  |
| Issue Type | `issue_type` | Select | Yes | Options: `Plumbing`, `Electrical`, `HVAC`, `Furniture`, `Fixtures`, `Appliances`, `Structural`, `Painting`, `Cleaning Deep`, `Pest Control`, `Other`. |
| Priority | `priority` | Select | Yes | Options: `Low`, `Medium`, `High`, `Urgent`, `Emergency`. Default `Medium`. |
| Room | `room` | Link | No | Room requiring maintenance (if applicable). Link to **Hotel Room**. |
| Public Area | `public_area` | Link | No | Public area requiring maintenance (if applicable). Link to **Public Area**. |
| Location Description | `location_description` | Data | No | Additional location details. |
| **Source** *(section break)* | | | | |
| Reported By | `reported_by` | Link | No | Link to **User**. Default `__user`. |
| Reported Date | `reported_date` | Datetime | No | Default `Now`. |
| Housekeeping Reference | `housekeeping_reference` | Link | No | Linked housekeeping task that reported this issue. Link to **Housekeeping Task**. |
| Guest Reported | `guest_reported` | Check | No | Issue was reported by a guest. |
| **Assignment** *(section break)* | | | | |
| Status | `status` | Select | Yes | Options: `Open`, `Assigned`, `In Progress`, `On Hold`, `Completed`, `Cancelled`, `Verified`. Default `Open`. |
| Assigned To | `assigned_to` | Link | No | Maintenance staff assigned to this task. Link to **User**. |
| Assigned Date | `assigned_date` | Datetime | No |  |
| Target Completion Date | `target_completion_date` | Datetime | No |  |
| **Work Details** *(section break)* | | | | |
| Work Description | `work_description` | Text | No | Description of work performed. |
| Parts/Materials Used | `parts_used` | Text | No |  |
| Started At | `started_at` | Datetime | No |  |
| Completed At | `completed_at` | Datetime | No |  |
| Actual Duration (hours) | `actual_duration` | Float | No | Read-only. |
| **Cost & Materials** *(section break)* | | | | |
| Cost Estimate | `cost_estimate` | Currency | No |  |
| Actual Cost | `actual_cost` | Currency | No |  |
| Stock Entry | `stock_entry` | Link | No | Stock Entry for materials used. Link to **Stock Entry**. |
| External Vendor | `vendor` | Link | No | External vendor if outsourced. Link to **Supplier**. |
| **Verification** *(section break)* | | | | |
| Verified By | `verified_by` | Link | No | Link to **User**. |
| Verification Date | `verification_date` | Datetime | No |  |
| Verification Notes | `verification_notes` | Text | No |  |
| Is Verified | `is_verified` | Check | No |  |

## Naming, structure and links

Module `Hoteli`. Naming: `naming_series:`. Track changes is on (version history). Title field `issue_description`. Default sort `modified` DESC. Links to: **Hotel Room**, **Housekeeping Task**, **Public Area**, **Stock Entry**, **Supplier**, **User**.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| Hotel Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Maintenance | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |
| Housekeeping | Yes |  | Yes |  |  |  | Yes | Yes | Yes |
| Front Desk | Yes |  | Yes |  |  |  | Yes | Yes |  |

## Controller behaviour

- **Title.** `title` is filled automatically with the first 100 characters of `issue_description`; the list and form heading show the issue description.
- **Location is required.** Save is refused unless at least one of `room`, `public_area` or `location_description` is filled: `Please specify a Room, Public Area, or Location Description`.
- **Timestamps.** Setting `status` to **Assigned** stamps `assigned_date`; **In Progress** stamps `started_at`; **Completed** stamps `completed_at`; **Verified** stamps `verification_date`, ticks `is_verified` and sets `verified_by` to the user. `actual_duration` is calculated in hours from `started_at` to `completed_at`.
- **Room released on completion.** When a task for a room becomes **Completed** and no other open task exists for that room, and the room's `status` is **Maintenance**, the room becomes **Available** with `housekeeping_status` **Dirty**, and the message `Room {0} taken out of maintenance. Housekeeping required.` appears (`{0}` is the room record). The room's `maintenance_status` field is not changed by this step. Verified on the sample site with a plumbing task for room DOCS-106: Open, Assigned, In Progress, Completed, with `cost_estimate` 4,500 and `actual_cost` 4,200.
- **Automatic creation from housekeeping.** The housekeeping task controller creates the task with `issue_type` **Other**, status **Open**, priority **High** when the issues text contains the word "urgent" and **Medium** otherwise, `reported_by` set to the assignee of the housekeeping task (or the current user) and `housekeeping_reference` set. The message `Maintenance task {0} created for issues found` appears on the housekeeping task. This depends on the `auto_create_maintenance_task_from_issues` option in [Housekeeping Settings](housekeeping-settings.md).
- **Daily Operations Report.** Maintenance Tasks feed the maintenance block of the [Daily Operations Report](../workflows/daily-operations-report.md): open tasks (Open, Assigned, In Progress, On Hold), tasks completed on the day and their cost.

To put a room out of service before a repair, use the **Hotel Room** maintenance status (see [Rooms and room status](../workflows/rooms-and-room-status.md)); creating a Maintenance Task alone does not change the room's status.

## Related pages

- [Housekeeping Task](housekeeping-task.md)
- [Public Area](public-area.md)
- [Housekeeping Settings](housekeeping-settings.md)
- [Maintenance](../workflows/maintenance.md)
- [Rooms and room status](../workflows/rooms-and-room-status.md)
- [Daily Operations Report](../workflows/daily-operations-report.md)
