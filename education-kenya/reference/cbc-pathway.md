---
title: CBC Pathway
order: 430
---

A **CBC Pathway** is one of the Senior School pathways a learner can choose after Junior School (for example STEM). Each pathway holds a table of **tracks** (child DocType **CBC Track**). Tracks are the level that [CBC Subject Combinations](cbc-subject-combination.md) hang off, and a combination can only be offered to families once its track label has been confirmed by the school. Pathways are the top of the [pathway choice and placement](../workflows/pathway-choice-and-placement.md) process.

![CBC Pathway form for STEM with four tracks, two of them ticked as school-confirmed](../images/cbc-pathway-01-form.png)

## Seeded pathways

The app's setup (run after every migrate) creates these pathways when they are missing. It never overwrites an existing pathway and never confirms a label: every seeded track starts with **School-confirmed Label** unticked.

| Pathway | Seeded tracks |
|---|---|
| STEM | Pure Sciences, Applied Sciences, Technical and Engineering, Career and Technology Studies |
| Social Sciences | Humanities and Business Studies, Languages and Literature |
| Arts and Sports | Arts, Sports Science |

The labels are planning drafts, not official terminology. Rename, remove or add tracks to match what your school actually offers, then tick **School-confirmed Label** on each track you have verified. In the screenshot above, the school has confirmed Pure Sciences and Applied Sciences only.

## Fields

### CBC Pathway

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Pathway | `pathway_name` | Data | Yes | Unique. Becomes the document name. List column. |
| Tracks | `tracks` | Table → CBC Track |  | Seeded track labels are editable drafts, not confirmed official terminology. Confirm each with the school before enabling combinations. |

### CBC Track (child table)

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Track Label | `track_name` | Data | Yes | The track name. Leading and trailing spaces are trimmed on save. Must be unique within the pathway (case-insensitive). List column. |
| School-confirmed Label | `is_confirmed` | Check |  | Unchecked labels are draft planning labels, not official confirmed tracks. Only confirmed tracks can carry an enabled combination. Default `0`. List column. |

## Naming and type

- Named by the **Pathway** field (`field:pathway_name`). Not submittable. Changes are tracked (version history).
- **CBC Track** is a child table (`istable`) of CBC Pathway only.
- Linked from: [CBC Subject Combination](cbc-subject-combination.md) (`pathway`; the combination's `track` must be a track label of this pathway).

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| Academic Admin | Yes | Yes | Yes |  | Report, Print |
| Head Teacher | Yes |  |  |  | Report, Print |
| Instructor | Yes |  |  |  | Report |
| Guardian | Yes |  |  |  |  |
| Student | Yes |  |  |  |  |

Only **Academic Admin** maintains pathways and confirms tracks. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

On every save (`validate_pathway` in `pathways.py`):

- Each track label is trimmed. An empty label, or two labels that differ only by letter case, are rejected: `Track labels must be non-empty and unique within a pathway.`
- When the pathway already exists, every CBC Subject Combination that points at it is checked. If a combination's track no longer exists in the table (renamed or removed), or an **enabled** combination's track has been unticked, the save is refused: `Update combinations using a track before renaming, removing or unconfirming it.` Disable or move the combination first, then change the track.

## Related pages

- [CBC Subject Combination](cbc-subject-combination.md)
- [Student Pathway Choice](student-pathway-choice.md)
- [Pathway choice and placement](../workflows/pathway-choice-and-placement.md)
- [Pathway Placement by Combination report](../reports/pathway-placement-by-combination.md)
