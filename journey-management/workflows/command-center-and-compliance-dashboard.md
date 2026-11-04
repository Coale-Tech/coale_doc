---
title: TRM Command Center and Compliance Dashboard
order: 60
---

Journey Management has two Desk pages for the people who watch journeys: the **TRM Command Center** (live list of journeys in progress, with overdue check-ins and alerts) and the **Compliance Dashboard** (KPI cards and two charts for the whole programme). Both are custom Desk pages that refresh themselves every 60 seconds.

## Goal

Give the control room one screen for "who is travelling and is anyone overdue", and give management one screen for "are we complying with our own process".

## Prerequisites

| Page | URL | Roles allowed (page definition) |
|---|---|---|
| TRM Command Center | `/app/trm-command-center` | TRM Manager, Journey Security Officer, Journey Manager, System Manager |
| Compliance Dashboard | `/app/compliance-dashboard` | TRM Manager, Journey Executive, System Manager |

The page role list is only the first gate. Both pages call whitelisted methods that check **read permission on Journey Plan** (`frappe.has_permission("Journey Plan", throw=True)`). A user who can open the page but cannot read Journey Plan sees **Failed to load journey data. Check permissions and try again.** Journey Security Officer has no permission row on Journey Plan (see [Roles and permissions](../getting-started/roles-and-permissions.md)), so a user with only that role gets the error state on the Command Center. Give them a role that reads Journey Plan (for example Journey Manager).

Data to look at: submitted Journey Plans whose **Status** is *In Progress*; see [Risk-scored journey plan](./risk-scored-journey-plan.md).

## TRM Command Center

Open it from the **Journey Management** workspace (shortcut **TRM Command Center**) or at `/app/trm-command-center`.

![TRM Command Center](../images/trm-command-center-01-page.png)

### What is on the page

| Area | Content and source |
|---|---|
| Header | Title, *Updated <time>* and a **Refresh** button |
| Map | A placeholder: **Google Maps Integration**, "Google Maps integration requires API key configuration. Configure in *Journey Management Settings* to enable live map tracking." No map is ever drawn: there is no code that loads Google Maps, and there is no DocType called Journey Management Settings. The `google_maps_api_key` entry that `INSTALL.md` mentions is not read by any code. See [Settings](../getting-started/settings.md) |
| Active Journeys table | One row per journey returned by `api.tracking.get_active_journeys`: Journey ID (link to the Journey Plan), Title, Risk Rating, Last Check-in, Status (always *In Progress*) |
| Active Journeys card | The number of rows |
| Overdue Check-ins card | Number of rows whose last check-in plus the interval is already in the past (the card turns red when above 0) |
| Active Alerts | Recent alert entries per journey (see below) |

`get_active_journeys` returns Journey Plans with `docstatus = 1` and **`status = "In Progress"`** (the `status` field with a space, not `journey_status`'s `In-Progress`), ordered by departure date, with the journey's active geofences attached. It needs read permission on Journey Plan.

The overdue count is computed in the browser: for every journey **that has a last check-in**, expected time = last check-in + 60 (Hourly or Custom), 240 (Every 4 Hours) or 1440 (Daily) minutes; the journey counts as overdue once now is later than that. There is no grace period and journeys that have never checked in are not counted. The scheduled job described in [Overdue check-in escalation and SOS](./overdue-check-in-escalation-and-sos.md) uses `journey_status` instead and does not agree with this number in every case.

### Alerts

For each active journey the page calls `api.tracking.get_journey_tracking` and lists up to 50 alerts, newest first. An alert is a row of the **Error Log** (the geofence code logs breaches there), shown as `<journey>: <Method>`; a method containing "sos" is styled critical, others as warnings. If there are none the panel says **No active alerts**.

### Check it works

- With at least one In Progress journey, the table lists it and the Active Journeys card matches.
- **Known issue:** `get_journey_tracking` raises `AttributeError: module 'frappe' has no attribute 'has_role'` for every user except Administrator. The call is made per journey and errors are swallowed, so for non-administrators the **Active Alerts** panel stays empty (or on *Loading alerts...* until all calls return) even when alerts exist. See [Troubleshooting](../administration/troubleshooting.md#known-issues-verified-on-the-sandbox).

![Command Center failing with the has_role error](../images/troubleshooting-01-command-center-has-role-error.png)

## Compliance Dashboard

Open it from the workspace or at `/app/compliance-dashboard`.

![Compliance Dashboard](../images/compliance-dashboard-01-page.png)

All values come from one call, `api.dashboard.get_compliance_kpis`, which returns:

| Card | Calculation (source `api/dashboard.py`) |
|---|---|
| Active Journeys | Submitted Journey Plans with `status = "In Progress"` |
| High/Extreme Risk Journeys | Submitted Journey Plans with `overall_risk_rating` High or Extreme (any status) |
| Overdue Check-ins | **Always 0.** The page reads `overdue_checkins` from the response but the method does not return it |
| Open Incidents | Submitted Incident Reports whose status is not Resolved or Closed. An Incident Report can only be submitted when it is Resolved or Closed (see [Incident management](./incident-management-and-post-journey-review.md)), so this is **always 0** in practice. Draft incidents are not counted |
| Risk Assessment Completion (%) | Submitted Risk Assessments divided by submitted Journey Plans, times 100, one decimal. A submitted journey creates exactly one assessment, so it is normally about 100, but it counts all assessments (including those not linked to a submitted journey), so it can exceed 100 (the sandbox showed 178.9) |
| Briefing Acknowledgement Rate (%) | Briefing Assignments with *Acknowledged* ticked divided by all Briefing Assignments (denominator 1 if there are none). See [Briefings and training](./briefings.md) |
| Incident Rate (per 1000 travel days) | **Always 0.** The page reads `incident_rate`; the method does not return it |

Colours: the two percentage cards are green at 80 or more, amber at 50 or more, red below.

Charts:

- **Risk Distribution**: a chart of submitted Journey Plans by `overall_risk_rating`.
- **Monthly Incident Trend**: bar chart of submitted Incident Reports per month for the last six months.

The page re-requests the data every 60 seconds and on **Refresh**.

## What happens in the background

Nothing is stored. Each refresh runs the counts again; no cache, no scheduled job and no Number Card is involved. (The workspace's separate Number Cards and Dashboard Charts are created by the install hook and are independent; see [Installation](../getting-started/installation.md).)

## Common errors and fixes

| Symptom | Cause | Fix |
|---|---|---|
| Page does not open: not permitted | Role not in the page's role list | Give the user one of the roles in the table above |
| **Failed to load journey data. Check permissions and try again.** | No read permission on Journey Plan, or the call failed | Check the user's roles; Journey Security Officer alone is not enough |
| Alerts always empty for non-administrators | `has_role` defect | Fix `tracking.py` (see Troubleshooting) |
| Overdue Check-ins and Incident Rate always 0 on the dashboard | Not returned by the API | Use the Command Center and the [Overdue Check-ins](../reports/overdue-check-ins.md) report |
| An In-Progress journey is missing from the Command Center | It is a draft, or only `journey_status` was set to In-Progress | Set **Status** to *In Progress* and submit |
| Map placeholder | No map code exists | None; not implemented |

## Related pages

- [Reference index](../reference/README.md)
- [Overdue check-in escalation and SOS](./overdue-check-in-escalation-and-sos.md)
- [Journey Risk Summary](../reports/journey-risk-summary.md)
- [Overdue Check-ins](../reports/overdue-check-ins.md)
