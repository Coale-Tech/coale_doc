---
title: Roster Schedule
order: 40
---

A **Roster Schedule** plans who guards which post at one [Client Site](client-site.md) over a period (a week in the sample data). Each [Roster Line](roster-line.md) says that one employee covers one post on a set of weekdays. Publishing the roster turns it into one [Guard Deployment](guard-deployment.md) per post, shift, employee and day.

![Published Roster Schedule with roster lines](../images/roster-schedule-02-form.png)

![Roster Schedule list view](../images/roster-schedule-03-list.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Series** | `naming_series` | Select |  | Options: `RST-.YYYY.-.#####`. |
| **Client Site** | `client_site` | Link | Yes | Site the roster is for. Also the form title. |
| **Company** | `company` | Link | Yes | Fetched from the site's company. It is copied to every generated deployment. Fetched from `client_site.company`. |
| **Period Start** | `period_start` | Date | Yes | First day of the period. |
| **Period End** | `period_end` | Date | Yes | Last day of the period. Must be later than **Period Start** (see Behaviour). |
| **Status** | `status` | Select |  | `Draft`, `Published`, `Active`, `Completed`. The form buttons move it from Draft to Published to Active; `Completed` is set by hand. Only the `publish()` method generates deployments; changing the status alone does not (see Behaviour). Options: `Draft`, `Published`, `Active`, `Completed`. Default `Draft`. |
| **Roster Lines** | `roster_lines` | Table |  | The weekday pattern per guard and post. See [Roster Line](roster-line.md). |

Sections on the form, in order: **Roster Lines**.

## Naming, type and linked DocTypes

Naming series field `naming_series` with the single option `RST-.YYYY.-.#####` (for example `RST-2026-00001`). Submittable: no. Track changes: on. Title field: `client_site`. Default sort: `modified` DESC.

Child table: [Roster Line](roster-line.md) (`roster_lines`). Links to [Client Site](client-site.md) and the stock **Company**. Referenced by [Guard Deployment](guard-deployment.md) (`roster_schedule`). The form dashboard shows the **Deployments** connection.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| GuardForce Ops Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| GuardForce Site Supervisor | Yes |  |  |  | Yes |  |  |  |  |
| GuardForce Country Manager | Yes |  |  |  | Yes | Yes | Yes |  |  |
| GuardForce Regional Director | Yes |  |  |  | Yes | Yes | Yes |  |  |
| GuardForce Admin | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

The DocType is not submittable, so Submit and Cancel do not apply. The JSON also sets `amend` for GuardForce Country Manager; it has no effect on a non-submittable DocType.

## Behaviour

**Validations** (`RosterSchedule.validate`, runs on every save):
- `Period End must be after Period Start` when `period_end <= period_start` (a one-day period is rejected).
- `Employee {0} is assigned to multiple posts on {1} for shift {2}` when two lines assign the same employee on the same weekday with the same shift type. The check ignores the lines' effective dates and does not compare posts across different shift types.

**Form buttons** (`roster_schedule.js`):
- On a saved `Draft` roster the primary action **Publish** sets `status = Published` and saves the form.
- On a `Published` roster **Activate** sets `status = Active` and saves.
- Indicator colours: Draft and Completed dark grey, Published blue, Active green.

**Generating deployments** (`RosterSchedule.publish`, whitelisted). The method sets `status = Published`, saves, then runs `generate_deployments`:
1. Walk each date from `period_start` to `period_end` and map the weekday to the line's day checkbox.
2. Skip a line if `effective_from` is after the date or `effective_to` is before it.
3. Skip if a Guard Deployment already exists for the same date, site, post and shift type (any employee), so republishing does not duplicate.
4. Otherwise insert a deployment with `status = Scheduled`, the line's employee as both `employee` and `planned_employee`, the roster's company, `roster_schedule` set to this roster, and `guard_team` taken from the line or, if empty, auto-detected as the first active [Guard Team](guard-team.md) of the site that lists the employee with an effective window covering that date.
5. Show `Created {0} deployment records`.

> **Known issue:** the Desk **Publish** button only sets the status and saves; it does not call `publish()`, and nothing else in the app (Desk script, web app, mobile app, scheduled jobs) calls it. A roster published from the button therefore produces no deployments. `publish()` must be called explicitly, for example with `frm.call("publish")` from a Client Script or through the `run_doc_method` API. See [Troubleshooting](../administration/troubleshooting.md).

A line without a **Shift Type** creates deployments without a shift: no contracted hours are calculated and `detect_no_shows` skips them.

## Related pages

- [Roster Line](roster-line.md)
- [Guard Deployment](guard-deployment.md)
- [Guard Team](guard-team.md)
- [Weekly rostering and publishing](../workflows/weekly-rostering-and-publishing.md)
- [Forward Deployment Plan report](../reports/forward-deployment-plan.md)
