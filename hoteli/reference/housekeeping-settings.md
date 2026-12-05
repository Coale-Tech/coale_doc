---
title: Housekeeping Settings
order: 150
---

Housekeeping Settings is the single configuration record that controls how Hoteli creates, assigns, verifies and reports housekeeping work: whether tasks are created automatically at check-out and every morning, which priority a checkout clean gets, whether a supervisor must verify finished work, and whether issues found by housekeepers create [Maintenance Tasks](maintenance-task.md) automatically. It is read by the [Housekeeping Task](housekeeping-task.md) controller, the check-out process and the scheduled jobs. Hotel Managers edit it in Desk (this page) or in the Hotel app under **Housekeeping > Settings**; see [Housekeeping](../workflows/housekeeping.md).

![The Housekeeping Settings form with the sample configuration](../images/housekeeping-settings-01-form.png)

The screenshot shows the values used while documenting: verification on for Checkout Cleaning, Deep Cleaning and VIP Room, and automatic maintenance tasks on. The shipped defaults are listed in the field table.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Automatic Task Creation** *(section break)* | | | | |
| Auto-create Checkout Tasks | `auto_create_checkout_tasks` | Check | No | Automatically create housekeeping tasks when guests check out. Default `1`. |
| Auto-create Daily Tasks | `auto_create_daily_tasks` | Check | No | Automatically create daily cleaning tasks for occupied rooms. Default `1`. |
| Daily Task Creation Time | `daily_task_creation_time` | Time | No | Time to create daily cleaning tasks (HH:MM format). Default `06:00`. |
| Default Checkout Task Type | `default_checkout_task_type` | Select | No | Options: `Checkout Cleaning`, `Deep Cleaning`, `Daily Cleaning`. Default `Checkout Cleaning`. |
| Checkout Cleaning for Short Stays Only | `checkout_cleaning_for_short_stays_only` | Check | No | Only create checkout cleaning tasks for short-stay (day check-in) reservations. Default `0`. Shown when `auto_create_checkout_tasks`. |
| **Priority Settings** *(section break)* | | | | |
| Same-day Reservation Priority | `same_day_reservation_priority` | Select | No | Priority when next reservation is same day. Options: `Low`, `Medium`, `High`, `Urgent`. Default `Urgent`. |
| Next-day Reservation Priority | `next_day_reservation_priority` | Select | No | Priority when next reservation is next day. Options: `Low`, `Medium`, `High`, `Urgent`. Default `High`. |
| Default Priority | `default_priority` | Select | No | Default priority when no upcoming reservation. Options: `Low`, `Medium`, `High`, `Urgent`. Default `Medium`. |
| Default Task Duration (minutes) | `default_task_duration` | Int | No | Estimated duration in minutes for checkout cleaning. Default `30`. |
| **Supervisor Verification** *(section break)* | | | | |
| Enable Supervisor Verification | `enable_supervisor_verification` | Check | No | Enable supervisor verification workflow for completed tasks. Default `1`. |
| Verification Required For | `verification_required_for` | Small Text | No | Task types requiring supervisor verification (select multiple). Shown when `enable_supervisor_verification`. |
| Auto-close After Verification | `auto_close_verified_tasks` | Check | No | Automatically close tasks after supervisor verification. Default `1`. Shown when `enable_supervisor_verification`. |
| Verification Reminder (hours) | `verification_reminder_hours` | Int | No | Hours after completion to send verification reminder. Default `2`. Shown when `enable_supervisor_verification`. |
| **Maintenance Follow-up** *(section break)* | | | | |
| Auto-create Maintenance Task from Issues | `auto_create_maintenance_task_from_issues` | Check | No | When a housekeeping task has issues found AND the housekeeper ticks 'Follow-up required', automatically create a Maintenance Task for the maintenance team. Default `1`. |
| **Warehouse & Accounts** *(section break)* | | | | |
| Default Supplies Warehouse (Source) | `default_supplies_warehouse` | Link | No | Source (main) warehouse from which housekeeping supplies are issued. This value populates the item warehouse on the Material Request raised for each task. Link to **Warehouse**. |
| Expense Account | `expense_account` | Link | No | Expense account for supplies used. Link to **Account**. |
| Cost Center | `cost_center` | Link | No | Cost center for housekeeping expenses. Link to **Cost Center**. |
| **Notifications** *(section break)* | | | | |
| Enable Task Notifications | `enable_task_notifications` | Check | No | Default `1`. |
| Notify on Task Assignment | `notify_on_task_assignment` | Check | No | Default `1`. Shown when `enable_task_notifications`. |
| Notify on Verification Required | `notify_on_verification_required` | Check | No | Default `1`. Shown when `enable_task_notifications`. |
| Notify on Maintenance Created | `notify_on_maintenance_created` | Check | No | Default `1`. Shown when `enable_task_notifications`. |

