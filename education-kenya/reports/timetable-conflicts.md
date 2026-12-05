---
title: Timetable Conflicts
order: 40
---

The **Timetable Conflicts** report lists the lessons that the generator could not place in a [Timetable Run](../reference/timetable-run.md). A run with conflicts cannot be published, so the Academic Admin uses this report to see which requirements to relax (more periods, fewer lessons, a different room or less availability blocking) before generating again.

![Timetable Conflicts report for a run with two unplaced lessons](../images/timetable-conflicts-01-report.png)

## Who uses it

Academic Admin, Head Teacher and Instructor (the report roles). A user also needs the Timetable Run **report** permission, which the same three roles hold. Academic Admin normally opens it from the **Conflicts** button on a run; Head Teachers and Instructors can open it to understand why a timetable has not been published.

Open it from the **Conflicts** button on a Timetable Run (the report opens already filtered to that run), or go to `/desk/query-report/Timetable Conflicts`.

## Filters

| Filter | Type | Effect |
|---|---|---|
| Run | Link → Timetable Run | Show only the conflicts of this run. Leave blank for the latest runs. |
| Academic Term | Link → Academic Term | Show only runs of this term. |

## Columns

| Column | Description |
|---|---|
| Run | The Timetable Run. Links to the run. |
| Academic Term | The run's term. |
| Requirement | The [Timetable Requirement](../reference/timetable-setup.md) with an unplaced lesson. Links to it. |
| Reason | Why the lesson could not be placed. |

## How it is calculated

The report reads the **Conflicts** table of Timetable Runs the user can access, ordered by most recently modified, and prints one row per Conflict row. A requirement with two unplaced lessons appears twice. When no Run filter is set it uses only the latest 100 accessible runs and shows the message `Showing conflicts from the latest 100 accessible runs. Filter by run for an exact result.`

The Reason is the generator's text `No feasible period/room within availability, resource and daily limits (search bound 1000).` where the number is the run's **Max Backtracks**. The report does not say which limit was hit. The usual causes are:

- more lessons per week than the days times **Max Per Day** allow;
- an Instructor, Room or Student Group already used in every remaining period;
- availability rows that block the Instructor in most periods;
- too few non-break periods.

The screenshot shows run `EDK-TT-RUN-00147`, where a requirement asks one Instructor to teach 7 lessons a week with at most one per day: two lessons cannot be placed.

## Export and scheduling

Use the report menu **Export** for CSV or Excel, or **Print** for a PDF. The report can be added to a dashboard or emailed with Frappe's **Auto Email Report**; nothing is scheduled by the app itself.

> **Unverified:** the report was run as a user holding every role. The empty state (a run with no conflicts) and Head Teacher or Instructor access were not opened in the browser.

## Related pages

- [Timetable generation](../workflows/timetable-generation.md)
- [Timetable Run](../reference/timetable-run.md)
- [Timetable Period, Availability and Requirement](../reference/timetable-setup.md)
