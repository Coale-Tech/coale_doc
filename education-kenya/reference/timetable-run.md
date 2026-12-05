---
title: Timetable Run
order: 340
---

A **Timetable Run** is one attempt to build the weekly timetable for an Academic Term. The Academic Admin creates an empty run, presses **Generate** to let the app place every required lesson, reviews the slots and any unplaced lessons, and then presses **Publish** to turn the weekly plan into dated Course Schedules for the whole term. The run holds the result in two read-only tables: **Slots** (placed lessons) and **Conflicts** (lessons that could not be placed).

![Timetable Run list with a Published and a Generated run](../images/timetable-run-00-list.png)

![A Generated Timetable Run: status, term, slots table and the Conflicts, Print, Generate buttons](../images/timetable-run-01-generated-top.png)

Open it from **Education → Timetabling → Timetable Run**, or go to `/desk/timetable-run`.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Academic Term | `academic_term` | Link → Academic Term | Yes | The term to schedule. Document title. List column. |
| Status | `status` | Select | Yes | `Draft`, `Generated`, `Published` or `Failed`. Defaults to `Draft`. Read-only; set by Generate and Publish. List column. |
| Max Backtracks | `max_backtracks` | Int | Yes | Default 1000. How hard the generator searches before it gives up on a lesson. Must be a non-negative whole number. |
| Generated On | `generated_on` | Datetime |  | Read-only. Set when generation finishes. List column. |
| Generation Error | `generation_error` | Small Text |  | Read-only. Filled when status is `Failed`. |
| Slots | `slots` | Table → Timetable Slot |  | Read-only. The placed lessons. |
| Conflicts | `conflicts` | Table → Timetable Conflict |  | Read-only. The lessons that could not be placed. |

### Timetable Slot (child table)

One row per placed lesson. A requirement with 3 lessons per week produces 3 rows.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Requirement | `requirement` | Link → Timetable Requirement | Yes | The requirement this lesson satisfies. List column. |
| Period | `period` | Link → Timetable Period | Yes | The chosen period. List column. |
| Room | `room` | Link → Room | Yes | The chosen room. List column. |
| Instructor | `instructor` | Link → Instructor | Yes | Copied from the requirement. List column. |
| Student Group | `student_group` | Link → Student Group | Yes | Copied from the requirement. |
| Course | `course` | Link → Course | Yes | Copied from the requirement. |
| Day | `day` | Select | Yes | Copied from the period. |
| Start Time | `start_time` | Time | Yes | Copied from the period. |
| End Time | `end_time` | Time | Yes | Copied from the period. |

### Timetable Conflict (child table)

One row per lesson that could not be placed.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Requirement | `requirement` | Link → Timetable Requirement | Yes | The requirement that has an unplaced lesson. List column. |
| Reason | `reason` | Small Text | Yes | The text is always `No feasible period/room within availability, resource and daily limits (search bound N).`, where N is the Max Backtracks value. List column. |

The Slots grid on the form shows record IDs for requirement, period and room, and only the first rows without scrolling. For a readable timetable use **Print Class / Teacher** (below).

![The Conflicts table of a run with two unplaced lessons for one requirement](../images/timetable-run-04-conflicts-table.png)

## Naming and type

- Named `EDK-TT-RUN-{#####}`; the document title is the Academic Term. Not submittable. Changes are tracked. Searchable by term and status.
- Links to Academic Term, [Timetable Requirement, Period](timetable-setup.md), Room, Instructor, Student Group and Course. Publishing creates Course Schedule records that point back to the run through a custom field `timetable_run` (see [Custom fields](custom-fields.md)).

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| Academic Admin | Yes | Yes | Yes | Yes | Export, Report, Print |
| Head Teacher | Yes |  |  |  | Report, Print |
| Instructor | Yes |  |  |  | Report, Print |

Generate and Publish additionally require the **Academic Admin** role (a check in the code, `only_for("Academic Admin")`) and write permission on Timetable Run. Head Teachers and Instructors can open runs, run the [Timetable Conflicts](../reports/timetable-conflicts.md) report and print timetables, but cannot generate or publish.

## Buttons on the form

