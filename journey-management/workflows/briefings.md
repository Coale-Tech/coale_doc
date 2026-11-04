---
title: Briefings and Training
order: 80
---

Travellers are meant to read the destination or topic briefing before they go and acknowledge it, and the security team is meant to have completed travel-security training. This page covers the Traveler Briefing (the content), the Briefing Assignment (who must read it) and the Training Compliance report, and states plainly what is and is not automated.

## Goal

- Publish briefing content once and assign it to the people on a journey.
- Track acknowledgement, and report the rate on the Compliance Dashboard.
- Check training status of staff with the Training Compliance report.

## Prerequisites

| Task | Roles |
|---|---|
| Create Traveler Briefings | TRM Manager, System Manager (read, write, create, delete); Journey Security Officer, Journey Manager, Journey HR Manager, Journey Executive can read |
| Create Briefing Assignments | TRM Manager (read, write, create), System Manager; Journey Security Officer can read and write but not create; Journey Manager can read |
| Training Compliance report | Journey HR Manager, TRM Manager |

You also need the Journey Plan and a **Contact** for each person who must read the briefing (the same Contact that is linked in the plan's *Client Travelers* table and, for portal sign-in, to a User; see [Traveller portal access](../getting-started/traveller-portal-access.md)).

## Steps

### 1. Write the briefing

**Journey Management → Traveler Briefing → Add Traveler Briefing** (`/app/traveler-briefing/new`). The record is named after its **Title**.

![Traveler Briefing form](../images/traveler-briefing-01-form.png)

| Field | Notes |
|---|---|
| Title (required) | Becomes the record name; must be unique |
| Country | Link to Country |
| Risk Level | All, Low, Moderate, Medium, High, Extreme |
| Topic | General, Security, Health, Cultural, Legal, Emergency Procedures |
| Content | Rich text |
| Attachment | A file (for example a PDF) |

Country, Risk Level and Topic are descriptive only: no code selects briefings by them. They help you filter the list.

![Traveler Briefing list](../images/traveler-briefing-03-list.png)

### 2. Assign it

**Journey Management → Briefing Assignment → Add Briefing Assignment** (`/app/briefing-assignment/new`). Naming series `JG-BA-.YYYY.-.#####`.

![Briefing Assignment form](../images/briefing-assignment-01-form.png)

| Field | Notes |
|---|---|
| Journey Plan (required) | The journey |
| Traveler Briefing (required) | The briefing |
| Assigned To | Link to Contact |
| Acknowledged | Tick when the person confirms they read it |
| Acknowledged On | Read-only; filled automatically with the current time when you save with *Acknowledged* ticked and no time yet |

![Briefing Assignment list](../images/briefing-assignment-03-list.png)

Nothing creates assignments for you: no code assigns a briefing when a journey is submitted or when a destination has a high rating. Each assignment is made by hand (or by data import).

### 3. Record acknowledgement

A person with write permission (TRM Manager, Journey Security Officer or System Manager) opens the assignment and ticks **Acknowledged**. The save sets **Acknowledged On**.

The portal page **Briefings** (`/journeyguard/briefings`) is meant to let the traveller do this, but it cannot work today: it queries fields that do not exist (`briefing`, `status`, `contact`) and the Traveler role has no permission on these DocTypes. It shows the empty state **No briefings assigned**. See [Traveller portal use](./traveller-portal.md).

![Portal briefings (empty state)](../images/portal-desktop-03-briefings.png)

### 4. Monitor

- The Compliance Dashboard card **Briefing Acknowledgement Rate** = acknowledged assignments / all assignments; see [TRM Command Center and Compliance Dashboard](./command-center-and-compliance-dashboard.md).
- The Journey Plan has a **Briefing Acknowledged** field. It is not read or written by any code; do not rely on it.

### 5. Training compliance

The [Training Compliance](../reports/training-compliance.md) report lists employees enrolled in HRMS **Training Events** whose name suggests travel, security or risk training, with enrolment status and attendance. Run it from **Reports** in the workspace or `/app/query-report/Training Compliance`. It reads HRMS data only; Journey Management has no training DocType of its own.

![Training Compliance report](../images/training-compliance-01-report.png)

## What happens in the background

Only one hook: `BriefingAssignment.validate` stamps `acknowledged_on`. There is no notification, reminder or scheduled job for briefings.

## Verify

- Create an assignment, tick Acknowledged, save: **Acknowledged On** is filled.
- The dashboard rate changes after the next refresh (60 seconds).

## Common errors and fixes

| Symptom | Cause | Fix |
|---|---|---|
| Acknowledgement rate is 0 | No assignment has *Acknowledged* ticked, or none exist (the denominator is then 1) | Tick it on the assignments |
| The traveller cannot acknowledge in the portal | Known issue (field names, permissions) | Tick it in Desk |
| Journey Security Officer cannot create assignments | The role has read and write only | Use TRM Manager |
| Duplicate title | Title is the name | Use a distinct title (for example include the country and year) |

## Related pages

- [Reference index](../reference/README.md)
- [Traveler Briefing](../reference/traveler-briefing.md) · [Briefing Assignment](../reference/briefing-assignment.md)
- [Training Compliance](../reports/training-compliance.md)