## Naming, structure and links

Module `Hoteli`. Single DocType (one record, no list). Track changes is on (version history). Default sort `modified` DESC. Links to: **Account**, **Cost Center**, **Warehouse**.

## Permissions

| Role | Read | Write | Create | Delete | Print | Email | Share |
|---|---|---|---|---|---|---|---|
| Hotel Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Housekeeping | Yes |  |  |  |  |  |  |
| Front Desk | Yes |  |  |  |  |  |  |

## Controller behaviour

- **Time format.** `daily_task_creation_time` must be a valid time. An invalid value throws `Invalid time format for Daily Task Creation Time. Use HH:MM format.`
- **Verification without task types.** Turning `enable_supervisor_verification` on while `verification_required_for` is empty shows an orange message and still saves: `No task types selected for verification. All task types will skip verification.`
- **`verification_required_for`.** Stored as one task type per line (the Hotel app shows four checkboxes: Checkout Cleaning, Deep Cleaning, Maintenance Prep, VIP Room). A task needs supervisor verification only when verification is enabled and its `task_type` is on this list; for every other task the verification status is **Not Required**.
- **Checkout tasks.** When a guest checks out, a cleaning task is created per room only if `auto_create_checkout_tasks` is on. With `checkout_cleaning_for_short_stays_only` on, tasks are created only for day check-in (short stay) reservations.
- **Priority of a checkout task.** If the room's next reservation arrives the same day the task gets `same_day_reservation_priority`; if it arrives the next day, `next_day_reservation_priority`; otherwise `default_priority`. The task's estimated duration is `default_task_duration`.
- **Daily tasks.** The hourly job creates the daily cleaning tasks once a day, at or after `daily_task_creation_time`, only when `auto_create_daily_tasks` is on. See [Scheduled jobs](../administration/scheduled-jobs.md).
- **Reminders.** When verification is on, the daily job `send_verification_reminders` looks for tasks that have been in **Pending Verification** longer than `verification_reminder_hours` and sends a notification to the Hotel Manager users.
- **Maintenance follow-up.** With `auto_create_maintenance_task_from_issues` on, a housekeeping task that has `issues_found` and **Follow-up Required** ticked creates a [Maintenance Task](maintenance-task.md) when it is saved.
- **Supplies.** `default_supplies_warehouse` is used as the source warehouse for supply issues when the Hotel Settings `housekeeping_warehouse` is not set (see [Hotel Settings](hotel-settings.md)).

> **Unverified:** the notification toggles (`enable_task_notifications` and the three `notify_on_...` options) are saved with the record, but delivery of the notifications was not exercised because no worker or scheduler runs on the documentation site.

The sample site shipped with `enable_supervisor_verification` and `auto_create_maintenance_task_from_issues` switched off and `checkout_cleaning_for_short_stays_only` on, which differs from the defaults in the field table.

## Related pages

- [Housekeeping Task](housekeeping-task.md)
- [Maintenance Task](maintenance-task.md)
- [Housekeeping Zone](housekeeping-zone.md)
- [Housekeeping Checklist Template](housekeeping-checklist-template.md)
- [Hotel Settings](hotel-settings.md)
- [Housekeeping](../workflows/housekeeping.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
