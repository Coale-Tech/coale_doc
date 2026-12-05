---
title: Student transitions
order: 40
---

This workflow records each movement of a learner between CBC levels, into the school, or out of it, and keeps the Student register in step. The Academic Admin approves transitions by submitting them; an Instructor can prepare drafts. Program Enrollments create and approve their own transitions.

## Goal

Every promotion, repeat, transfer and exit has an approved record with a date and an approver, and the Student's **CBC Level**, **Enabled** flag, **Date of Leaving** and **Reason for Leaving** always match the approved transitions.

## Before you start

| Need | Detail |
|---|---|
| Roles | **Instructor** can create and edit drafts. **Academic Admin** and **System Manager** can also submit, cancel and amend. See [Roles and permissions](../getting-started/roles-and-permissions.md). |
| CBC Levels | The seeded [CBC Levels](../reference/cbc-level.md). |
| Programs | Each Program with its **CBC Level** set, so enrolments can create transitions automatically. See [CBC curriculum setup](cbc-curriculum-setup.md). |

## Transition types

| Type | From CBC Level | To CBC Level | Effect on the Student when submitted |
|---|---|---|---|
| Automatic Progression | Required | Required | Sets **CBC Level** to the To level. |
| Exam-Based Promotion | Required | Required | Sets **CBC Level** to the To level. |
| Transfer In | Optional | Required | Sets **CBC Level** to the To level. |
| Repeat | Optional | Required | Sets **CBC Level** to the To level. |
| Transfer Out | Optional | Optional | Disables the student and records the leaving date and reason. |
| Dropout | Optional | Optional | Disables the student and records the leaving date and reason. |
| Graduation | Optional | Optional | Disables the student and records the leaving date and reason. |

## Steps

### 1. Create the transition

Open **Education → Kenya Student Lifecycle → Student Transition** and choose **Add Student Transition**, or press **Kenya → Student Transition** on a Student and add one from the filtered list.

1. Pick the **Student**. **Student Name** fills in.
2. Choose the **Transition Type** and **Transition Date**.
3. In **Level Information**, fill **From CBC Level**, **To CBC Level**, and, if useful, **From Program** and **To Program**. For a transfer, fill **From School** or **To School**.
4. For an exam-based promotion, fill **Examination Number** and attach the **Result Slip** under **Examination Details**.
5. Save. The document is a draft, named `ST-TRANS-<year>-<number>`.

![Draft Transfer Out](../images/student-transition-03-draft-transfer-out.png)

Saving checks the following:

| Message | Cause |
|---|---|
| `To CBC Level is required for {type}.` | A Transfer In, Repeat, Automatic Progression or Exam-Based Promotion without a To level. |
| `From CBC Level is required for {type}.` | An Automatic Progression or Exam-Based Promotion without a From level. |
| `A student cannot leave before joining on {date}.` | A Transfer Out, Dropout or Graduation dated before the student's joining date. |

### 2. Approve it

Submit the transition. Submitting is the approval: the app records **Approved By** (you) and **Approval Date** (today) and updates the Student.

![A submitted Exam-Based Promotion](../images/student-transition-02-submitted-exam-promotion.png)

For a level change the Student's **CBC Level** becomes the To level. For an exit the Student is set to disabled, **Date of Leaving** is the transition date, and **Reason for Leaving** is the type, followed by ` - ` and the **To School** when one is given (for example `Transfer Out - Mwangaza Secondary`).

### 3. Let enrolments do it for you

When you submit a **Program Enrollment** for a Program that has a **CBC Level**, the app creates and submits a transition for you:

| Condition | Transition type |
|---|---|
| The student has an earlier submitted Program Enrollment | **Automatic Progression**, from the earlier Program and its level to the new ones. |
| First enrolment | **Transfer In**, to the Program's level. |

The new transition links back through **Program Enrollment**. If the enrolment already has a submitted transition, none is added. If the Program has no CBC Level, nothing is created. Cancelling the enrolment cancels the transition it created.

![A Transfer In created by an enrolment](../images/student-transition-04-auto-transfer-in.png)

### 4. Review the register

The **Student Transition** list shows every transition with its type, level change and status. The **Student Transitions** number card on the Education home counts submitted transitions.

![Student Transition list](../images/student-transition-01-list.png)

### 5. Cancel or amend

Cancelling a submitted transition rolls the Student back. The app recomputes the student's state from the transitions that remain:

- The latest remaining level change decides the **CBC Level**. If none remains and you cancel a level change, the level returns to that transition's From level.
- If the latest remaining transition is an exit, the student stays disabled with that exit's date and reason.
- If the latest remaining transition is not an exit and the Student has a leaving date, the Student is enabled again and the leaving date and reason are cleared. A student disabled for another reason, with no leaving date, stays disabled.

To correct a transition, cancel it and choose **Amend**, or create a new one with the right date.

## MoE notification fields

**MoE Notification Sent** and **MoE Notification Date** are recorded on the document for your own tracking. The app does not set them.

## Result

The Student register matches the approved transitions, and each change has an approver and a date.

## Related

- [Student Transition DocType](../reference/student-transition.md)
- [CBC Level](../reference/cbc-level.md)
- [Learner identifiers and profiles](learner-identifiers-and-profiles.md)
