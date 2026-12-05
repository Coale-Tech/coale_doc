---
title: Exam Paper
order: 320
---

An **Exam Paper** assembles questions from the Education **Question** bank into a paper for one Student Group, with marks per question, a duration and an exam date. Because a paper holds confidential content, it goes through a stricter workflow than a scheme or lesson plan: it is reviewed, approved, **Locked**, and only then **Released** to learners, at or after a release time that you set. Learners (Students and Guardians) can never see a paper before it is Released.

![Exam Paper list with a Draft, a Released and a Locked paper](../images/exam-paper-01-list.png)

![A Draft Exam Paper with two questions, section labels and the Release On field](../images/exam-paper-02-draft-form.png)

Open it from **Education → Teaching Preparation → Exam Paper**, or go to `/desk/exam-paper`.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Title | `title` | Data | Yes | Shown as the document title and on the printout. List column. |
| Instructor | `instructor` | Link → Instructor | Yes | The teacher who owns the paper. List column. |
| Course | `course` | Link → Course | Yes | List column. |
| Student Group | `student_group` | Link → Student Group | Yes | The class that sits the paper. |
| Exam Date | `exam_date` | Date | Yes | List column. |
| Duration Minutes | `duration_minutes` | Int | Yes | Must be greater than zero. |
| Total Marks | `total_marks` | Float |  | Read-only. The sum of the marks of all items, recalculated on save. |
| Items | `items` | Table → Exam Paper Item | Yes | The questions. See below. |
| Release On | `release_on` | Datetime |  | The earliest time learners may read the paper. Required before the paper can be approved. Students and guardians can read only after this time **and** after the Release workflow action. |
| Workflow State | `workflow_state` | Link → Workflow State |  | Defaults to `Draft`. Read-only; changed only by the workflow Actions menu. List column and indicator. |

### Exam Paper Item (child table)

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Question | `question` | Link → Question | Yes | A Question from the bank. A question may appear only once in a paper. |
| Marks | `marks` | Float | Yes | Must be greater than zero. |
| Section | `section` | Data |  | A free-text section heading, for example `Section A`. |

## Naming and type

- Named `EDK-EXAM-{YYYY}-{#####}`, for example `EDK-EXAM-2026-00068`. The document title is the **Title** field. Not submittable (the workflow is native). Changes are not tracked.
- Links to Instructor, Course, Student Group and Question. Questions used by a paper become protected, see below.

## Workflow: Kenya Exam Paper Approval

| From | Action | To | Who can do it |
|---|---|---|---|
| Draft | Submit for Review | In Review | Instructor |
| In Review | Approve | Approved | Academic Admin |
| In Review | Return | Draft | Academic Admin |
| Approved | Return | Draft | Academic Admin |
| Approved | Lock | Locked | Academic Admin |
| Locked | Release | Released | System Manager, and only when **Release On** is set and has been reached |

The states are Draft, In Review, Approved, Locked and Released. In Locked and Released only a System Manager may edit the record. Each action asks for confirmation first. List indicator colours: Draft grey, In Review orange, Approved green, Locked blue, Released green.

The **Release** transition has a condition: `release_on` must be set and not in the future. Before that time the action is not offered, and applying it by other means is rejected with `Not a valid Workflow Action`. The scheduled job `release_exam_papers` (hourly) applies Release to every Locked paper whose release time has passed, as Administrator; see [Scheduled jobs](../administration/scheduled-jobs.md). If it raises an error for a paper it rolls that paper back and records an Error Log titled `Exam Paper release failed: <paper>`.

![A Locked Exam Paper: no workflow action is offered until the release time](../images/exam-paper-03-locked-form.png)

![A Released Exam Paper](../images/exam-paper-04-released-form.png)

## Permissions

DocType permissions:

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Report, Print |
| Instructor | Yes | Yes | Yes |  | Report, Print |
| Academic Admin | Yes | Yes | Yes |  | Report, Print |
| Head Teacher | Yes |  |  |  | Report, Print |
| Student | Yes |  |  |  | Report, Print |
| Guardian | Yes |  |  |  | Report, Print |

The app narrows these (`teaching.preparation_permission` and a list filter):

- **Managers** are Academic Admin, Head Teacher, System Manager (and Administrator). They see every paper. An **Instructor** sees only papers of the Instructor linked to their user.
- A non-manager may save only in **Draft**. A manager may also run workflow actions in other states, but nobody can change the content of a paper that is not in Draft. A **Locked** paper may be touched only by a System Manager (or Administrator). **Nobody** can change a **Released** paper.
- Delete is allowed only in **Draft**, only for managers.
- **Students and Guardians** may read a paper only when its state is **Released** and **Release On** has passed. This is *not* limited to the learner's own Student Group: every Student and Guardian user can read every released paper.
- Students and Guardians have no permission on the Question DocType itself, so the questions are visible to them only through the printed paper.

## Controller behaviour

The general rules of [Scheme of Work](scheme-of-work.md#controller-behaviour) apply (linked Instructor, start in Draft, return to Draft before editing, read-only states, delete only in Draft). In addition:

| Rule | Message |
|---|---|
| Duration is zero or negative | `Duration must be greater than zero.` |
| The paper has no items | `Add at least one examination question.` |
| A question appears twice, or an item has zero or negative marks | `Each question must occur once and have positive marks.` |
| Approving without a release time | `Set a release time before approving an examination paper.` |
| Releasing before the release time | `The examination release time has not been reached.` |
| Using another Instructor's confidential question | `You cannot use another instructor's confidential examination question.` |
| Editing a Released paper | `Released examination papers are immutable.` |
| Saving a Locked paper other than to release it at or after its release time | `A locked paper can only be released at or after its release time.` |

### Confidential questions and attachments

Once a Question is used in a paper it is guarded:

- A Question used by an Approved, Locked or Released paper cannot be changed (`A question used by an approved, locked or released paper is immutable.`) and a Question that belongs to another Instructor's confidential paper is hidden (`This question belongs to a confidential examination.`).
- Any file attached to a Question that is used in a paper must be a **private** local file attached to that Question: `Exam question resources must be private File attachments to that Question.`, `Make all Question attachments private before using the question in an examination.`, `All examination question attachments must be private local files.` and `An examination question attachment has a public copy; replace that resource.`
- Attachments of Approved, Locked or Released papers cannot be changed (`Attachments to approved, locked or released examinations are immutable.`), cannot be detached or reassigned (`Examination attachments cannot be detached or reassigned.`) and must be private (`Upload examination attachments as private local files, not public files or URLs.`, `This attachment has a public copy; upload different confidential content.`). Reading them is blocked for people without access: `This examination attachment is confidential.`
- A Quiz built from confidential questions is blocked: `This quiz contains confidential examination questions.`

### Printing

The **Exam Paper (Locked)** print format lists the title, course, class, date, duration and total marks, then each question under its section heading with its marks and options. Only Locked or Released papers print; printing a Draft, In Review or Approved paper is rejected with `Only locked or released examination papers may be printed.` Question text is sanitised before printing.

![Print preview of a Locked paper in the Exam Paper (Locked) format](../images/exam-paper-05-locked-print.png)

> **Unverified:** the private-attachment and quiz protections were exercised through the Python API only; they were not tried with real file uploads in the browser. Access by real Student or Guardian portal users was checked only through permission queries, not by logging in as them.

## Related pages

- [Scheme, lesson and exam planning](../workflows/scheme-lesson-and-exam-planning.md)
- [Scheme of Work](scheme-of-work.md)
- [Lesson Plan](lesson-plan.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
