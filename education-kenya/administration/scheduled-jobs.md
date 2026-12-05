---
title: Scheduled jobs
order: 10
---

Education Kenya registers eight background jobs with the Frappe scheduler. This page lists each job, when it runs, what it changes or writes, and how to check that it ran or run it yourself. All jobs run as the Administrator user, so role permissions do not limit them.

## Before you start

The jobs only run when the site scheduler is enabled and a worker is running. Check this on the server:

```
bench --site <site> scheduler status
bench --site <site> scheduler enable
```

If your site runs on Frappe Cloud or another managed host, the scheduler is normally already on. See [Upgrades and patches](upgrades-and-patches.md) for what happens to the job list when you update the app.

## The jobs

Frappe converts each frequency to a fixed time: Hourly runs at the start of every hour, Daily at 00:00, Weekly on Sunday at 00:00 and Monthly at 00:00 on the 1st, all in the server's time zone. The two Cron jobs use the expression shown.

| Job | Schedule | Method |
|---|---|---|
| Release exam papers | Hourly | `frappe_education_kenya.teaching.release_exam_papers` |
| Fee pledge reminders | Daily | `frappe_education_kenya.bursary.daily_reminders` |
| MoE deadline check | Daily | `frappe_education_kenya.frappe_education_kenya.doctype.moe_return_submission.moe_return_submission.check_upcoming_deadlines` |
| Daily attendance snapshot | Daily | `frappe_education_kenya.frappe_education_kenya.doctype.moe_return_submission.moe_return_submission.generate_daily_attendance_snapshot` |
| NEMIS completeness check | Weekly | `frappe_education_kenya.kenya_settings.validate_nemis_data_completeness` |
| Monthly enrolment return | Monthly | `frappe_education_kenya.frappe_education_kenya.doctype.moe_return_submission.moe_return_submission.auto_generate_monthly_enrolment_return` |
| Dispatch scheduled messages | Cron `*/5 * * * *` (every 5 minutes) | `frappe_education_kenya.messaging.dispatch_due` |
| Vehicle compliance check | Cron `0 8 * * 1` (Monday 08:00) | `frappe_education_kenya.frappe_education_kenya.doctype.transport_vehicle.transport_vehicle.check_vehicle_compliance` |

### Release exam papers

Finds every Exam Paper in the workflow state **Locked** whose **Release On** date and time has passed and applies the workflow action **Release**. Each paper is committed on its own, so one failure does not block the others. If a paper raises an error, the job rolls that paper back and writes an Error Log titled `Exam Paper release failed: <paper name>`. See [Scheme, lesson and exam planning](../workflows/scheme-lesson-and-exam-planning.md) and [Exam paper](../reference/exam-paper.md).

### Fee pledge reminders

Looks at every Fee Pledge with status **Open** or **Partly Met**. It skips a pledge when today is earlier than the due date minus the pledge's **Reminder Days Before**, or when a reminder row for today already exists. For the others it records the outcome as a row in the pledge's **Reminders** table (channel SMS):

| Outcome | Meaning |
|---|---|
| `Disabled` | Pledge reminders or scheduled messages are switched off in Education Settings. |
| `No active consent` | The guardian has no active Messaging consent. |
| `Missing guardian mobile or SMS gateway` | The guardian has no mobile number, or SMS Settings has no gateway URL. |
| `Dispatched; gateway delivery unconfirmed` | The SMS was handed to the gateway. The gateway does not confirm delivery to the app. |
| `Dispatch failed; contact the System Manager` | The gateway call raised an error. An Error Log titled `Fee pledge reminder failed` holds the traceback. |

The SMS text is `Fee pledge <name> is due on <date>. Please contact the school bursar.` A message is only sent when both **Enable Pledge Reminders** and **Enable Scheduled Messages** are on in [Education Settings](../getting-started/education-settings.md). See [Fee pledges and bursaries](../workflows/fee-pledges-and-bursaries.md) and [Fee pledge](../reference/fee-pledge.md).

### MoE deadline check

Considers MoE Return Submissions in status **Draft**, **Validating** or **Ready for Review**. For a submission that is within its template's **Reminder Days Before** of the due date, the job publishes a realtime event named `moe_deadline_reminder` to every user who holds the template's **Responsible Role**. The event carries the submission, the template and the due date. Users who are not logged in when the job runs do not receive it, and the app does not store a notification. When the due date has passed, the job sets the status to **Overdue**. See [MoE returns](../workflows/moe-returns.md).

