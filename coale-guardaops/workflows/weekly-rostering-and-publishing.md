---
title: Weekly rostering and publishing
order: 30
---

A **Roster Schedule** plans who guards which post on which weekdays for a period at one site. Publishing it turns every roster line into one **Guard Deployment** per day (guard, post, shift, date). Deployments are what guards check in against and what every report reads.

## Goal

Build a week's roster, publish it, and confirm the deployments exist.

## Prerequisites

- [Client Site](client-sites-and-guard-posts.md) with posts; optionally [Guard Teams](teams-and-supervision.md).
- Employees and Shift Types.
- Role: Ops Manager or Admin (create, write, delete). Site Supervisors can read.

## Steps

1. Open **GuardForce Operations > Scheduling > Roster Schedule** (`/app/roster-schedule`) and click **Add Roster Schedule**. The name follows `RST-.YYYY.-.#####`.
2. Choose **Client Site** and **Company** (both required) and set **Period Start** and **Period End** (both required).
3. Add rows to **Roster Lines**: **Guard Post** (type the post name; required), **Employee** (required), **Shift Type**, optional **Guard Team**, the weekday boxes **Monday** to **Sunday** the guard works, and optional **Effective From** and **Effective To** to limit the line inside the period.
4. Save. The roster stays in status **Draft**.
5. Publish. See the warning below.
6. Open **Guard Deployment** and filter by **Roster Schedule** to confirm the deployments.

![A draft Roster Schedule](../images/roster-schedule-01-draft-form.png)

![Roster Lines grid](../images/roster-line-01-lines-grid.png)

![A published Roster Schedule](../images/roster-schedule-02-form.png)

![Roster Schedule list](../images/roster-schedule-03-list.png)

![Resulting Guard Deployments](../images/guard-deployment-02-list.png)

Field details: [Roster Schedule](../reference/roster-schedule.md), [Roster Line](../reference/roster-line.md), [Guard Deployment](../reference/guard-deployment.md).

### Publishing: the Desk button does not generate deployments

On a Draft roster the primary button is **Publish**; on a Published one an **Activate** button appears. In the Desk script, **Publish** only sets **Status** to `Published` and saves, and **Activate** only sets `Active`. The code that creates deployments is the whitelisted method `RosterSchedule.publish()`, which nothing in the Desk script, web app or Android app calls. See [Known issue 3](../administration/troubleshooting.md#known-issues).

To generate deployments call the method through the API or the bench console, for example (replace the name):

```bash
bench --site <site> console
>>> frappe.get_doc("Roster Schedule", "RST-2026-00001").publish()
>>> frappe.db.commit()
```

or call `run_doc_method` over REST with `docs` (the document JSON) and `method` = `publish`. On the sandbox site RST-2026-00001 and RST-2026-00002 were published this way and produced deployments DEP-2026-00006 to DEP-2026-00030.

## What the system does

- **On save** (`RosterSchedule.validate`):
  1. `Period End must be after Period Start` is thrown when the end is on or before the start.
  2. No guard may appear on two posts at the same time on the same day: for each weekday ticked, it keys on employee, day and shift. A clash gives `Employee <name> is assigned to multiple posts on <day> for shift <shift>`.
- **`publish()`**: sets status `Published`, saves, then `generate_deployments()`:
  1. Walks each date from period start to period end.
  2. For each line with that weekday ticked and the date inside the line's **Effective From/To**, skips if a Guard Deployment already exists for the same date, site, post and shift (one guard per post per shift per day, whoever it is).
  3. Otherwise creates a Guard Deployment with status `Scheduled`, the line's employee as both **Employee** and **Planned Employee**, the roster as **Roster Schedule**, the line's team (or one found from team membership) and the roster's company.
  4. Shows `Created <n> deployment records`.
- Re-running `publish()` is safe: existing post-shift-days are skipped.
- **Guard Deployment save** sets **Contracted Hours** from the Shift Type start and end (a shift ending before it starts is treated as overnight) and sets the replacement flag when **Employee** differs from **Planned Employee**.

## Verify

1. Count deployments: Guard Deployment list filtered by the roster should equal the ticked weekdays times lines within dates.
2. Open one: status `Scheduled`, **Contracted Hours** set, **Guard Team** filled.
3. [Forward Deployment Plan](../reports/forward-deployment-plan.md) for the site and date shows the post and guard.

## Common errors

| Symptom | Cause | Fix |
|---|---|---|
| Roster Published but no deployments | Desk Publish only changes status | Call `publish()` as above |
| `Period End must be after Period Start` | End on or before start | Correct the dates |
| `Employee ... is assigned to multiple posts ...` | Same guard, same day, same shift on two lines | Remove one line or change a shift |
| Fewer deployments than expected | Weekday boxes unticked, line dates outside the period, or the post-shift-day already exists | Check boxes and dates; look for earlier deployments |
| Deployment has no team | No Guard Team and no active membership at the site on that date | See [Guard teams](teams-and-supervision.md) |
