---
title: Maintenance
order: 310
---

A [Maintenance Task](../reference/maintenance-task.md) records a repair or fault in a guest room or a public area and follows it from report to completion and verification. Tasks are created in Desk by the front desk, housekeeping or maintenance team, or automatically from a [Housekeeping](housekeeping.md) task that found an issue.

**Goal:** every fault is recorded once, assigned to a person, repaired, and the room goes back to housekeeping when the work is done.

**Who can do it:** Hotel Manager (full access, including delete), Maintenance (read, write, create), and Housekeeping and Front Desk (read and create). See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Before you start

- The room must exist as a [Hotel Room](../reference/hotel-room.md), or the area as a [Public Area](../reference/public-area.md). If neither applies, type a location in **Location Description**.
- To keep a room from being sold while it is repaired, put the room in maintenance first (step 4).

## Steps

### 1. Report a fault in Desk

1. Open `/desk/maintenance-task` and click **Add Maintenance Task**.
2. **Issue Details:** type the **Issue Description**, choose the **Issue Type** (Plumbing, Electrical, HVAC, Furniture, Fixtures, Appliances, Structural, Painting, Cleaning Deep, Pest Control or Other) and the **Priority** (Low, Medium, High, Urgent or Emergency).
3. Choose the **Room**, or the **Public Area**, or type a **Location Description**. At least one is required.
4. **Source:** **Reported By** and **Reported Date** are filled in; tick **Guest Reported** when a guest raised it.
5. Save. The status is **Open**.

![Maintenance Task list showing the sample tasks with status and priority](../images/maintenance-task-01-list.png)

### 2. Assign the work

1. In **Assignment**, choose **Assigned To** (a user) and a **Target Completion Date**, and set **Status** to **Assigned**. The **Assigned Date** is recorded when the status becomes Assigned.
2. When the work starts set **Status** to **In Progress**; **Started At** is recorded. Use **On Hold** while waiting for parts.
3. Use **Work Details** to record the **Work Description** and **Parts/Materials Used**, and **Cost & Materials** for the **Cost Estimate**, **Actual Cost**, a **Stock Entry** for materials, and an **External Vendor** (Supplier) when the work is outsourced.

### 3. Complete and verify

1. Set **Status** to **Completed**. **Completed At** is recorded and **Actual Duration (hours)** is calculated from **Started At** to **Completed At**.
2. A manager reviews the work and sets **Status** to **Verified**. The system ticks **Is Verified** and records **Verified By** and **Verification Date**; add **Verification Notes**.

![A completed maintenance task for a room plumbing repair with the work description, costs and verification](../images/maintenance-task-02-form.png)

### 4. Take a room out of service and back

Open the room in Desk (`/desk/hotel-room`) and click **Mark for Maintenance** with a reason. The room status becomes **Maintenance** and the room cannot be sold (see [Rooms and room status](rooms-and-room-status.md)). A Maintenance Task alone does not change the room status.

When a task for the room is set to **Completed** and no other task for that room is still open (Open, Assigned, In Progress or On Hold) and the room's status is **Maintenance**, the system sets the room to **Available** with housekeeping status **Dirty** and shows `Room {room} taken out of maintenance. Housekeeping required.` The room then needs a cleaning task (see [Housekeeping](housekeeping.md)).

### 5. Maintenance reported by housekeeping

On a housekeeping task (`/Hotel/housekeeping/<task id>`) the housekeeper writes **Issues Found** and ticks **Follow-up required**. When the task is saved, the system creates a Maintenance Task:

- Issue type **Other**, status **Open**, and a link back to the housekeeping task in **Housekeeping Reference**.
- Priority **High** when the issue text contains the word "urgent", otherwise **Medium**.
- The housekeeping task shows the linked task in **Maintenance Task** and the message `Maintenance task {name} created for issues found`.

Open the new task in Desk, then assign and complete it as in steps 2 and 3. This works only while **Auto-create Maintenance Task from Issues** is ticked in [Housekeeping Settings](../reference/housekeeping-settings.md), and only once per housekeeping task.

![A maintenance task created automatically from a housekeeping task, showing the housekeeping reference](../images/maintenance-task-03-from-housekeeping.png)

## What the system does

- The task title is the first 100 characters of the issue description.
- Timestamps follow the status: Assigned sets the assigned date, In Progress the start, Completed the completion time and Verified the verification date, flag and user.
- Open tasks (Open, Assigned, In Progress, On Hold), tasks completed on the day and their cost feed the maintenance block of the [Daily operations report](daily-operations-report.md).

## Verify

- The task shows the status you expect in the list.
- For a completed room task the room shows housekeeping status **Dirty** and status **Available** on the **Room Status** tab of Housekeeping.
- For an automatic task, the housekeeping task's **Maintenance Task** field holds the new task ID.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| `Please specify a Room, Public Area, or Location Description` | Fill at least one of the three location fields. |
| Only one maintenance task exists for a housekeeping task | A housekeeping task creates at most one maintenance task. Edit the linked task instead. |
| A new maintenance task is not created from housekeeping | **Follow-up Required** is not ticked, **Issues Found** is empty, or **Auto-create Maintenance Task from Issues** is off in Housekeeping Settings. |
| The room is still in **Maintenance** after completion | Another task for the same room is still open; complete or cancel it. |

See also [Maintenance Task](../reference/maintenance-task.md), [Housekeeping](housekeeping.md) and [Hotel Room](../reference/hotel-room.md).
