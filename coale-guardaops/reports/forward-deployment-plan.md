---
title: Forward Deployment Plan
order: 50
---

**Forward Deployment Plan** is the roster for a site on a future day, laid out the way the client's guarding contract requires: one row per post and shift with the guard's name, badge number, date of birth, team and shift times. By default it shows **tomorrow**, which gives the "24-hour forward deployment plan" that is sent to the client the day before.

It is a Script Report on [Guard Deployment](../reference/guard-deployment.md). The same data is available to the apps as `coale_guardaops.api.reports.get_deployment_report` (see [API reference](../administration/api-reference.md)); that method additionally returns the deployment name.

## Who uses it

- Operations managers who send the plan to the client each day.
- Site supervisors preparing the next shift's briefing.

Access is granted to **GuardForce Ops Manager**, **GuardForce Country Manager**, **GuardForce Regional Director** and **GuardForce Admin** (from `forward_deployment_plan.json`, `roles`). Site supervisors do not have it on this report; they get [Daily Reconciliation](daily-reconciliation.md).

## Filters

| Filter | Fieldname | Type | Required | Default | Description |
|---|---|---|---|---|---|
| **Client Site** | `client_site` | Link → [Client Site](../reference/client-site.md) | Yes in the Desk form | none | Site to list. The Python treats it as optional: without it, the report lists every site for the date. |
| **Date** | `date` | Date | No | Tomorrow | Compared with `Guard Deployment.date`. The Python default (when no filter is passed) is also tomorrow. |

## Columns

| Column | Fieldname | Type | Source |
|---|---|---|---|
| **Post / Location** | `post_location` | Data | `Guard Deployment.guard_post` |
| **Shift** | `shift` | Link → Shift Type | `Guard Deployment.shift_type` |
| **Guard Name** | `guard_name` | Data | `Employee.employee_name` of the deployment's employee |
| **GW Number** | `gw_number` | Data | The `gw_number` custom field on Employee (see [custom fields](../reference/custom-fields-on-stock-doctypes.md)) |
| **DOB** | `dob` | Date | `Employee.date_of_birth` |
| **Team** | `team` | Data | `Guard Team.team_name` of the deployment's `guard_team`; empty when no team is set |
| **Start Time** | `start_time` | Time | `Shift Type.start_time` |
| **End Time** | `end_time` | Time | `Shift Type.end_time` |
| **Status** | `status` | Data | `Guard Deployment.status` (for a future date this is normally `Scheduled`) |

Rows are ordered by post, then shift start time. There is no total row.

## How numbers are calculated

There is no arithmetic. The query joins each deployment to Employee, Guard Team and Shift Type (all left joins, so a missing team or shift leaves empty cells instead of dropping the row) and filters on the date and, when given, the site.

Notes:

- The guard shown is the deployment's current `employee`. If a replacement is later made, the report shows the replacement, not the originally planned guard; use [Daily Reconciliation](daily-reconciliation.md) to see both.
- **Date of birth is personal data.** It is included because the client's report format asks for it. Restrict who receives the exported file accordingly.
- The `Team` column depends on `guard_team` being set. Roster publishing sets it from the roster line or by finding the employee's active team at the site; deployments created by hand may have none.

## Screenshot

![Forward Deployment Plan for 5 November 2026 showing posts, guards, teams and shift times](../images/forward-deployment-plan-01-report.png)

Sandbox data for 5 November 2026 (the first three rows; the image is cropped). Each row shows the post, shift, guard, badge number, date of birth, team and shift times (the day shift runs 06:00 to 18:00 and the night shift 18:00 to 06:00). The visible rows are `Scheduled`. Badge numbers and team names are truncated by the column width.

## Export and scheduling

Use **Menu → Export** (Excel or CSV) or **Menu → Print / PDF** to produce the file for the client. To e-mail it every afternoon create an **Auto Email Report** and set `client_site`; leave `date` empty so it defaults to tomorrow at run time. The report is not a Prepared Report.

## Related

- [Guard Deployment](../reference/guard-deployment.md), [Guard Team](../reference/guard-team.md), [Roster Schedule](../reference/roster-schedule.md)
- [Reports overview](README.md)
