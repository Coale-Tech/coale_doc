---
title: Housekeeping
order: 300
---

Housekeeping keeps rooms and public areas clean and ready to sell. This page covers the **Housekeeping Management** page in the Hotel web app: creating and assigning tasks, doing the work with a checklist, supervisor verification, the room status board, the schedule, supplies and the settings that make tasks appear on their own.

**Goal:** every dirty room and every due public area has a task, the right person does it, and a supervisor signs it off before the room is sold again.

**Who can do it:** users with the Housekeeping, Housekeeping Manager, Housekeeping Supervisor or Housekeeping Staff role see every task; Hotel Manager and System Manager also see every task. Other users see only tasks assigned to them. Assigning is open to the housekeeping, front desk (Front Desk, Front Desk User, Hotel Reception, Hotel Manager) and manager roles (Hotel Manager, Accounts Manager, Restaurant Manager). Only a Housekeeping Supervisor, Hotel Manager or System Manager edits a task after it is completed. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Before you start

- Create at least one [Housekeeping Zone](../reference/housekeeping-zone.md) for each floor so that tasks get a zone and, for most task types, an assignee.
- Add the shared spaces as [Public Areas](../reference/public-area.md).
- Create [Housekeeping Checklist Templates](../reference/housekeeping-checklist-template.md) for the task types you use. One template per task type and location type can be the default.
- Review the [Housekeeping Settings](../reference/housekeeping-settings.md) (step 9).

## Steps

### 1. Open Housekeeping

Open **Rooms > Housekeeping** (`/Hotel/housekeeping`). The page has six tabs: **Tasks**, **Pending Verification**, **Schedule**, **Room Status**, **Stock Balance** and **Settings**.

The **Tasks** tab opens with the task statistics (Total, Completed Today, Pending, Overdue), a search box ("Search tasks by room, type, or assignee…"), the filters Status (default **Pending**), task type and priority, and the buttons **New Task**, **Daily Tasks**, **Export** and **Refresh**. The table lists Room, Task Type, Status, Priority, Assigned To, Date, Time and the row actions **Assign**, **Start** and **View**.

![Housekeeping Tasks tab filtered to the sample tasks](../images/housekeeping-01-tasks.png)

The statistics cards count all tasks of the hotel, not only those in the table.

### 2. Create a task

1. Click **New Task** (`/Hotel/housekeeping/new`).
2. **Location:** choose **Location Type** Room or Public Area, then the room or area. The zone is filled in from the floor.
3. **Task Information:** choose **Task Type**, **Priority**, **Status**, the scheduled date and time and the estimated duration.
4. **Assignment:** choose **Assigned To** (a user) and **Assigned By**.
5. **Task Details:** add a description and special instructions. Tick **Quality Check Required** when a quality check is wanted, and set **Room Status Before**.
6. Click **Create Task**.

![New housekeeping task form with location, task information and assignment sections](../images/housekeeping-04-new-task.png)

If no active zone covers the room's floor, the system saves the task without an assignee and shows `No active Housekeeping Zone covers floor {floor}. Task was created without an assignee — set a zone for this floor to enable auto-assignment.` Assign the task by hand (step 3) or add the floor to a zone.

### 3. Assign a task

1. In the Tasks table click **Assign** on a Pending task.
2. Enter the e-mail of the user in **Assignee Email** and confirm.

![Assign dialog asking for the assignee e-mail](../images/housekeeping-02-assign-dialog.png)

The status changes from Pending to Assigned, and the assignment date and assigner are recorded. The message is `Task {name} assigned to {user}`.

### 4. Create the daily tasks

1. Click **Daily Tasks**.
2. Read the confirmation ("This will create daily cleaning tasks for occupied rooms for {date}.") and click **Create Tasks**.

![Create Daily Tasks dialog](../images/housekeeping-03-daily-tasks-dialog.png)

The system creates a Daily Cleaning task for every occupied or partly occupied room that does not already have an open Daily Cleaning task for that day. The tasks are marked as automatically assigned with the source "Daily Schedule". When **Auto-create Daily Tasks** is on in the settings, the same thing happens once a day without you (see "What the system does").

### 5. Do the work

