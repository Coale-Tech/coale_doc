---
title: Scheduled Jobs
order: 10
---

Journey Management registers three scheduled jobs in `hooks.py` (`scheduler_events`) and two document-event handlers that run in the background after a Journey Plan is saved. This page lists each one, what it reads and writes, and how it fails. Two of the three scheduled jobs fail on the current schema; the failure messages are given exactly as they appear on the sandbox.

## What is registered

```python
scheduler_events = {
    "daily": [
        "journey_management.tasks.sync_risk_intelligence",
        "journey_management.tasks.check_expiring_journeys",
    ],
    "cron": {
        "*/15 * * * *": [
            "journey_management.api.tracking.check_overdue_checkins"
        ]
    },
}
```

On migrate, Frappe creates one **Scheduled Job Type** per entry. On the sandbox they are:

| Method | Frequency | Cron format | Create Log |
|---|---|---|---|
| `journey_management.tasks.sync_risk_intelligence` | Daily | | on |
| `journey_management.tasks.check_expiring_journeys` | Daily | | on |
| `journey_management.api.tracking.check_overdue_checkins` | Cron | `*/15 * * * *` | **off** |

You can see, stop, or run them from **Desk → Scheduled Job Type** (filter *Method* starts with `journey_management`). The scheduler must be enabled for the site (`bench --site <site> enable-scheduler`) and a worker must be running (`bench start` or the supervisor `worker` and `schedule` processes).

## Where a job failure shows up

This matters because the three jobs behave differently:

- **Daily jobs** (`Create Log` is forced on for every frequency other than *All* and *Cron*, in `scheduled_job_type.py` `validate()`) write a **Scheduled Job Log** row with `status` Complete or Failed. A failure includes the full traceback in the log's **Details**. Open it from Desk → Scheduled Job Log.
- **The 15-minute cron job** has `Create Log` off, because Frappe leaves it off for *Cron* jobs unless you enable it. When the job raises, `ScheduledJobType.execute()` rolls back, catches the exception and calls `log_status("Failed")`; with no log, that only updates the job's `last_execution`. The scheduler's `.info()` line is below the default log level (`ERROR`, or `WARNING` on a dev server), so it is not written either. The RQ worker still prints "Successfully completed ... check_overdue_checkins" because the exception never reaches it. **A failing `check_overdue_checkins` therefore leaves no trace anywhere.** To see its errors, open the Scheduled Job Type for it, tick **Create Log**, save, and wait for the next run (or run it with the **Execute** action defined on the Scheduled Job Type DocType, see below); the traceback then appears in a new Scheduled Job Log.
- Errors the job code catches itself (per-profile risk sync failures, notification send failures) go to **Desk → Error Log**. See [Logs and error messages](./logs-and-error-messages.md).

## sync_risk_intelligence (daily)

Source: `tasks.py` `sync_risk_intelligence()`.

1. Reads the **Risk Intelligence Provider** from the [Travel Policy](../reference/travel-policy.md) (single DocType). Empty means `Mock`. The values handled are `Mock` and `International SOS`; any other value falls back to the Mock provider.
2. Loads every [Destination Risk Profile](../reference/destination-risk-profile.md) whose `docstatus != 2` (name, country, city). If there are none, it returns.
3. For each profile with a country: if the profile has a city, calls the provider's `get_city_risk(country, city)`, otherwise `get_country_risk(country)`. The result must be a non-empty dict; otherwise the profile counts as an error.
4. Copies the six recognised score fields (`political_stability_score`, `security_threat_score`, `crime_level_score`, `health_risk_score`, `natural_disaster_risk_score`, `infrastructure_quality_score`) onto the profile and saves it with `ignore_permissions` only if at least one value differs. `overall_risk_level` is not touched.
5. Commits, then writes one INFO line "Risk Intelligence Sync: N updated, M errors out of K profiles" to the app logger (not visible at the default log level).

**Failure modes**

| Situation | What happens |
|---|---|
| Provider is **International SOS** | `InternationalSOSAdapter` raises `International SOS integration not yet configured` for every profile. Each profile logs an **Error Log** titled `Risk Sync Failed: <profile name>`; the job itself finishes Complete. No score changes. |
| Profile has no country | Skipped silently. |
| A save fails validation (score outside 1 to 10 and not 0) | Error Log `Risk Sync Failed: <profile name>`; other profiles continue. |
| **Mock provider (the default)** | Not a failure, but it **overwrites the six sub-scores of every profile with random numbers around a base value on every run**. The base comes from a small built-in table of 10 country codes (for example `IQ` 8, `US` 2) and 5 for any other. Do not leave the Mock provider selected on a site with real destination data; the daily run replaces the scores you entered. |

The Scheduled Job Log for this job shows Complete on the sandbox on 31 October, 1 November and 2 November.

## check_expiring_journeys (daily)

