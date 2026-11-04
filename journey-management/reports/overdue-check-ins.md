---
title: Overdue Check-ins
order: 20
---

The **Overdue Check-ins** report lists journeys that are Approved or In Progress and whose last recorded check-in is older than the expected interval for the journey's check-in frequency. The most overdue journey is first. It is the working list for the control room: who has gone quiet and who is their security team.

![Overdue Check-ins report](../images/overdue-check-ins-01-report.png)

## Who uses it

- **TRM Manager** and **Journey Security Officer** (the report's role list).
- Typical use: during a live journey, check which travellers have missed their check-in and who on the security team to call. For the automatic reminder e-mails and SMS see [Scheduled check-ins and geofences](../workflows/scheduled-check-ins-and-geofences.md) and [Scheduled jobs](../administration/scheduled-jobs.md).

## Filters

| Filter | Type | Default | Effect |
|---|---|---|---|
| **Minimum Overdue Minutes** | Int | `0` | Only rows with `minutes_overdue` **strictly greater than** this value are shown (`overdue > min_overdue`). With `0`, a journey one minute past its interval is listed. |

There is no date or status filter.

## Columns

| Column | Fieldname | Type | Source |
|---|---|---|---|
| **Journey Plan** | `journey_plan` | Link → Journey Plan | `jp.name`. |
| **Title** | `title` | Data | `jp.title`. |
| **Last Check-in** | `last_check_in` | Datetime | `jp.last_check_in`, written by the `checkin` API (see [Portal API](../administration/portal-api.md)). |
| **Minutes Overdue** | `minutes_overdue` | Int | Computed, see below. |
| **Risk Rating** | `risk_rating` | Data | `jp.overall_risk_rating`. |
| **Status** | `status` | Data | `jp.status`. |
| **Assigned Team** | `assigned_team` | Data | `employee_name` of every row in the plan's **Security Team** table (`Journey Team Member`), distinct, comma-joined. |

## How the numbers are calculated

1. Select Journey Plans where `jp.status IN ('Approved', 'In Progress')`, `jp.docstatus < 2` and `jp.last_check_in IS NOT NULL`, oldest check-in first.
2. For each plan, take the expected interval from the plan's **Check-in Frequency**:

   | Check-in Frequency | Interval (minutes) |
   |---|---|
   | Hourly | 60 |
   | Every 4 Hours | 240 |
   | Daily | 1440 |
   | Custom | 480 (hard-coded "default 8 hours for custom") |
   | empty | 240 |

3. `diff_minutes = int((now - last_check_in) / 60 seconds)` and `minutes_overdue = diff_minutes - interval`.
4. Keep the plan only if `minutes_overdue > min_overdue`.
5. Look up team members for the kept plans in one query and sort the result by `minutes_overdue` descending.

### Worked example

`JG-JP-2026-00017` (Every 4 Hours, so 240 minutes) last checked in on 03-11-2026 18:00. When the screenshot was taken, 942 minutes had passed since that check-in, so the report shows 942 − 240 = **702** minutes overdue, Risk Rating **Moderate**, Status **In Progress**, Assigned Team **Demo BI, Demo RW**.

## Things to know

- **A journey that has never checked in is not listed.** `last_check_in IS NOT NULL` excludes it, however late it is.
- **It does not use the grace period.** The report counts minutes past the interval, nothing is subtracted for a grace period. The scheduled job and the report therefore do not agree on what "overdue" means; see [Scheduled jobs](../administration/scheduled-jobs.md#check_overdue_checkins-every-15-minutes).
- **It reads `status`, not `journey_status`.** The check-in API and the scheduled job read `journey_status` (values `Pre-Journey`, `In-Progress`, `Completed`, `Cancelled`), while this report, the TRM Command Center and the compliance KPIs read `status`. A plan whose `status` is "In Progress" but whose `journey_status` is not "In-Progress" is listed here yet cannot receive a check-in. See [Troubleshooting](../administration/troubleshooting.md#a-journey-is-in-progress-in-one-place-and-not-in-another).
- Custom frequency is fixed at 480 minutes in this report; the TRM Command Center and the scheduled job treat Custom as 60 minutes.

## Export and scheduling

Standard Actions menu and **Auto Email Report** (see [Reports](./README.md#common-behaviour)). An Auto Email Report on this report with a short interval is a workable supplementary alert, because the app's own alerting is limited (see [Notifications](../administration/notifications.md)).
