---
title: No-show and coverage detection
order: 50
---

Two scheduled jobs watch the day for gaps. **No-show detection** marks a deployment `No-Show` when the guard has not checked in 30 minutes after the shift started. **Daily coverage** compares, at 06:00, how many guards are planned at each post against the required headcount. Both raise a realtime event; neither sends an e-mail.

## Goal

Understand when a guard becomes a No-Show, what the system records and publishes, and how supervisors find and cover the gap.

## Prerequisites

- The scheduler is running ([Scheduled jobs](../administration/scheduled-jobs.md)).
- Deployments exist for the day, each with a **Shift Type** that has a **Start Time**.
- Active Client Sites with Guard Posts and **Required Headcount** (for the coverage job).

## No-show detection: how it works

`coale_guardaops.tasks.detect_no_shows` runs every 15 minutes (`*/15 * * * *`).

1. It loads Guard Deployments dated **today** and **yesterday** with status `Scheduled` (yesterday covers overnight shifts).
2. For each, it loads the Shift Type. A deployment with no Shift Type is skipped.
3. It builds the shift start as the **deployment date** plus the Shift Type **Start Time**, then adds 30 minutes.
4. If the current time is later, it sets the deployment's status to `No-Show` and publishes the realtime event `no_show_alert` with `employee`, `site` and `post`.
5. It commits.

A deployment already `Checked-In` or `Checked-Out` is never touched. The detection runs at most every 15 minutes, so a guard may be flagged up to 15 minutes after the 30-minute grace.

![A deployment marked No-Show, ready for a standby guard](../images/standby-and-replacement-01-no-show-deployment.png)

## Coverage detection: how it works

`coale_guardaops.tasks.compute_daily_coverage` runs at 06:00 daily.

1. For every Client Site with **Status** `Active` and for every row of its **Guard Posts** table, it takes **Required Headcount** (1 if empty).
2. It counts today's Guard Deployments for that site and post with status `Scheduled` or `Checked-In`.
3. If the count is below the requirement it publishes `coverage_gap` with `site`, `post`, `required`, `deployed` and `gap`.

Deployments that are `No-Show`, `Checked-Out` or `Relieved` are not counted. Nothing is saved: the result exists only as the realtime event.

> **Unverified in the product:** the repository contains no handler for `no_show_alert`, `coverage_gap` or `sos_alert` in the web app or Desk script (a search found only the publishers, plus a notification channel name in the Android project). Realtime events are therefore published but not shown by any screen in the source. Use the views below instead.

## Where staff see gaps

| View | How |
|---|---|
| Desk number card **No-Shows Today** and shortcut **Today's No-Shows** on the workspace | Counts deployments with status No-Show for today |
| [Daily Reconciliation](../reports/daily-reconciliation.md) | Planned versus actual per deployment |
| Web app **Dashboard** and **Coverage** | Coverage %, scheduled, on duty, no-shows (`get_coverage_dashboard`) |
| Web app **No-Show Tracker** (`/no-shows`, in the source bundle) | Today's No-Show deployments |
| Guard Deployment list filtered by status | Desk |

`get_coverage_dashboard` computes coverage as (checked-in + checked-out) divided by total deployments for the day, as a percentage with one decimal, and counts open occurrences.

## Steps for a supervisor

1. Open the No-Show deployment (Desk **Guard Deployment** list, status No-Show).
2. Call or find the guard. If the guard turns up late, they can still check in because `No-Show` is an allowed starting status ([Check-in and check-out](check-in-and-check-out.md)).
3. If not, assign a standby guard ([Standby pool and relief](standby-and-replacement.md)).

## Verify

1. After the grace window passes on a test deployment, run `bench --site <site> execute coale_guardaops.tasks.detect_no_shows` and reload the deployment: status `No-Show`.
2. To test coverage, run `bench --site <site> execute coale_guardaops.tasks.compute_daily_coverage`. It prints nothing; check the realtime log or add a temporary listener.

## Common errors

| Symptom | Cause | Fix |
|---|---|---|
| Nobody is ever marked No-Show | Scheduler off, or deployments lack Shift Type or Start Time | Enable the scheduler; fix the Shift Type |
| Night-shift guard flagged at the wrong time | The job uses the deployment date and the shift start | Keep the deployment date equal to the date the shift starts |
| Guard is marked No-Show but is on site | Never checked in (or the check-in failed offline) | Check in; see [Mobile offline sync](offline-sync.md) |
| No coverage event for an understaffed post | Site not Active, or post missing, or the counted statuses already meet the headcount | Check status, posts and deployments |