1. The assigned housekeeper clicks **Start** in the table, or opens the task with **View** (`/Hotel/housekeeping/<task id>`) and clicks **Start Task**. The status becomes In Progress and the start time is recorded (`Task {name} started`).
2. The task page shows Task Status, Task Information, the **Checklist** with a progress count such as "3/3 items completed", **Supplies Used** and **Issues & Notes**.
3. Tick each checklist step. The system records who ticked it and when.
4. Record any damage or fault in **Issues Found**. Tick **Follow-up Required** to send it to maintenance (see [Maintenance](maintenance.md)).
5. Click **Complete Task**. A dialog asks "Did the task pass quality control?"; choose **QC Passed** or **QC Failed**. Mandatory checklist steps must all be ticked or you see `Cannot complete task — mandatory checklist items still open: {items}`.

![Housekeeping task detail with status, task information, checklist and verification details](../images/housekeeping-05-task-detail.png)

The checklist comes from the template you chose, or from the default template for the task type and location type.

### 6. Verify the work

When supervisor verification applies to the task type, a completed task moves to **Pending Verification** and appears on the **Pending Verification** tab.

1. A supervisor or manager opens the task.
2. Optionally type notes in **Add Verification Notes** (shown while the task is Pending Verification).
3. Click **Verify & Approve** to pass it: the status becomes Verified. Click **Reject** to fail it: the task goes back to In Progress with verification status Failed and its completion time is cleared, so the housekeeper redoes it. The notes are saved with either result.

You cannot verify a task that is assigned to you; another supervisor or a manager must do it.

### 7. Check room status and the schedule

1. Open the **Room Status** tab. The cards count Total Rooms, Clean, Dirty, In Progress, Occupied and Maintenance. Search, filter by room type or status, and switch between **Grid**, **List** and **Floor** views. Each room shows its room status and a housekeeping status badge.

   ![Room Status tab in grid view](../images/housekeeping-07-room-status.png)

2. Open the **Schedule** tab to see tasks by day. Use **Previous**, **Today** and **Next**, pick a date, and switch between **Timeline**, **Rooms** and **Staff** views. **New Task** and **Export** are also here.

   ![Schedule tab timeline](../images/housekeeping-08-schedule.png)

### 8. Supplies and stock

The **Stock Balance** tab is headed with the housekeeping warehouse set in [Hotel Settings](../reference/hotel-settings.md) and shows its stock in four sub-tabs: **Stock Balances**, **Material Requests**, **Material Issues** and **Request Restock**, with cards for Total Items, Out of Stock, Low Stock and In Stock. When the warehouse is not set the tab reads "Not configured in Hotel Settings".

- **Issue supplies to a task:** on the task, add the items and quantities taken. The system creates a Material Issue Stock Entry from the warehouse and writes a line such as "SE {name}: item x qty" into **Supplies Used**. The warehouse is the one passed in, otherwise the housekeeping warehouse in Hotel Settings, otherwise **Default Supplies Warehouse (Source)** in Housekeeping Settings. You need a housekeeping, front desk, manager or inventory role.
- **Restock the housekeeping warehouse:** use **Request Restock**, or create a [Cleaning Supplies](../reference/cleaning-supplies.md) request in Desk (`/desk/cleaning-supplies`). Submitting a request of type Request creates a Material Request for the stores team.

### 9. Staff and settings

- **Settings tab:** open **Housekeeping > Settings** (`/Hotel/housekeeping/settings`). Change the options and click **Save Settings**.

  ![Housekeeping settings page](../images/housekeeping-09-settings.png)

  | Section | Options |
  |---|---|
  | Automatic Task Creation | Auto-create Checkout Tasks, Auto-create Daily Tasks, Short-stay Checkout Cleaning Only, Daily Task Creation Time, Default Checkout Task Type |
  | Priority Settings | Same-day Reservation (default Urgent), Next-day Reservation (High), Default Priority (Medium), Default Duration (30 minutes) |
  | Supervisor Verification | Enable Supervisor Verification, Auto-close After Verification, Verification Required For (task types), Verification Reminder (hours, default 2) |
  | Warehouse & Accounts | The supplies warehouse, expense account and cost center |

  The same record is the Desk form [Housekeeping Settings](../reference/housekeeping-settings.md).

