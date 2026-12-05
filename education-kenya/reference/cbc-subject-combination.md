---
title: CBC Subject Combination
order: 440
---

A **CBC Subject Combination** is a concrete subject package a Senior School learner can be placed in: a [CBC Pathway](cbc-pathway.md), one of its tracks, a capacity per academic year, and a table of subjects (child DocType **Combination Subject**), each an Education **Course** marked Core or Elective. Families pick a first and second combination on a [Student Pathway Choice](student-pathway-choice.md), and the school places each learner into one combination. See [Pathway choice and placement](../workflows/pathway-choice-and-placement.md).

![CBC Subject Combination list with four example combinations, their track, capacity and availability](../images/cbc-subject-combination-01-list.png)

![CBC Subject Combination form STEM Pure Sciences A: pathway STEM, track Pure Sciences, capacity 2, available, three core and three elective subjects](../images/cbc-subject-combination-02-form.png)

## Fields

### CBC Subject Combination

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Combination Name | `combination_name` | Data | Yes | Unique. Becomes the document name and is the label families see on the guardian portal. List column. |
| Pathway | `pathway` | Link → CBC Pathway | Yes | Changing it clears **Track**. List column. |
| Track | `track` | Autocomplete | Yes | Choose a track belonging to the pathway. The drop-down is filled from the pathway's tracks; unconfirmed tracks are shown as `<label> (draft label)`. Only school-confirmed tracks may be enabled. List column. |
| Capacity per Academic Year | `capacity` | Int | Yes | How many learners can be placed in this combination in one academic year. Default `0`. Placements beyond capacity need a Head Teacher override. List column. |
| Available for Choices | `enabled` | Check |  | When ticked, the combination appears in the portal list and in the **First Choice**, **Second Choice** and **Placement** pickers. Default `0`. List column. |
| Subjects | `subjects` | Table → Combination Subject | Yes | At least one row. |

### Combination Subject (child table)

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Course | `course` | Link → Course | Yes | The Education Course. A course may appear only once per combination. List column. |
| Kind | `kind` | Select | Yes | `Core` or `Elective`. Default `Core`. List column. |

## Naming and type

- Named by **Combination Name** (`field:combination_name`). Not submittable. Changes are tracked.
- **Combination Subject** is a child table of this DocType.
- Links to [CBC Pathway](cbc-pathway.md) and Course. Linked from [Student Pathway Choice](student-pathway-choice.md) (`first_choice`, `second_choice`, `placement`).

## Draft track labels

A combination whose track is still a draft label can be saved, but only with **Available for Choices** unticked. In the example below, `Arts Studio A` uses the unconfirmed `Arts` track of the Arts and Sports pathway, so it stays disabled and learners cannot choose it:

![Arts Studio A combination on the draft Arts track, Available for Choices unticked](../images/pathway-choice-and-placement-02-draft-track-combination.png)

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| Academic Admin | Yes | Yes | Yes |  | Report, Print |
| Head Teacher | Yes |  |  |  | Report, Print |
| Instructor | Yes |  |  |  | Report |
| Guardian | Yes |  |  |  |  |
| Student | Yes |  |  |  |  |

## Controller behaviour

On every save (`validate_combination` in `pathways.py`), with the exact messages:

| Check | Message |
|---|---|
| Capacity below zero | `Capacity cannot be negative.` |
| Track is not a label in the pathway's track table (the value is trimmed first) | `Select a track belonging to this pathway.` |
| **Available for Choices** ticked while the track is unconfirmed | `Confirm the draft track label with the school before enabling this combination.` |
| No subject rows, a row without a course, or the same course twice | `A combination needs distinct subjects with a course on every row.` |
| A row whose kind is not Core or Elective | `Every combination subject must be Core or Elective.` |
| Pathway, track or subjects (course or kind) changed while a choice in state Submitted, Approved or Placed uses the combination as first choice, second choice or placement | `A submitted choice uses this combination. Create a new combination to change its subjects or track.` |
| Capacity lowered below the number of learners already placed in it in any academic year | `Capacity cannot be reduced below an existing year's placed count.` |

Capacity can be raised at any time, and lowered as long as no year's placed count exceeds the new value. Name and availability can be changed even when choices use the combination. Unticking **Available for Choices** stops new selections; a later save of an existing choice that still names the combination is rejected with `The selected subject combination is not available.`

## Related pages

- [CBC Pathway](cbc-pathway.md)
- [Student Pathway Choice](student-pathway-choice.md)
- [Pathway choice and placement](../workflows/pathway-choice-and-placement.md)
- [Pathway Placement by Combination report](../reports/pathway-placement-by-combination.md)