Source: `tasks.py` `check_expiring_journeys()`. Intended behaviour: for each submitted Journey Plan (`docstatus = 1`) with `status = 'In Progress'` ending within two days, add an Info comment "Journey ending soon (by <date>). Please ensure post-journey review is scheduled."

**It currently fails.** The query asks for a column `end_date` on Journey Plan. The Journey Plan DocType has `departure_date` and `return_date`, no `end_date`. Every run fails with

```
MySQLdb.OperationalError: (1054, "Unknown column 'end_date' in 'SELECT'")
```

and the Scheduled Job Log shows **Failed** (sandbox: 31 October, 1 November, 2 November). No comments are created. The fix is in the app (use `return_date`); it cannot be configured away. If the job is fixed, note that it adds a new comment **every day** for every qualifying journey; there is no check for an existing comment.

## check_overdue_checkins (every 15 minutes)

Source: `api/tracking.py` `check_overdue_checkins()`.

Intended behaviour:

1. Read the grace and escalation minutes from the enabled **Alert Configuration** of type *Missed Check-in* (defaults 30 and 60 when none is enabled).
2. For each Journey Plan with `journey_status = 'In-Progress'` and a `last_check_in`: expected check-in = last check-in + interval (Hourly 60, Every 4 Hours 240, Daily 1440, Custom 60; empty frequency 60); `overdue_by` = now minus expected, in minutes.
3. If `overdue_by <= 0`, do nothing. If `overdue_by > interval + grace + escalation`, send an **ESCALATION** notification. Otherwise, if `overdue_by > grace`, send a reminder. (Overdue by 1 to `grace` minutes sends nothing.)
4. A notification is an e-mail (sent immediately, `now=True`) to every user with the **TRM Manager** or **Security Officer** role, then an SMS to the same users (see [Notifications](./notifications.md)).

Journeys that have never checked in are skipped. There is no memory of what was already sent, so while a journey stays overdue **a reminder is sent every 15 minutes**.

**It currently fails at step 1.** `_get_grace_period_minutes()` selects `grace_period_minutes` and `escalation_delay_minutes` from Alert Configuration. The DocType has neither field (its fields are `alert_name`, `alert_type`, `is_enabled`, `priority`, `send_email`, `send_sms`, `send_push`, `email_template`, `escalation_minutes`, `escalate_to_role`, `applies_to_risk_rating`, `custom_condition`). Running the function on the sandbox raises

```
OperationalError (1054, "Unknown column 'grace_period_minutes' in 'SELECT'")
```

The error happens before any journey is looked at, so **no missed-check-in e-mail or SMS is ever sent** and, because `Create Log` is off for this job, no log records the failure (see above). Until it is fixed, use the [Overdue Check-ins report](../reports/overdue-check-ins.md) and the [TRM Command Center](../workflows/command-center-and-compliance-dashboard.md) to find overdue journeys. Note that those two use different rules from the job: the report subtracts only the interval (Custom 480 minutes) and reads `status`; the Command Center reads `status` and Custom 60; the job reads `journey_status`.

## Journey Plan document events

`hooks.py` also registers two handlers on `Journey Plan` `on_update`:

| Handler | What it does |
|---|---|
| `journey_management.api.tracking.on_journey_plan_update` | If `journey_status` has just changed to `Completed`, enqueues `_create_post_journey_review_task` on the `short` queue. That task creates a ToDo "Post-journey review required for Journey Plan: <name>" (priority Medium, status Open) owned by the first user with the TRM Manager role, or Administrator if there is none. |
| `journey_management.api.post_journey.on_journey_complete` | On the same transition (and only if no ToDo with "Post-Journey Review" in its description exists for the journey), creates a ToDo "Post-Journey Review: <title>. Review outcomes, incidents, and lessons learned." (priority Medium, due in 3 days), adds the comment "Journey completed. Post-journey review scheduled.", and appends a Corrective Action Item ("Review incident: <type> (Severity: <severity>). ...", due in 14 days, status Open, assigned to the TRM Manager user) to every submitted Incident Report of the journey that does not already have one. |

Both react to `journey_status` becoming Completed, not to `status`. The hooks list runs `on_journey_complete` (second handler, synchronous) before the background task of the first handler can start, and the background task has no duplicate check, so a journey that completes normally ends up with **two** review ToDos (one "Post-Journey Review: ...", one "Post-journey review required ..."). [INFERENCE from reading the code; not confirmed on the sandbox.]

## Running a job on demand

- Desk → Scheduled Job Type → open the job → the **Execute** action (a DocType action in `scheduled_job_type.json`; it calls `execute_event`, restricted to System Manager, and enqueues the job with `force=True`).
- Or from the bench: `bench --site <site> execute journey_management.tasks.sync_risk_intelligence`. Do **not** run `check_overdue_checkins` or the SOS path by hand on a live site once it works: they send real e-mail and SMS.

## Related

[Notifications](./notifications.md) · [Logs and error messages](./logs-and-error-messages.md) · [Troubleshooting](./troubleshooting.md) · [Hooks (developer)](../developer/hooks.md)