- **Staff page:** open **Admin > Staff Management** (`/Hotel/housekeeping/staff`). It has the tabs **Employees** (Staff), **Shift Management** and **Settings**. The employee directory has a search box, department and status filters and the buttons **Add Employee**, **Export** and **Refresh**. It reads and writes the standard Employee records.

### 10. Zones, floors and public areas

Zones and public areas are set up in Desk:

1. Open `/desk/housekeeping-zone` and create a zone with a code, the floors it covers and the assigned housekeeper. Saving shows the coverage counts (rooms on those floors and public areas in the zone). A floor can be in only one active zone; if it is already in another zone you see an orange note `Floor {floor} is also assigned to zone {zone}`.
2. Open `/desk/public-area`, create the area, choose its zone and cleaning frequency (Multiple Daily every 4 hours, Daily 24, Every 2 Days 48, Weekly 168, As Needed none). The area shows **Clean**, **Due** or **Overdue**, and the hourly job creates a Public Area Cleaning task for areas that are due.

## What the system does

- **At check-out:** a Checkout Cleaning task (or the type chosen in **Default Checkout Task Type**) is created for the room, once per room and day, when **Auto-create Checkout Tasks** is on. Its priority is Urgent (same-day reservation), High (next-day reservation) or the default priority, and its duration is **Default Duration**.
- **Every morning:** the hourly job creates the daily room tasks and the public area tasks once a day, at or after **Daily Task Creation Time** (default 06:00), when **Auto-create Daily Tasks** is on.
- **When a task is completed or verified:** the room's housekeeping status becomes **Clean** and its last cleaned time is updated for Daily, Checkout, Deep Cleaning and Turndown tasks; for a public area the area is marked as cleaned.
- **Locked tasks:** once a task is Completed, Pending Verification, Verified or Cancelled, only a Housekeeping Supervisor, Hotel Manager or System Manager can change its issues, instructions, supplies or checklist: `This task is {status} and can no longer be edited.`
- **Reminders:** each day, Hotel Manager users receive a notification for tasks that have been Pending Verification longer than **Verification Reminder (hours)**.
- **Issues found:** a task with **Follow-up Required** and text in **Issues Found** creates a [Maintenance Task](../reference/maintenance-task.md) automatically.

## Verify

- The task shows the expected status in the table (filter **Status** to see Assigned, In Progress or Pending Verification).
- After completion or verification, the room appears as Clean on the **Room Status** tab.
- The **Task Information** panel shows the assignee, start and completion times and the calculated duration.

## Common errors and fixes

| Message | Cause and fix |
|---|---|
| `Room is required when Location Type is Room` | Choose the room, or switch **Location Type** to Public Area. |
| `Public Area is required when Location Type is Public Area` | Choose the area. |
| `Hotel Room {room} does not exist` / `Public Area {area} does not exist` | The record was deleted or mistyped; pick it again. |
| `No active Housekeeping Zone covers floor {floor}...` | Add the floor to an active zone, or assign the task by hand. |
| `Cannot complete task — mandatory checklist items still open: {items}` | Tick the listed checklist steps first. |
| `Task {name} is {status} and cannot be {action}.` | The task is already completed, verified or cancelled. |
| `Only completed tasks can be verified` | Complete the task before verifying it. |
| `Only a Supervisor or Manager can verify housekeeping tasks.` | Ask a Housekeeping Supervisor or Hotel Manager. |
| `You cannot verify a task that was assigned to you. Please ask a supervisor.` | A different supervisor must verify it. |
| `This task is {status} and can no longer be edited.` | Locked after completion; a supervisor or manager can still edit it. |
| `You need one of these roles to do this: {roles}` | Your user lacks a role allowed to assign tasks or issue supplies. |
| `Task {name} is {status} and cannot accept new supply issues.` | Supplies can be issued only while the task is open. |
| `Insufficient stock for {item} in {warehouse}. Available: {a}, Required: {r}` | Restock the warehouse or reduce the quantity. |

See also [Housekeeping Task](../reference/housekeeping-task.md), [Maintenance](maintenance.md), [Rooms and room status](rooms-and-room-status.md), [Check-out and folio invoicing](check-out-and-folio-invoicing.md) and [Scheduled jobs](../administration/scheduled-jobs.md).
