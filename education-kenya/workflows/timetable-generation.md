---
title: Timetable generation
order: 130
---

This workflow builds the school's weekly timetable for an Academic Term automatically, lets you fix the lessons that could not be placed, and then publishes the result as dated **Course Schedule** records for the whole term. Teachers and classes then see their lessons in the normal Education schedule, and you can print a timetable for any class or teacher.

## Goal

A **Published** Timetable Run for the term, with every required lesson placed, Course Schedules created for each teaching day, and printed timetables for classes and teachers.

## Before you start

| Need | Detail |
|---|---|
| Role | Academic Admin. Generating and publishing are restricted to this role (Head Teacher and Instructor can only view and print). |
| Academic Term | With valid start and end dates. |
| Student Groups | One per class, not disabled, in the term's Academic Year. |
| Rooms | At least the Rooms you want the generator to use. |
| Instructors | Each assigned teacher exists as an Instructor. |
| A queue worker | **Generate** runs as a background job. If no worker is running it stays queued. |

## Steps

### 1. Define the weekly periods

Go to **Education → Timetabling → Timetable Period** (`/desk/timetable-period`) and create one record per teaching slot and day, for example Monday 08:00-08:40. Tick **Is Break** for breaks and lunch: the generator never schedules in them, nor in a period that overlaps one. Two periods cannot start at the same time on the same day.

![Timetable Period list with Monday to Friday periods and the break](../images/timetable-setup-01-period-list.png)

### 2. Record teacher availability

Under **Timetable Availability** add a row for each period in which an Instructor cannot teach, with type **Time Off** or **Do Not Schedule**. Both block the period. Instructors may add their own rows; the Academic Admin may add anyone's.

![Timetable Availability list](../images/timetable-setup-03-availability-list.png)

### 3. Enter the lesson requirements

Under **Timetable Requirement** add one row per class and subject: **Student Group**, **Course**, **Instructor**, **Lessons Per Week**, **Max Per Day**, and optionally a fixed **Room** (for example the science laboratory). Leave the room empty to let the generator choose.

![Timetable Requirement list](../images/timetable-setup-04-requirement-list.png)

![A Timetable Requirement with a fixed room](../images/timetable-setup-05-requirement-form.png)

Field-by-field details: [Timetable Period, Availability and Requirement](../reference/timetable-setup.md).

### 4. Create a Timetable Run

1. Go to **Education → Timetabling → Timetable Run** and choose **Add Timetable Run**.
2. Pick the **Academic Term**. Leave **Max Backtracks** at 1000 unless a hard timetable needs more searching.
3. Save. The run is an empty **Draft**.

![Timetable Run list](../images/timetable-run-00-list.png)

### 5. Generate

Choose **Generate**. The message `Timetable generation queued` appears and a background job places every lesson. Reload the run after a moment: the **Status** is **Generated**, **Generated On** is filled, and the **Slots** table lists the placed lessons.

The generator places lessons so that no teacher, room or class is in two overlapping periods, no teacher is placed in a blocked period, and no requirement has more than **Max Per Day** lessons on one day.

![A Generated run with slots and the Conflicts, Print Class / Teacher and Generate buttons](../images/timetable-run-01-generated-top.png)

### 6. Fix conflicts

If some lessons could not be placed the **Conflicts** table lists one row per unplaced lesson and **Publish** is not offered. Choose **Conflicts** to open the [Timetable Conflicts](../reports/timetable-conflicts.md) report for the run, then change the setup: add periods, reduce lessons per week, free the teacher's availability or add a room. Then choose **Generate** again.

![A Generated run with two conflicts and no Publish button](../images/timetable-run-03-generated-with-conflicts.png)

![The Conflicts table with two unplaced lessons](../images/timetable-run-04-conflicts-table.png)

### 7. Publish

When the run has no conflicts, choose **Publish** and confirm `Replace prior unlinked timetable schedules for this term?`. The app creates one Course Schedule for every slot on every matching weekday between the term's start and end dates and sets the run to **Published**. It also removes Course Schedules from an earlier Published run for the same term. Publishing can take some time for a full school.

![A Published run: only Conflicts and Print Class / Teacher remain](../images/timetable-run-05-published.png)

### 8. Print timetables

Choose **Print Class / Teacher** on the run, pick a **Student Group** or an **Instructor** and the print preview opens in the **Timetable** format. Before publishing, the printout carries the banner `Draft weekly plan — not published`.

![Timetable print for a class](../images/timetable-generation-06-print-grade-4.png)

## What happens in the background

- `Generate` queues `frappe_education_kenya.timetable._generate` on the long queue; one job per run, so a second click does not start a duplicate. If generation raises an error, the run shows **Failed** with `Generation failed. Ask an Academic Admin to review the Error Log and regenerate.`
- `Publish` checks that nothing it depends on has changed since generation. If periods, availability, rooms or requirements were edited, it stops and asks you to regenerate.
- Published Course Schedules carry the run in their **Timetable Run** field, and cannot be edited or deleted by hand: `Published timetable schedules can only be replaced by Publish`. Publish a new run to change them.

## How to check it worked

1. The run's **Status** is **Published** and there are no rows in **Conflicts**.
2. Open **Education → Course Schedule**: schedules named `EDU-CSH-…` exist for each teaching day of the term. In the sandbox, 30 weekly slots over the term produced 480 Course Schedules.
3. Print a class timetable and check the banner is gone and `Unplaced lessons` is absent.

![Course Schedule list created by publishing](../images/timetable-generation-05-course-schedule-list.png)

## Common problems

| Message | Meaning and fix |
|---|---|
| `No timetable requirements exist for this term's student groups` | Add requirements for non-disabled Student Groups of the term's academic year. |
| `Published runs cannot be regenerated; create a new run` | Create a new run for the term and generate that. |
| `Generate the timetable before publishing` | Generate first. |
| `Resolve all unplaced lessons before publishing` | Clear every conflict, then regenerate. |
| `Scheduling inputs changed; regenerate this run before publishing` (or the two similar messages) | Something in the setup changed. Generate again. |
| `Academic Term requires a valid start and end date` | Fill the term's dates. |
| `Select a valid day and an end time after the start time` | Check the period's day and times. |
| `Day must be unique` | A period already starts at that time on that day. |
| `Availability day must match its period` | The availability day differs from the period's day. |
| `Lesson counts and daily limits must be positive integers` | Use whole numbers above zero. |
| `Published timetable runs cannot be deleted` | Keep the run, or publish a replacement. |

> **Unverified:** the **Generate** button was not clicked because the sandbox has no queue worker; the generator function was run directly and its result reviewed on the run form. The **Failed** status and the message `Cannot replace linked Course Schedules: ...` (shown if an old schedule is linked to other records) were not triggered. Generation and publishing were done as a user holding every role.

## Related pages

- [Timetable Period, Availability and Requirement](../reference/timetable-setup.md)
- [Timetable Run](../reference/timetable-run.md)
- [Timetable Conflicts report](../reports/timetable-conflicts.md)
- [Scheme, lesson and exam planning](scheme-lesson-and-exam-planning.md)