### Daily attendance snapshot

Counts today's Student Attendance records and writes one line to the site log: `Daily attendance records captured for <date>: <count>`. It stores nothing else and creates no record.

### NEMIS completeness check

Returns at once unless **Require UPIN** or **Require NEMIS Number** is on in Education Settings. Otherwise it lists the students that lack a UPIN, a NEMIS number or both, and writes an Error Log titled `Incomplete NEMIS data for students`. The log holds the first 50 student names. Use it as a weekly to-do list; it does not change any student.

### Monthly enrolment return

Needs the MoE Return Template `EMIS-001`. On the first of the month it looks for a submission for that template whose reporting period is the current month and year (for example `March 2027`). If none exists it creates a **Draft** MoE Return Submission. If the template is missing, or a submission already exists, it does nothing.

### Dispatch scheduled messages

Returns at once unless **Enable Scheduled Messages** is on. Otherwise it takes up to 100 Scheduled Messages with status **Scheduled** and **Send At** in the past, oldest first, sets each to **Sending**, and processes every recipient row that is still **Pending**:

| Recipient result | Meaning |
|---|---|
| `Skipped: no mobile number` | The guardian has no mobile number. |
| `Skipped: guardian unlinked` | The guardian record no longer exists or is no longer linked. |
| `Failed: SMS gateway not configured` | SMS Settings has no gateway URL. |
| `Skipped: no active consent` | Consent is checked again immediately before sending. |
| `Submitted to gateway` | The SMS was handed to the gateway. |
| `Failed: gateway error` | The gateway call raised an error. An Error Log titled `Scheduled guardian message failed` holds the traceback. |

The message ends as **Sent**, or **Failed** if any recipient failed. Messages beyond the first 100 wait for the next run five minutes later. See [Scheduled messages](../workflows/scheduled-messages.md) and [Scheduled message](../reference/scheduled-message.md).

### Vehicle compliance check

Looks at Transport Vehicles with status **Active** only. For each vehicle it checks the insurance expiry and the NTSA inspection expiry, and builds a line `EXPIRED: <registration> — <insurance|NTSA inspection> expired <date>` or `Expiring soon: <registration> — ... expires <date>` for anything that expired or expires within 30 days. If there is at least one line, it writes one Error Log titled `Transport vehicle compliance alerts`. It does not email anyone and does not change the vehicle's status. See [Transport](../workflows/transport.md) and [Transport vehicle](../reference/transport-vehicle.md).

## See the jobs in Desk

Open **Scheduled Job Type** at `/desk/scheduled-job-type`, then filter **Method** with `like` `%frappe_education_kenya%`. The list shows the eight jobs. The record names are random strings, so identify a job by its Method column.

Open a job to see **Last Execution**, **Next Execution** and the **Stopped** checkbox. Tick **Stopped** to pause a job without removing it. Frappe keeps that setting across updates.

## Check whether a job ran

1. Open the job in **Scheduled Job Type** and read **Last Execution**. A job that has never run is empty.
2. Open **Scheduled Job Log** at `/desk/scheduled-job-log` and filter by **Scheduled Job Type**. A log row has the status **Scheduled**, **Complete** or **Failed**; a failed row holds the traceback in **Details**.
3. Logs are only written for job types that have **Create Log** ticked. This is off by default, so tick it on the jobs you want to audit.
4. Check **Error Log** (`/desk/error-log`) for the titles listed above.

## Run a job once

Use any of these. All run the job with the same code as the scheduler.

| Method | How |
|---|---|
| Desk | Open the job in **Scheduled Job Type** and choose **Actions** > **Execute**. This needs the System Manager role and a running worker. |
| Command line | `bench --site <site> execute <method>` using the method from the table above. |

> **Unverified:** the **Execute** action on Scheduled Job Type was checked in Frappe version 16 only. In version 15 the button may be labelled differently; use the command line instead.

Running a job manually has the same side effects as a scheduled run: it can create Error Log entries, send SMS, set MoE submissions to Overdue or publish exam papers. Run it on a test site first if you are unsure.

## Related pages

- [Fixtures and seed data](fixtures-and-seed-data.md)
- [Troubleshooting](troubleshooting.md)
- [Hooks and events](../developer/hooks-and-events.md)
