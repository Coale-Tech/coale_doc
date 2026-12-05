---
title: Timetable Period, Availability and Requirement
order: 330
---

Three DocTypes hold the inputs the timetable generator reads: **Timetable Period** (the bell schedule), **Timetable Availability** (when an Instructor cannot be scheduled) and **Timetable Requirement** (how many lessons each Student Group needs per week for each Course). They are all edited by the Academic Admin, with one exception: an Instructor may maintain their own availability. Generation itself is on the [Timetable Run](timetable-run.md) page.

All three are found under **Education → Timetabling**.

## Timetable Period

One row per teaching slot of the weekly grid, for example *Monday 08:00-08:40*. A break is a period with **Is Break** ticked; the generator never schedules a lesson in a break, nor in any period that overlaps one.

![Timetable Period list with Monday to Friday periods, including the 09:20-09:40 break](../images/timetable-setup-01-period-list.png)

![Timetable Period form for the Monday 09:20-09:40 break](../images/timetable-setup-02-period-form.png)

Open it at `/desk/timetable-period`.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Day | `day` | Select | Yes | `Mon`, `Tue`, `Wed`, `Thu`, `Fri`, `Sat`, `Sun`. List column. |
| Start Time | `start_time` | Time | Yes | List column. |
| End Time | `end_time` | Time | Yes | Must be later than the start time. List column. |
| Is Break | `is_break` | Check |  | Default off. Breaks and anything overlapping them are excluded from scheduling. List column. |

- Named `EDK-TT-PERIOD-{#####}`. Not submittable. Changes are tracked.
- Behind the scenes the app adds a unique index on day and start time, so you cannot create two periods that start at the same time on the same day. The form then reports `Day must be unique`.
- Validation message: `Select a valid day and an end time after the start time`.

## Timetable Availability

A row blocks one Instructor in one Period. **Time Off** and **Do Not Schedule** are both hard blocks: the generator treats them identically and never places a lesson for that Instructor in that period. The distinction is only a label for people reading the list.

![Timetable Availability list with four rows for three instructors](../images/timetable-setup-03-availability-list.png)

![Timetable Availability form: Time Off for an instructor on Friday](../images/timetable-setup-06-availability-form.png)

Open it at `/desk/timetable-availability`.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Instructor | `instructor` | Link → Instructor | Yes | List column. |
| Day | `day` | Select | Yes | `Mon` to `Sun`. Must be the same day as the chosen Period. List column. |
| Period | `period` | Link → Timetable Period | Yes | List column. |
| Type | `type` | Select | Yes | `Time Off` or `Do Not Schedule`. List column. |

- Named `EDK-TT-AVAILABILITY-{#####}`. Not submittable. Changes are tracked.
- Validation messages: `Availability day must match its period`; and, for a non-manager, `You may only change your own instructor availability`.

## Timetable Requirement

One row says: *this Student Group has this Course with this Instructor this many times a week*. Optionally it fixes a Room.

![Timetable Requirement list: Grade 4, 6 and 7 Blue for Mathematics, English, Kiswahili and Integrated Science](../images/timetable-setup-04-requirement-list.png)

![Timetable Requirement form for Grade 7 Blue Integrated Science, two lessons per week in the Science Lab](../images/timetable-setup-05-requirement-form.png)

Open it at `/desk/timetable-requirement`.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Student Group | `student_group` | Link → Student Group | Yes | A disabled group cannot be scheduled. List column. |
| Course | `course` | Link → Course | Yes | If the Student Group is course-based, this must be the group's Course. List column. |
| Instructor | `instructor` | Link → Instructor | Yes | List column. |
| Lessons Per Week | `lessons_per_week` | Int | Yes | Default 1. Must be a positive whole number. List column. |
| Max Per Day | `max_per_day` | Int | Yes | Default 1. The most lessons of this requirement on any one day. Must be a positive whole number. |
| Room | `room` | Link → Room |  | Leave blank to let the generator allocate any free Room. If set, every lesson of the requirement uses this Room. |

- Named `EDK-TT-REQUIREMENT-{#####}`. Not submittable. Changes are tracked.
- Validation messages: `Lesson counts and daily limits must be positive integers`; `A disabled Student Group cannot be scheduled`; `Course must match the course-based Student Group`.
- A Requirement that appears in any Timetable Run's slots or conflicts cannot be deleted (Frappe's "linked with" error).

## Permissions

| Role | Period | Availability | Requirement |
|---|---|---|---|
| Academic Admin | Read, write, create, delete, export, report, print | Read, write, create, delete, export, report, print | Read, write, create, delete, export, report, print |
| Head Teacher | Read, report, print | Read, report, print | Read, report, print |
| Instructor | Read, report, print | Read, write, create, delete (own rows only), report, print | Read, report, print |

An Instructor's availability rights are narrowed by `timetable.availability_permission`: they may create, change or delete only rows for the Instructor whose Employee record is linked to their user. Anything else is refused with `You may only change your own instructor availability`. Managers (Academic Admin, System Manager) may edit anyone's.

## What the generator reads

When a run is generated for an Academic Term it uses:

1. every Timetable Requirement whose Student Group is not disabled and belongs to that term's Academic Year (and, if the group names a term, is that term);
2. every Timetable Period that is not a break and does not overlap one;
3. every Timetable Availability row (as a block);
4. every Room, unless the requirement fixes one.

Changing any of these after generation makes the run **stale**: the run cannot be published until it is regenerated (see [Timetable Run](timetable-run.md)).

> **Unverified:** Instructor edits of their own availability through the browser were not tried; the rule was verified through the Python API only.

## Related pages

- [Timetable generation](../workflows/timetable-generation.md)
- [Timetable Run](timetable-run.md)
- [Timetable Conflicts report](../reports/timetable-conflicts.md)
