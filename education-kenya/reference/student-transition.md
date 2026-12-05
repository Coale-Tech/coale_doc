---
title: Student Transition
order: 115
---

A **Student Transition** is an approved movement of a student between CBC levels, into the school or out of it. Submitting it is the approval, and it keeps the Student register in step. See [Student transitions](../workflows/student-transitions.md) for the working steps.

![Student Transition list](../images/student-transition-01-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Student | `student` | Link → Student | Yes | List column. |
| Student Name | `student_name` | Data | | Fetched from the student. Read-only. |
| Transition Type | `transition_type` | Select | Yes | Automatic Progression, Exam-Based Promotion, Transfer In, Transfer Out, Repeat, Dropout or Graduation. List column. |
| Transition Date | `transition_date` | Date | Yes | List column. Sort field. |
| From CBC Level | `from_level` | Link → CBC Level | | Required for Automatic Progression and Exam-Based Promotion. |
| From Program | `from_program` | Link → Program | | |
| To CBC Level | `to_level` | Link → CBC Level | | Required unless the type is Transfer Out, Dropout or Graduation. |
| To Program | `to_program` | Link → Program | | |
| From School | `from_school` | Data | | |
| To School | `to_school` | Data | | Appended to the leaving reason for an exit. |
| Program Enrollment | `program_enrollment` | Link → Program Enrollment | | Read-only. Set when an enrolment created the transition. |
| Examination Number | `examination_number` | Data | | |
| Result Slip | `examination_results` | Attach | | |
| Approved By | `approved_by` | Link → User | | Read-only. Set on submit. |
| Approval Date | `approval_date` | Date | | Read-only. Set on submit. |
| MoE Notification Sent | `moef_notification_sent` | Check | | Default `0`. Not set by the app. |
| MoE Notification Date | `moe_notification_date` | Date | | Not set by the app. |
| Amended From | `amended_from` | Link → Student Transition | | Read-only. |

## Naming and type

- Named `ST-TRANS-{YYYY}-{#####}`. Submittable. Changes are tracked. Sorted by **Transition Date**, newest first.
- Linked from: Program Enrollment through `program_enrollment`.

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Other |
|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Report, Export, Print, Email, Share, Amend |
| Academic Admin | Yes | Yes | Yes | Yes | Yes | Yes | Report, Export, Print, Email, Share, Amend |
| Instructor | Yes | Yes | Yes | | | | Report, Export, Print, Email, Share |

## Controller behaviour

| Event | What happens |
|---|---|
| Validate | Fills **Student Name**. For Transfer Out, Dropout and Graduation, rejects a date before the student's joining date: `A student cannot leave before joining on {0}.` For every other type, requires **To CBC Level**: `To CBC Level is required for {0}.` For Automatic Progression and Exam-Based Promotion, also requires **From CBC Level**: `From CBC Level is required for {0}.` |
| Before submit | Sets **Approved By** to the current user and **Approval Date** to today. |
| On submit | Recomputes the Student from the approved transitions: the latest approved level change sets **CBC Level**; if the latest approved transition is an exit, sets **Enabled** to 0, **Date of Leaving** to its date and **Reason for Leaving** to the type, plus ` - ` and **To School** when present; otherwise, a student with a leaving date is enabled again and the leaving date and reason are cleared. |
| On cancel | Recomputes the same way without this transition. If no level change remains, the level returns to this transition's **From CBC Level**. |

Program Enrollment hooks create and cancel transitions automatically; see [Hooks and events](../developer/hooks-and-events.md).

## Related

- [Student transitions](../workflows/student-transitions.md)
- [CBC Level](cbc-level.md)
