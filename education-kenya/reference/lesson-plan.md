---
title: Lesson Plan
order: 310
---

A **Lesson Plan** is an Instructor's plan for one lesson on one date. It is tied to a week of an *Approved* [Scheme of Work](scheme-of-work.md) for the same Instructor and Course, and records the objectives, activities, resources and (after teaching) a reflection. It follows its own approval workflow, **Kenya Lesson Plan Approval**, in which the Academic Admin (not the Head Teacher) reviews it.

![Lesson Plan list showing a Draft and an Approved plan](../images/lesson-plan-01-list.png)

![An approved Lesson Plan linked to its Scheme of Work, with objectives and activities](../images/lesson-plan-03-approved-form.png)

![A Draft Lesson Plan with instructor, course, date, scheme and objectives](../images/lesson-plan-02-draft-form.png)

Open it from **Education → Teaching Preparation → Lesson Plan**, or go to `/desk/lesson-plan`.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Instructor | `instructor` | Link → Instructor | Yes | The teacher who owns the plan. List column. |
| Course | `course` | Link → Course | Yes | Must equal the Course of the selected Scheme of Work. List column. |
| Lesson Date | `lesson_date` | Date | Yes | The date of the lesson. List column. |
| Scheme Of Work | `scheme_of_work` | Link → Scheme of Work | Yes | Must be *Approved* and belong to the same Instructor and Course. |
| Scheme Week | `scheme_week` | Data | Yes | Read-only. Holds the internal row ID of the chosen week of the scheme (the form shows an identifier, not the week number). Set with the **Choose Scheme Week** button. |
| Objectives | `objectives` | Text Editor | Yes | |
| Activities | `activities` | Text Editor | Yes | |
| Resources | `resources` | Text Editor |  | |
| Reflection | `reflection` | Text Editor |  | Notes after the lesson. |
| Workflow State | `workflow_state` | Link → Workflow State |  | Defaults to `Draft`. Read-only; changed only by the workflow Actions menu. List column and indicator. |

### Choose Scheme Week

While the plan is editable, the form shows a **Choose Scheme Week** button. It asks the server for the weeks of the selected Scheme of Work (`scheme_weeks`) and opens a dialog with a drop-down of those weeks. Picking one and pressing **Select** stores the week in **Scheme Week**.

![Choose Scheme Week dialog over a Draft Lesson Plan](../images/scheme-lesson-and-exam-planning-04-choose-scheme-week.png)

## Naming and type

- Named `EDK-LESSON-{YYYY}-{#####}`, for example `EDK-LESSON-2026-00059`. Not submittable (approval is a native Workflow). Changes are tracked.
- Links to Instructor, Course, [Scheme of Work](scheme-of-work.md).

## Workflow: Kenya Lesson Plan Approval

| From | Action | To | Who can do it |
|---|---|---|---|
| Draft | Submit for Approval | Submitted | Instructor |
| Returned | Submit for Approval | Submitted | Instructor |
| Submitted | Approve | Approved | Academic Admin |
| Submitted | Return | Returned | Academic Admin |
| Approved | Revise | Returned | Academic Admin |

Each action asks for confirmation first. Self-approval is allowed. List indicator colours: Draft grey, Submitted orange, Returned red, Approved green.

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Report, Print |
| Instructor | Yes | Yes | Yes |  | Report, Print |
| Academic Admin | Yes | Yes |  |  | Report, Print |
| Head Teacher | Yes |  |  |  | Report, Print |

The app narrows these exactly as for a Scheme of Work: managers (Academic Admin, Head Teacher, System Manager) see every plan; an Instructor sees only the plans of the Instructor linked to their user; a non-manager may save only in **Draft** or **Returned**; the content of a plan that is not Draft or Returned cannot be changed by anyone; delete is allowed only in Draft and only for managers. Student and Guardian users have no access.

## Controller behaviour

The general rules of [Scheme of Work](scheme-of-work.md#controller-behaviour) apply (linked Instructor, start in Draft, return to Draft before editing, read-only states, delete only in Draft). In addition, on save:

| Rule | Message |
|---|---|
| The Scheme of Work is not Approved, or has a different Instructor or Course | `Select an approved scheme for the same Instructor and Course.` |
| The Scheme Week does not belong to that scheme | `Select a week belonging to the approved Scheme of Work.` |

The scheme check runs on every save of the plan, including the save that applies a workflow action, so if the scheme has since been returned for revision (it is no longer Approved) the plan cannot be submitted or approved until the scheme is approved again; the first message above is shown.

> **Unverified:** that last case follows from the validation as written in the source; it was not run.

## Related pages

- [Scheme, lesson and exam planning](../workflows/scheme-lesson-and-exam-planning.md)
- [Scheme of Work](scheme-of-work.md)
- [Exam Paper](exam-paper.md)
