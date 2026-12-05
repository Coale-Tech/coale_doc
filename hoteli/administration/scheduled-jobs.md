---
title: Scheduled jobs
order: 10
---

Hoteli registers eight scheduled jobs in `hooks.py`. They run through Frappe's scheduler, so the scheduler must be enabled for the site and a worker must be running (see [Installation](../getting-started/installation.md#scheduler-and-workers)). Times below are server time. A job that raises an error does not stop the others; failures are written to the **Error Log** (see [Logs](logs.md)).

| Job | Schedule | Switch or setting that controls it |
|---|---|---|
| Generate the Daily Operations Report | Every day at 23:00 | None: always runs. |
| E-mail the Daily Operations Report | Every day at 04:00 | Hotel Settings: *Send Daily Report Email* and *Daily Report Recipients*. |
| Create daily housekeeping tasks | Hourly | Housekeeping Settings: *Auto Create Daily Tasks*, *Daily Task Creation Time*. |
| Update public area cleaning statuses | Hourly | None: always runs. |
| Clean up orphaned shift preview drafts | Hourly | None: always runs. |
| Auto-extend stays and convert day check-ins | Hourly | Hotel Settings: *Enable Auto Extension*, *Auto Extension Time*. |
| Send housekeeping verification reminders | Daily | Housekeeping Settings: *Enable Supervisor Verification*, *Verification Reminder Hours*. |
| Run scheduled stock takes | Daily | Restaurant Settings: *Enable Scheduled Stock Take* and the warehouse table. |

## Daily Operations Report

`hoteli.hoteli.tasks.daily_report.generate_nightly_report` builds the [Daily Operations Report](../reference/daily-operations-report.md) for the current date at 23:00. If a report for that date already exists, the job logs an Error Log entry titled `Daily Report Duplicate`; any other failure is logged as `Daily Report Generation Failed`.

`send_daily_report_email` runs at 04:00 and sends the *previous day's* report to every address in **Hotel Settings > Daily Report Recipients**. It does nothing when *Send Daily Report Email* is off or the recipient list is empty. A failure is logged as `Daily Report Email Failed`. The *Daily Report Send Time* field in Hotel Settings does not move the job: the time is fixed by the schedule above.

## Housekeeping

`create_daily_housekeeping_tasks` runs every hour but acts once a day: on the first run at or after the **Daily Task Creation Time** (06:00 if empty) of [Housekeeping Settings](../reference/housekeeping-settings.md), provided *Auto Create Daily Tasks* is on. It creates the daily cleaning tasks for occupied rooms (not on the checkout day) and the tasks for public areas according to their cleaning frequency. The "already ran today" marker is kept in the cache, and task creation is idempotent, so a cache flush only causes one extra harmless pass.

`update_public_area_statuses` recalculates the cleaning status (for example Due and Overdue) of every active [Public Area](../reference/public-area.md) each hour.

`send_verification_reminders` runs daily. When *Enable Supervisor Verification* is on, it finds the [Housekeeping Tasks](../reference/housekeeping-task.md) that are *Pending Verification*, require verification and were completed more than *Verification Reminder Hours* ago (2 if empty), and sends every enabled user with the **Hotel Manager** role a Notification Log entry: `<n> housekeeping tasks pending verification`.

## Stay extension

`check_and_run_auto_extension` runs every hour. From the **Auto Extension Time** of the day (12:00 if empty) onwards it:

1. converts expired day check-ins to the normal room rate (this happens whether or not auto extension is enabled);
2. if *Enable Auto Extension* is on, extends every *Checked In* reservation whose departure date is today by one day, creating supplementary invoices where an invoice was already submitted, then tells the front desk: it sends a real-time `auto_extension_alert` message to the `front_desk` room and writes a Notification Log entry for every user who holds a role listed in **Extension Notification Roles** (the role *Front Desk User* if the list is empty).

Because the departure date moves to tomorrow on the first run, the later hourly runs the same day find nothing to extend. Errors are logged as `Auto Extension Check Failed`, `Auto Extension Failed` or `Auto Extension Failed - <reservation>`. The job also writes progress lines with the title `auto_extend_checked_in_guests` to the Error Log; they are informational, not errors.

## Shift preview drafts

`cleanup_orphaned_preview_drafts` deletes **POS Closing Entry** drafts that are flagged as shift preview drafts and are older than one hour. These drafts are created when a receptionist previews a shift report and never confirms it. Failures are logged as `cleanup_orphaned_preview_drafts` or `Error cleaning up orphaned preview drafts`.

## Scheduled stock take

`run_scheduled_stock_take` runs daily. When *Enable Scheduled Stock Take* is on in [Restaurant Settings](../reference/restaurant-settings.md), then for every enabled row of the stock take warehouse table that is due (frequency *Daily*, or *Weekly* on the configured day of the week) and has no auto-generated reconciliation for today, it creates a *draft* **Stock Reconciliation** from the current warehouse stock. A person reviews and submits it. A failure is logged as `Error in scheduled stock take`.

## Running a job by hand

In Desk open **Scheduled Job Type**, find the job by its method name, and use **Execute**. From a terminal: `bench --site <site> execute hoteli.hoteli.tasks.daily_report.generate_nightly_report`. Check the **Scheduled Job Log** for the result and the **Error Log** for failures.

## Related pages

- [Logs](logs.md)
- [Troubleshooting](troubleshooting.md)
- [Hooks and configuration](../developer/hooks-and-configuration.md)
- [Hotel settings](../getting-started/hotel-settings.md)
