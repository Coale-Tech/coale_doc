---
title: Housekeeping Task
order: 160
---

A Housekeeping Task is one piece of cleaning or inspection work for a [Hotel Room](hotel-room.md) or a [Public Area](public-area.md): who does it, when, the checklist to follow, the supplies used, any issues found and the supervisor's sign-off. Tasks are created by hand, by the daily schedule, when a guest checks out, or for public areas that are due. A completed task updates the room or area to clean. The step-by-step process is in [Housekeeping](../workflows/housekeeping.md); problems found during cleaning become a [Maintenance Task](maintenance-task.md).

![Housekeeping Task form for a verified deep-cleaning task showing location, zone, assignment, timing and quality check fields](../images/housekeeping-task-02-form.png)

![Housekeeping Task list showing room, task type, status and scheduled date](../images/housekeeping-task-01-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Location** *(section break)* | | | | |
| Location Type | `location_type` | Select | Yes | Options: `Room`, `Public Area`. Default `Room`. |
| Room | `room` | Link | Conditional | Link to **Hotel Room**. Shown when `eval:doc.location_type=='Room'`. Required when `eval:doc.location_type=='Room'`. |
| Public Area | `public_area` | Link | Conditional | Link to **Public Area**. Shown when `eval:doc.location_type=='Public Area'`. Required when `eval:doc.location_type=='Public Area'`. |
| Zone | `zone` | Link | No | Auto-populated based on room floor or public area. Link to **Housekeeping Zone**. |
| Auto Assigned | `auto_assigned` | Check | No | Task was automatically created by system. Default `0`. Read-only. |
| **Task Details** *(section break)* | | | | |
| Task Type | `task_type` | Select | Yes | Options: `Daily Cleaning`, `Checkout Cleaning`, `Deep Cleaning`, `Public Area Cleaning`, `Turndown Service`, `Inspection`, `Restocking`, `Maintenance Prep`, `VIP Room`, `Special Request`. |
| Priority | `priority` | Select | No | Options: `Low`, `Medium`, `High`, `Urgent`. Default `Medium`. |
| Status | `status` | Select | Yes | Options: `Pending`, `Assigned`, `In Progress`, `Completed`, `Pending Verification`, `Verified`, `Cancelled`, `On Hold`. Default `Pending`. |
| Scheduled Date | `scheduled_date` | Date | Yes |  |
| Scheduled Time | `scheduled_time` | Time | No |  |
| Estimated Duration (minutes) | `estimated_duration` | Duration | No |  |
| Assigned To | `assigned_to` | Link | No | Link to **User**. |
| Assigned By | `assigned_by` | Link | No | Link to **User**. |
| Assigned Date | `assigned_date` | Datetime | No |  |
| Started At | `started_at` | Datetime | No |  |
| Completed At | `completed_at` | Datetime | No |  |
| Actual Duration (minutes) | `actual_duration` | Duration | No |  |
| Task Description | `task_description` | Text | No |  |
| Special Instructions | `special_instructions` | Text | No |  |
| Quality Check Required | `quality_check` | Check | No |  |
| QC Passed | `qc_passed` | Check | No |  |
| QC Notes | `qc_notes` | Text | No |  |
| **Supervisor Verification** *(section break)* | | | | |
| Requires Verification | `requires_verification` | Check | No | Set automatically based on task type and settings. Default `0`. |
| Verification Status | `verification_status` | Select | No | Options: `Not Required`, `Pending`, `Verified`, `Failed`. Default `Not Required`. |
| Verified By | `verified_by` | Link | No | Link to **User**. |
| Verified At | `verified_at` | Datetime | No |  |
| Verification Notes | `verification_notes` | Text | No |  |
| **Status & Materials** *(section break)* | | | | |
| Room Status Before | `room_status_before` | Select | No | Options: `Clean`, `Dirty`, `Out of Order`, `Maintenance`. |
| Room Status After | `room_status_after` | Select | No | Options: `Clean`, `Dirty`, `Out of Order`, `Maintenance`. |
| Supplies Used | `supplies_used` | Text | No |  |
| Cleaning Supplies Request | `cleaning_supplies_doc` | Link | No | Linked cleaning supplies document. Link to **Cleaning Supplies**. |
| Issues Found | `issues_found` | Text | No |  |
| Follow-up Required | `follow_up_required` | Check | No |  |
| Maintenance Task | `maintenance_task` | Link | No | Linked maintenance task created from issues found. Link to **Maintenance Task**. Read-only. |
| **Cleaning Checklist** *(section break)* | | | | |
| Checklist Template | `checklist_template` | Link | No | Optional template used to populate checklist items when the task was created. Link to **Housekeeping Checklist Template**. |
| Checklist Items | `checklist_items` | Table | No | Rows of **Housekeeping Task Checklist Item**. |
| **Source Information** *(section break)* | | | | |
| Source Type | `source_type` | Select | No | Options: `Manual`, `Checkout`, `Daily Schedule`, `Public Area Schedule`. Default `Manual`. Read-only. |
| Reservation Reference | `reservation_reference` | Link | No | Linked reservation (for checkout tasks). Link to **Hotel Reservation**. Read-only. |
| Quality Rating | `quality_rating` | Int | No | 1-5 star rating for task quality. Default `0`. Shown when `eval:doc.status=='Verified'`. |

## Child table: Checklist Items (`checklist_items`, DocType Housekeeping Task Checklist Item)

Each row is one step of the cleaning routine, for example "Change bed linen". Mandatory rows must be ticked before the task can be completed; the system records who ticked a row and when.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Checklist Item | `item_name` | Data | Yes |  |
| Sequence | `sequence` | Int | No |  |
| Mandatory | `is_mandatory` | Check | No | Default `0`. |
| Completed | `is_completed` | Check | No | Default `0`. |
| Completed By | `completed_by` | Link | No | Link to **User**. Read-only. |
| Completed At | `completed_at` | Datetime | No | Read-only. |
| Notes | `notes` | Small Text | No |  |
| Description | `description` | Small Text | No |  |

## Naming, structure and links

Module `hoteli`. Naming rule: default (hash). Title field `room`. Default sort `modified` DESC. Links to: **Cleaning Supplies**, **Hotel Reservation**, **Hotel Room**, **Housekeeping Checklist Template**, **Housekeeping Zone**, **Maintenance Task**, **Public Area**, **User**.

`Housekeeping Task Checklist Item`: Module `Hoteli`. Child table: rows live inside a parent document, they have no list or form of their own. Track changes is on (version history). Default sort `sequence` ASC. Links to: **User**.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| Hotel Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Housekeeping | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Front Desk | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |

## Controller behaviour

**Naming and access.** The task ID is a generated hash. A user with the Housekeeping, Housekeeping Manager, Housekeeping Supervisor or Housekeeping Staff role, or with Hotel Manager or System Manager, sees every task. Any other user sees only tasks assigned to them.

**On save (validate):**

- Room and public area: `Room is required when Location Type is Room`, `Hotel Room {room} does not exist`, `Public Area is required when Location Type is Public Area`, `Public Area {area} does not exist`.
- Zone: the zone is taken from the room's floor (or from the public area) through an active [Housekeeping Zone](housekeeping-zone.md). When a new task has no covering zone, the message `No active Housekeeping Zone covers floor {floor}. Task was created without an assignee — set a zone for this floor to enable auto-assignment.` appears. For task types other than Daily Cleaning and Checkout Cleaning, **Assigned To** is filled from the zone's assigned housekeeper and a Pending task becomes Assigned.
- Timestamps: a task that becomes Assigned records Assigned Date and Assigned By; In Progress records Started At; Completed records Completed At; Verified records Verified At, Verified By and the verification status.
- Verification: when [Housekeeping Settings](housekeeping-settings.md) has supervisor verification on and the task type is in the list of types that need verification, **Requires Verification** is ticked. Completing such a task sets its status to Pending Verification and its verification status to Pending.
- Duration: Actual Duration is the number of minutes between Started At and Completed At.
- Locked tasks: once a task is Completed, Pending Verification, Verified or Cancelled, users without the Housekeeping Supervisor, Hotel Manager or System Manager role cannot change Issues Found, Special Instructions, Follow-up Required, Supplies Used, Checklist Items or Cleaning Supplies Request: `This task is {status} and can no longer be edited.` (title "Task Locked").

**Before insert:** the checklist is copied from the chosen **Checklist Template**. When none is chosen, the default [Housekeeping Checklist Template](housekeeping-checklist-template.md) for the task type and location type is used.

**After save (on update):**

- When a task becomes Completed or Verified, the room's housekeeping status is set to Clean and its Last Cleaned time to now, for Room tasks of type Daily Cleaning, Checkout Cleaning, Deep Cleaning or Turndown Service. For a Public Area task the area is marked as cleaned. This runs once per task.
- When **Follow-up Required** is ticked, **Issues Found** has text, no maintenance task is linked yet, and **Auto-create maintenance task from issues** is on in Housekeeping Settings, a [Maintenance Task](maintenance-task.md) is created with issue type Other, status Open and a link back to this task. Its priority is High when the issue text contains "urgent" and Medium otherwise. The message `Maintenance task {name} created for issues found` appears and the task's **Maintenance Task** field is set.

**Actions (whitelisted methods used by the Desk buttons and the web app):**

| Action | Who | What it does | Messages and errors |
|---|---|---|---|
| Assign | Housekeeping roles, Front Desk roles, Hotel Manager, Accounts Manager, Restaurant Manager | Sets Assigned To and moves a Pending task to Assigned. | `Task {name} assigned to {user}` |
| Start | Any user who can open the task | Sets status In Progress and Started At. | `Task {name} started` |
| Complete | Any user who can open the task | Optionally records QC Passed and QC Notes, sets Completed (or Pending Verification). | `Task {name} completed`; `Cannot complete task — mandatory checklist items still open: {items}` |
| Verify | Supervisor or manager | Pass sets Verified. Fail returns the task to In Progress with verification status Failed and clears Completed At. | `Only completed tasks can be verified`; `Only a Supervisor or Manager can verify housekeeping tasks.`; `You cannot verify a task that was assigned to you. Please ask a supervisor.` |
| Toggle checklist item | Anyone who can edit the task | Ticks or clears one checklist row. | `Checklist item {item} not found on task {name}` |

Start, Complete and Assign refuse a task that is not open: `Task {name} is {status} and cannot be {action}.`

**Automatic creation:**

- **At check-out:** when a guest checks out of a room, a Checkout Cleaning task is created once per room and day. Its type comes from **Default Checkout Task Type** in Housekeeping Settings, its duration from **Default Task Duration**, and its priority from the next reservation of the room (Same-day, Next-day or Default priority). The source type is Checkout and the reservation is linked.
- **Daily schedule:** once a day, at or after **Daily Task Creation Time** (default 06:00), a Daily Cleaning task is created for every occupied or partly occupied room that has no open Daily Cleaning task for that day, and a Public Area Cleaning task for every public area that is due. The source type is Daily Schedule or Public Area Schedule. This runs only when **Auto-create Daily Tasks** is on.
- **Reminders:** each day the system sends a Notification Log entry to Hotel Manager users for tasks that have been in Pending Verification for longer than **Verification Reminder (hours)**.

**Desk form buttons:** **Assign Task** (Pending tasks; prompts for "Assign To"), **Start Task** (Assigned tasks) and **Complete Task** (In Progress tasks; prompts for "QC Passed" and "QC Notes").

## Related pages

- [Housekeeping](../workflows/housekeeping.md): creating, assigning, completing and verifying tasks.
- [Maintenance](../workflows/maintenance.md): what happens to issues found during cleaning.
- [Housekeeping Zone](housekeeping-zone.md), [Public Area](public-area.md), [Housekeeping Checklist Template](housekeeping-checklist-template.md), [Housekeeping Settings](housekeeping-settings.md), [Cleaning Supplies](cleaning-supplies.md) and [Maintenance Task](maintenance-task.md).
- [Hotel Room](hotel-room.md) and [Hotel Reservation](hotel-reservation.md).