| Button | Shown to | When | What it does |
|---|---|---|---|
| Conflicts | Everyone with access | Always | Opens the [Timetable Conflicts](../reports/timetable-conflicts.md) report filtered to this run. |
| Print Class / Teacher | Everyone with access | Always | Asks for a Student Group or an Instructor and opens the Timetable print preview filtered to it. |
| Generate | Academic Admin | Status is not Published | Queues generation. |
| Publish | Academic Admin | Status is Generated and there are no conflicts | Asks "Replace prior unlinked timetable schedules for this term?" and then publishes. |

## Controller behaviour

### Generate

`Generate` queues the job `frappe_education_kenya.timetable._generate` on the long queue (timeout 1500 seconds, one job per run) and shows `Timetable generation queued`. A queue worker must be running for it to start. The job:

1. refuses a Published run: `Published runs cannot be regenerated; create a new run`;
2. stops with `No timetable requirements exist for this term's student groups` when there is nothing to schedule;
3. builds every lesson of every requirement and places them so that no Instructor, Room or Student Group is in two overlapping periods, no Instructor is placed in a blocked period, and no requirement has more than **Max Per Day** lessons on one day. Lessons with the fewest options are placed first; a quick pass seeds the result and a depth-first search with up to **Max Backtracks** retries repairs what it could not place;
4. replaces the previous Slots and Conflicts, adds one Conflict row per unplaced lesson, sets **Status** to `Generated` and stamps **Generated On**.

If the job raises an error, **Status** becomes `Failed`, **Generation Error** reads `Generation failed. Ask an Academic Admin to review the Error Log and regenerate.` and an Error Log titled `Timetable generation failed` is written. Regenerating is always safe for a Draft, Generated or Failed run.

### Publish

`Publish` runs `timetable.publish`. It succeeds only when the run is **Generated**, has at least one slot and has no Conflicts. Messages and rules:

| Rule | Message |
|---|---|
| Run is already Published | `Timetable already published` (nothing is changed) |
| Run is not Generated | `Generate the timetable before publishing` |
| The run has conflicts | `Resolve all unplaced lessons before publishing` |
| The run has no slots | `An empty timetable cannot be published` |
| The term has no valid start and end dates | `Academic Term requires a valid start and end date` |
| Periods, availability, rooms or requirements changed since generation | `Scheduling inputs changed; regenerate this run before publishing`, `Timetable constraints changed; regenerate before publishing` or `Lesson requirements changed; regenerate before publishing` |
| A weekly slot has no matching weekday inside the term | `The term has no date for one or more weekly slots; regenerate with matching periods` |

On success it:

- creates one **Course Schedule** (Education DocType, naming `EDU-CSH-.YYYY.-`) for every slot on every matching weekday between the term's start and end dates, with the run in `timetable_run`;
- first deletes the Course Schedules of any earlier Published run for the same term, so the new timetable replaces the old one; if any of those schedules is linked to other records it stops with `Cannot replace linked Course Schedules: ...`;
- sets **Status** to `Published` and returns `Timetable published`.

Earlier runs keep the status Published after being replaced; only the newest run's schedules exist.

### Protection

| Rule | Message |
|---|---|
| Saving a run directly in the form after it has content | `Use Generate or Publish to change a timetable run` |
| Creating a run with slots or a non-Draft status | `New timetable runs must be empty drafts` |
| Deleting a Published run | `Published timetable runs cannot be deleted` |
| Editing or deleting a Course Schedule created by a run | `Published timetable schedules can only be replaced by Publish` |

### Print format "Timetable"

A standard print format for Timetable Run. It prints the term and status, a banner `Draft weekly plan — not published` until the run is Published, a table of Day, Start, End, Student Group, Course, Instructor and Room, and the line `Unplaced lessons: N` when conflicts exist. When opened with a `student_group` or `instructor` filter (as the **Print Class / Teacher** button does) it prints only that class or teacher.

![Timetable print preview for the Grade 4 Blue class](../images/timetable-generation-06-print-grade-4.png)

> **Unverified:** the queued Generate button was not clicked in the sandbox because no queue worker runs there; the same `_generate` function was called directly. The `Cannot replace linked Course Schedules` path and the `Failed` status were read in code and not triggered.

## Related pages

- [Timetable generation](../workflows/timetable-generation.md)
- [Timetable Period, Availability and Requirement](timetable-setup.md)
- [Timetable Conflicts report](../reports/timetable-conflicts.md)
- [Custom fields](custom-fields.md)
