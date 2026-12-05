---
title: Pathway Placement by Combination
order: 70
---

**Pathway Placement by Combination** shows, for one academic year, how many learners have been placed in each [CBC Subject Combination](../reference/cbc-subject-combination.md), and how that compares with the combination's capacity. Use it while placing Grade 9 learners (see [Pathway choice and placement](../workflows/pathway-choice-and-placement.md)) to see which combinations still have room, and afterwards to plan classes and teachers for Grade 10. The report contains no KJSEA scores or learner names.

![Pathway Placement by Combination for 2026: four combinations with capacity, placed and remaining places](../images/pathway-placement-by-combination-01-report.png)

## Who uses it

Script Report on CBC Subject Combination. It can be run by **Academic Admin**, **Head Teacher** and **Instructor**. The server checks these roles again, so a System Manager without one of them cannot run it. Report permission on CBC Subject Combination is also required. To open it, type its name in the search bar, or go to `/desk/query-report/Pathway Placement by Combination`.

## Filters

| Filter | Type | Effect |
|---|---|---|
| Academic Year | Link → Academic Year | The year to count placements for. Blank uses **Current Academic Year** from [Education Settings](../getting-started/education-settings.md). |
| Pathway | Link → CBC Pathway | Only combinations in this pathway. |
| Track | Data | Only combinations with exactly this track label, for example `Pure Sciences`. |
| Combination | Link → CBC Subject Combination | One combination. |

## Columns

| Column | Content |
|---|---|
| Academic Year | The year counted (the filter, or the current year). |
| Combination | The combination (link). |
| Pathway | Its pathway (link). |
| Track | Its track label. |
| Available | Ticked when **Available for Choices** is on. |
| Capacity | **Capacity per Academic Year** on the combination. |
| Placed | Number of [Student Pathway Choices](../reference/student-pathway-choice.md) for the year in state **Placed** with this combination as **Placement**. |
| Remaining | Capacity minus Placed, never below 0. |
| Over Capacity | Placed minus Capacity, never below 0. Above 0 only when the Head Teacher has placed learners in a full combination by override. |

On a standard screen, **Over Capacity** is the last column; scroll the table to the right to see it.

## How the numbers are calculated

- Every combination is listed, available or not, including combinations with no placements (Placed `0`).
- Only choices in state **Placed** are counted. Submitted, Approved and Rejected choices do not reduce **Remaining**, even if a reviewer has already filled in **Placement**.
- Placements by **Override Place** count the same as normal placements.
- Rows are sorted by pathway, track and combination name.

The same count is used when placing a learner: a normal **Place** is refused once Placed reaches Capacity for the year.

## Export

Use **Actions > Export** (Excel or CSV) or **Actions > Print**. The export contains only combination totals, with no learner data.

## Related pages

- [Pathway choice and placement](../workflows/pathway-choice-and-placement.md)
- [CBC Subject Combination](../reference/cbc-subject-combination.md)
- [Student Pathway Choice](../reference/student-pathway-choice.md)
