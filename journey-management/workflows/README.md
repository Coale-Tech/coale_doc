---
title: Workflows
order: 30
---

One page per business process that the Journey Management code implements, in the order a journey lives: plan and score it, approve it, track it, respond to trouble, review it afterwards. Each page has the goal, prerequisites, numbered steps with the menu path or URL, screenshots, what happens in the background, how to verify, and common errors with fixes (including the known issues found on the sandbox).

| Page | Process | Works today |
|---|---|---|
| [Risk-scored journey plan](./risk-scored-journey-plan.md) | Create a Journey Plan; on submission a Risk Assessment scores it from destination and traveller risk | Yes |
| [Risk-tiered approval](./risk-tiered-approval.md) | The Journey Approval workflow that should route the plan by risk rating | Only after a manual import, and its transition conditions need a submitted risk rating; read the page before using it |
| [Scheduled check-ins and geofences](./scheduled-check-ins-and-geofences.md) | Geofence zones and the check-in call that checks them | Yes for the API and zones; no notification choice by zone |
| [Overdue check-in escalation and SOS](./overdue-check-in-escalation-and-sos.md) | The 15-minute overdue job and the SOS API | The job fails (known issue); SOS API works for Administrator only |
| [Incident management and post-journey review](./incident-management-and-post-journey-review.md) | Incident Report, Incident Management workflow, review ToDo and corrective actions | Yes, with the status caveats on the page |
| [TRM Command Center and Compliance Dashboard](./command-center-and-compliance-dashboard.md) | The two Desk pages for the control room and management | Partly: journey list works, alerts need the `has_role` fix, two cards are always 0 |
| [Traveller portal use](./traveller-portal.md) | The `/journeyguard` front end | Only check-in can work for a non-administrator |
| [Briefings and training](./briefings.md) | Traveler Briefing, Briefing Assignment, Training Compliance | Manual process in Desk |
| [Destination risk intelligence](./destination-risk-intelligence.md) | Destination Risk Profile, the daily sync, the alert webhook | Yes; the default Mock provider overwrites scores daily |
| [Vendor management](./vendor-management.md) | The Approved Vendor register and the Vendor Performance report | Yes, accommodation only |

## How the pieces fit together

1. A [Destination Risk Profile](../reference/destination-risk-profile.md) and a [Traveler Profile](../reference/traveler-profile.md) exist for each place and person.
2. A [Journey Plan](../reference/journey-plan.md) links them; submitting it creates a [Risk Assessment](../reference/risk-assessment.md) and sets the plan's overall risk rating, with weights and thresholds from the [Travel Policy](../reference/travel-policy.md).
3. While the journey is live, check-ins ([Scheduled check-ins and geofences](./scheduled-check-ins-and-geofences.md)) update the plan; the job and the SOS API escalate to the **TRM Manager** and **Security Officer** roles by e-mail and SMS.
4. Incidents are recorded as [Incident Reports](../reference/incident-report.md); when the journey is completed a review task and corrective actions are created.
5. The Command Center, the Compliance Dashboard and the seven [reports](../reports/README.md) read the same records.

## Know before you start

- A Journey Plan has **three independent status fields** (`journey_status`, `approval_status`, `status`) that no code keeps in step; different features read different ones. See [Status Field Model](../developer/status-fields.md).
- The **Journey Approval** and **Incident Management** workflows are fixture files that must be imported; see [Installation](../getting-started/installation.md#5-import-the-workflows).
- The role names used by the workflows are in [Roles and permissions](../getting-started/roles-and-permissions.md).
- The known issues, with the exact error texts, are in [Troubleshooting](../administration/troubleshooting.md#known-issues-verified-on-the-sandbox).
