---
title: Journey Management
order: 10
---

Journey Management (product name **JourneyGuard**, Frappe app `journey_management`) is an ISO 31030-aligned travel risk management and duty-of-care application for Frappe/ERPNext. It lets a security team plan a trip for a client, score its risk from the destination and the travellers, approve it, track it with check-ins and geofences, respond to SOS calls and incidents, and report on compliance.

![Journey Management workspace](./images/workspace-journey-management-01-overview.png)

## What the application contains

| Part | What it is | Where documented |
|---|---|---|
| 28 DocTypes | Journey Plan and its child tables, Risk Assessment, Risk Treatment Plan, Destination Risk Profile, Traveler Profile, Incident Report, Geofence Zone, Traveler Briefing and Briefing Assignment, Approved Vendor, Device Token, and three settings records | [Reference](./reference/README.md) |
| Desk workspace | **Journey Management** workspace (`/app/journey-management`) with Number Cards, Dashboard Charts and shortcuts | [Installation](./getting-started/installation.md) |
| Desk pages | TRM Command Center (`/app/trm-command-center`) and Compliance Dashboard (`/app/compliance-dashboard`) | [Command Center and Compliance Dashboard](./workflows/command-center-and-compliance-dashboard.md) |
| 7 reports | Destination Risk Trends, Incident Analysis, Journey Risk Summary, Overdue Check-ins, Training Compliance, Traveler Exposure, Vendor Performance | [Reports](./reports/README.md) |
| Traveller portal | A Vue web app at `/journeyguard` | [Traveller portal use](./workflows/traveller-portal.md) |
| Background jobs | Daily risk sync, daily expiring-journey flag, 15-minute overdue check-in job | [Administration](./administration/README.md) |
| Whitelisted API | Check-in, SOS, tracking, dashboard KPIs, risk intelligence, webhook, push-token methods | [Developer guide](./developer/README.md) |

The app adds no custom fields to stock DocTypes. It requires Frappe, ERPNext and HRMS (`required_apps` in `hooks.py`).

## How a journey flows

1. **Plan.** A Journey Plan names the customer, travellers, destinations, transport legs and accommodation. [Risk-scored journey plan](./workflows/risk-scored-journey-plan.md)
2. **Score.** Submitting it creates a Risk Assessment: destination score (60%) and traveller score (40%), mapped to Low, Moderate, Medium, High or Extreme using the thresholds in the Travel Policy.
3. **Approve.** The Journey Approval workflow routes it by risk rating, if you import it. [Risk-tiered approval](./workflows/risk-tiered-approval.md)
4. **Track.** Travellers check in; zones are tested; overdue check-ins and SOS calls alert the TRM Manager and Security Officer roles. [Scheduled check-ins and geofences](./workflows/scheduled-check-ins-and-geofences.md), [Overdue check-in escalation and SOS](./workflows/overdue-check-in-escalation-and-sos.md)
5. **Respond and review.** Incident Reports, the Incident Management workflow, then a review task and corrective actions when the journey completes. [Incident management and post-journey review](./workflows/incident-management-and-post-journey-review.md)

## Who uses it

| Role | Typical work |
|---|---|
| TRM Manager | Runs the programme: approvals, incidents, vendors, briefings, reports |
| Journey Security Officer | Operations: Command Center, check-in follow-up, workflow steps |
| Security Officer | Destination profiles, vendors, incident handling (the role the code notifies) |
| Journey Manager | Plans journeys; first approver |
| Journey HR Manager | Traveler Profiles; Training Compliance |
| Journey Executive | Read-only oversight; Compliance Dashboard |
| Traveler | The portal user (no DocType permissions) |

Exact rights per DocType: [Roles and permissions](./getting-started/roles-and-permissions.md).

## Read this first: known issues

The documentation was written against the source and a sandbox site (Frappe 16.26.3). Several defects were found. The ones that change how you operate the app:

- `tracking._user_has_journey_access` calls `frappe.has_role`, which does not exist in this Frappe version, so for every user except Administrator the check-in, tracking and SOS methods raise `AttributeError`, and the Command Center alerts and portal Journey Detail do not load.
- The 15-minute `check_overdue_checkins` job fails (`Unknown column 'grace_period_minutes'`) and, with Create Log off, leaves no trace.
- The daily expiring-journeys job fails (`Unknown column 'end_date'`).
- The default Mock risk provider overwrites destination scores with random values every day.
- A Journey Plan has three independent status fields; features read different ones.
- Most traveller portal pages request fields that do not exist; the SOS page sends no journey name.
- The Compliance Dashboard's Overdue Check-ins and Incident Rate cards are always 0, and Open Incidents is 0 by construction.

Each is explained with its exact message and remedy in [Troubleshooting](./administration/troubleshooting.md#known-issues-verified-on-the-sandbox).

## Where to go next

| I want to | Go to |
|---|---|
| Install and configure the app | [Getting started](./getting-started/README.md) |
| Run a business process | [Workflows](./workflows/README.md) |
| Look up a DocType field | [Reference](./reference/README.md) |
| Understand a report | [Reports](./reports/README.md) |
| Operate and troubleshoot | [Administration](./administration/README.md) |
| Extend or debug the code | [Developer guide](./developer/README.md) |

The sandbox screenshots use fictional customers (prefixed `DOCS`) and masked names.
