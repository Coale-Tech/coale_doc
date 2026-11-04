---
title: Scheduled jobs
order: 10
---

Coale GuardaOps registers six background jobs in `hooks.py` (`scheduler_events`). They run on the standard Frappe scheduler, so the site's scheduler must be enabled and a worker must be running (`bench --site <site> scheduler status`; see the Frappe documentation for enabling it). The app adds no queues of its own: translation work is put on the `long` queue, everything else runs inside the scheduler job itself.

## Summary

| Job | Schedule (hooks.py) | Source |
|---|---|---|
| Detect no-shows | cron `*/15 * * * *` (every 15 minutes) | `coale_guardaops.tasks.detect_no_shows` |
| Compute daily coverage | cron `0 6 * * *` (06:00 every day) | `coale_guardaops.tasks.compute_daily_coverage` |
| Auto-escalate occurrences | `hourly` | `coale_guardaops.tasks.auto_escalate_occurrences` |
| Retry failed translations | `hourly` | `coale_guardaops.utils.translation.retry_failed_translations` |
| Flag overdue action items | `daily` | `coale_guardaops.tasks.flag_overdue_action_items` |
| Data retention | `daily` | `coale_guardaops.api.retention.run_data_retention` |

Cron times use the scheduler's time zone. [Unverified: the scheduler time zone was not checked on the sandbox.]

A job runs without a logged-in user, with the Administrator context that the scheduler provides, so the roles on the documents it touches do not matter.

## Detect no-shows

**What it does.** Looks at Guard Deployments dated **today and yesterday** (yesterday is included so that night shifts that started the previous evening are still examined) whose status is `Scheduled`. For each one with a Shift Type, it builds the shift start as *deployment date + Shift Type start time*, adds a **30-minute grace period**, and when the current time is past that moment it sets the deployment status to `No-Show` and publishes the realtime event `no_show_alert` with `employee`, `site` and `post`.

**Details you should know**

- The 30 minutes is fixed in code (`add_to_date(shift_start, minutes=30)`); it is not a setting.
- Deployments without a Shift Type are skipped.
- The status is written with `frappe.db.set_value`, so the Guard Deployment controller's `validate` does not run and no notification is e-mailed or pushed; only the realtime event goes out (see [Notifications](notifications.md)).
- A deployment marked `No-Show` can still be checked in: `check_in` accepts `Scheduled` and `No-Show`. The guard can therefore recover a missed shift, and the deployment will show `Checked-In` with a check-in time well after the shift start.
- Because the job runs every 15 minutes, a no-show is flagged between 30 and 45 minutes after the start time.
- A deployment from before yesterday that is still `Scheduled` is never touched by this job.

## Compute daily coverage

**What it does.** At 06:00, for every **Active** Client Site and every row in its **Posts** table, compares the post's **Required Headcount** (default 1 when empty) with the number of today's Guard Deployments at that site and post in status `Scheduled` or `Checked-In`. When fewer are deployed it publishes the realtime event `coverage_gap` with `site`, `post`, `required`, `deployed` and `gap`.

**Details**

- Nothing is stored. The result exists only as a realtime event; I found no code in the Vue app or the Android app that listens for `coverage_gap` (or for `no_show_alert` or `sos_alert`). For a persistent view use the Desk **Coverage** screens and [Forward Deployment Plan](../reports/forward-deployment-plan.md).
- `Checked-Out` and `No-Show` deployments do not count towards `deployed`.
- The job loads each Client Site with `get_doc` and counts per post, so run time grows with sites times posts.

## Auto-escalate occurrences

**What it does.** Every hour it reads Occurrences whose status is **not** `Resolved`, `Closed` or `Escalated`, computes the hours since `reported_datetime`, and escalates when any of these rules matches (first match wins):

| Rule | Condition |
|---|---|
| Critical | severity `Critical`, open for 4 hours or more and `escalation_level` below 2 |
| High | severity `High`, open for 24 hours or more and `escalation_level` below 1 |
| Any severity | open for 48 hours or more and `escalation_level` below 2 |

Escalating calls the Occurrence controller's `escalate()` (see [Occurrence](../reference/occurrence.md)): level increases by 1, status becomes `Escalated`, `escalation_datetime` is set, and `escalated_to` is set to an Employee linked to the **first** user holding **GuardForce Country Manager** (level 1) or **GuardForce Regional Director** (any higher level). The document is saved with permissions ignored.

**Details**

- No e-mail, push or SMS is sent on escalation; the only effect is the changed Occurrence.
- "First user holding the role" is not filtered by company, so with several companies on one site the escalation target may belong to another company. If that user has no Employee record, `escalated_to` stays empty but the status still changes to `Escalated`.
- Because `Escalated` is excluded from the query and `escalate()` sets that status, an Occurrence is normally escalated **once** by this job. The "level below 2" conditions only come into play if someone changes the status away from `Escalated` again. A second level has to be triggered manually.
- The Desk **Escalate** button on the Occurrence form does not call `escalate()`; it sets fields on the form instead (see [Troubleshooting](troubleshooting.md#known-issues)).

## Retry failed translations

Runs hourly and re-attempts every [Translation Failure Log](../reference/translation-failure-log.md) row with `retry_count` below 3. See [Translation](translation.md).

## Flag overdue action items

**What it does.** Daily, sets the status of every Occurrence Action Item row whose status is `Pending` or `In Progress` and whose due date is before today to `Overdue`. The update is a direct database write on the child row; the parent Occurrence is not saved, so its modified time does not change and no notification is sent.

## Data retention

**What it does.** Daily, `run_data_retention` runs three steps. Details and the legal context are on [Data retention](data-retention.md):

1. Deletes Face Verification Logs older than 12 months.
2. Clears the failure snapshot on unverified logs older than 30 days.
3. Revokes Active face enrollments of employees whose status is `Left`, `Inactive` or empty.

## Checking that jobs run

- **Desk:** search **Scheduled Job Log** (standard Frappe DocType) for the method names above. Each run is recorded with status `Complete` or `Failed`; a failed run keeps the traceback in its details.
- **Desk:** **Error Log** lists exceptions that the app catches and logs itself (for example `Occurrence notification failed for <name>`); see [Logs and error messages](logs-and-errors.md).
- **Bench:** `bench --site <site> doctor` shows the queue and scheduler state; `bench --site <site> trigger-scheduler-event <event>` runs one event type (hourly, daily, ...) on demand. These are stock bench commands, not part of the app.

To run a single job once, for example after a long scheduler outage, run it from a console on the bench:

```
bench --site <site> execute coale_guardaops.tasks.detect_no_shows
```

`bench execute` runs the function once as Administrator. Functions that write data commit themselves.

## Related

- [Notifications](notifications.md), [Data retention](data-retention.md), [Translation](translation.md)
- [Hooks explained](../developer/hooks.md)
