---
title: Scheme of Work
order: 300
---

A **Scheme of Work** is an Instructor's week-by-week plan for one Course in one Academic Term. Each row of the **Weeks** table names a [Topic](cbc-curriculum.md), the learning outcomes, the activities and how the week will be assessed. A scheme goes through a head-teacher approval workflow (**Kenya Scheme of Work Approval**); only an *Approved* scheme can be used as the basis of a [Lesson Plan](lesson-plan.md).

![Scheme of Work list showing Submitted, Draft and Approved schemes for three instructors](../images/scheme-of-work-01-list.png)

![An approved Scheme of Work with three weeks, each linked to a Topic and its CBC strand](../images/scheme-of-work-02-approved-form.png)

Open it from **Education → Teaching Preparation → Scheme of Work**, or go to `/desk/scheme-of-work`.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Instructor | `instructor` | Link → Instructor | Yes | The teacher who owns the scheme. A non-manager user can only prepare documents for the Instructor linked to their own Employee record. List column. |
| Course | `course` | Link → Course | Yes | List column. |
| Academic Term | `academic_term` | Link → Academic Term | Yes | List column. |
| Weeks | `weeks` | Table → Scheme Week | Yes | One row per teaching week. See below. |
| Workflow State | `workflow_state` | Link → Workflow State |  | Defaults to `Draft`. Read-only; changed only by the workflow Actions menu. List column and indicator. |

### Scheme Week (child table)

A child table with no list view of its own. Rows are edited inside the scheme.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Week No | `week_no` | Int | Yes | Must be a positive whole number, unique within the scheme. List column. |
| Topic | `topic` | Link → Topic | Yes | The Topic taught that week. List column. |
| CBC Strand | `cbc_strand` | Link → CBC Strand |  | Fetched from the Topic's strand. Read-only. |
| CBC Sub-Strand | `cbc_sub_strand` | Link → CBC Sub Strand |  | Fetched from the Topic's sub-strand. Read-only. |
| Outcomes | `outcomes` | Text Editor | Yes | The specific learning outcomes for the week. |
| Activities | `activities` | Text Editor |  | Learning experiences. |
| Assessment | `assessment` | Text Editor |  | How the week's learning will be assessed. |

## Naming and type

- Named `EDK-SOW-{YYYY}-{#####}`, for example `EDK-SOW-2026-00058`. Not submittable (the approval is a native Workflow, not a document submission). Changes are tracked.
- Links to [Instructor](../getting-started/roles-and-permissions.md), Course and Academic Term (from the Education app) and, through the weeks, to Topic, CBC Strand and CBC Sub Strand. Linked from [Lesson Plan](lesson-plan.md) (`scheme_of_work`).

## Workflow: Kenya Scheme of Work Approval

| From | Action | To | Who can do it |
|---|---|---|---|
| Draft | Submit for Approval | Submitted | Instructor |
| Returned | Submit for Approval | Submitted | Instructor |
| Submitted | Approve | Approved | Head Teacher |
| Submitted | Return | Returned | Head Teacher |
| Approved | Revise | Returned | Head Teacher |

Every action asks "Are you sure you want to …?" before it runs. The workflow allows self-approval, so a Head Teacher who also holds the Instructor role can approve their own scheme.

![Actions menu of a Draft scheme offering Submit for Approval](../images/scheme-lesson-and-exam-planning-01-scheme-draft-actions.png)

List indicator colours: Draft grey, Submitted orange, Returned red, Approved green.

## Permissions

DocType permissions:

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Report, Print |
| Instructor | Yes | Yes | Yes |  | Report, Print |
| Academic Admin | Yes | Yes |  |  | Report, Print |
| Head Teacher | Yes | Yes |  |  | Report, Print |

These are narrowed by the app (`teaching.preparation_permission` and a list filter):

- **Managers** are Academic Admin, Head Teacher and System Manager (and Administrator). They see every scheme.
- **Any other user** (an Instructor) sees only schemes of the Instructor whose Employee record has their user ID. Another teacher's scheme does not appear in their list and cannot be opened.
- A non-manager may save only while the state is **Draft** or **Returned**. A manager may also act in the other states (to run workflow actions), but nobody, manager or not, can change the *content* of a scheme that is not Draft or Returned.
- Delete is allowed only in **Draft**, and only for managers.
- Student and Guardian users have no access to schemes.

## Controller behaviour

On every save the app checks the following. Messages are shown exactly as written.

| Rule | Message |
|---|---|
| A non-manager saving for an Instructor who is not linked to them | `You may only prepare documents for your linked Instructor.` |
| A new scheme created in any state other than Draft | `New teaching documents must start in Draft.` |
| A non-manager changing the Instructor of an existing scheme | `Only an academic administrator may change the Instructor.` |
| Changing the content of a scheme that is not Draft or Returned | `Return the document to Draft before changing its content.` |
| Saving a scheme in Submitted or Approved without a state change | `This document is read-only; use a Workflow action.` |
| Two weeks with the same number, or a week number that is zero or negative | `Scheme weeks must have distinct positive week numbers.` |
| Deleting a scheme that is not Draft | `Only Draft teaching documents may be deleted.` |

When a rule is not met by a user who has no write permission in that state, Frappe shows the generic `Not allowed via controller permission check` instead; the controller messages above appear when the user is allowed to write but the content rule is not met.

Other behaviour:

- Choosing a Topic fills **CBC Strand** and **CBC Sub-Strand** on the week automatically.
- Once Approved, the scheme cannot be edited. A Head Teacher uses **Revise** to send it back to *Returned*; the Instructor edits and submits again.

> **Unverified:** a real Head Teacher user (as opposed to the sandbox System Manager account that performed the approvals) was not exercised.

## Related pages

- [Scheme, lesson and exam planning](../workflows/scheme-lesson-and-exam-planning.md)
- [Lesson Plan](lesson-plan.md)
- [Exam Paper](exam-paper.md)
- [CBC curriculum](cbc-curriculum.md)
- [Roles and permissions](../getting-started/roles-and-permissions.md)
