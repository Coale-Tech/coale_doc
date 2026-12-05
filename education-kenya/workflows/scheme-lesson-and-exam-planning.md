---
title: Scheme, lesson and exam planning
order: 120
---

This workflow takes a teacher's planning from a term-long **Scheme of Work**, to a dated **Lesson Plan** for one week of the scheme, to a confidential **Exam Paper** that is approved, locked and finally released to learners. Each document is approved by a different person in a native Frappe Workflow, so nothing reaches learners without review.

## Goal

By the end, an Instructor's scheme is Approved, a lesson plan tied to one of its weeks is Approved, and an exam paper is Released at the time you chose, visible to Students and Guardians.

## Before you start

| Need | Detail |
|---|---|
| Instructor record linked to a user | A teacher works only on documents of the Instructor whose **Employee** record has their user ID (`Instructor.employee`, then Employee **User ID**). Without it the teacher sees nothing. Academic Admin, Head Teacher and System Manager are not restricted this way. |
| Roles | Instructor to prepare and submit. Head Teacher approves schemes. Academic Admin approves lesson plans and exam papers and locks papers. System Manager releases papers (the hourly job does it automatically). See [Roles and permissions](../getting-started/roles-and-permissions.md). |
| Course, Topic, CBC Learning Area | Topics carry the CBC level, strand and sub-strand. See [CBC curriculum setup](cbc-curriculum-setup.md) and [CBC Curriculum](../reference/cbc-curriculum.md). |
| Questions | At least one Education **Question** for the paper. Any file attached to a question must be private. |

## Steps

### 1. Write the Scheme of Work (Instructor)

1. Go to **Education → Teaching Preparation → Scheme of Work** (`/desk/scheme-of-work`) and choose **Add Scheme of Work**.
2. Pick the **Instructor**, **Course** and **Academic Term** and add one row per week in **Weeks**: a distinct positive **Week No**, a **Topic** (it fills the CBC strand and sub-strand), the **Outcomes**, and optionally **Activities** and **Assessment**.
3. Save. The state is **Draft**.

![Scheme of Work list](../images/scheme-of-work-01-list.png)

![A Draft scheme with its weeks table](../images/scheme-of-work-03-draft-form.png)

Field details are on [Scheme of Work](../reference/scheme-of-work.md).

### 2. Submit and approve the scheme

1. In the Draft scheme open the **Actions** menu and choose **Submit for Approval**, then answer **Yes** to the confirmation. The state becomes **Submitted** and the teacher can no longer edit it.
2. The Head Teacher opens the scheme and chooses **Approve** (state **Approved**) or **Return** (state **Returned**; the teacher edits and submits again).
3. To change an Approved scheme later, the Head Teacher chooses **Revise**, which sends it to **Returned**.

![Actions menu of a Draft scheme](../images/scheme-lesson-and-exam-planning-01-scheme-draft-actions.png)

![Confirmation: Are you sure you want to Submit for Approval?](../images/scheme-lesson-and-exam-planning-02-confirm-action.png)

![A Submitted scheme showing Approve and Return](../images/scheme-lesson-and-exam-planning-03-scheme-submitted-actions.png)

![An Approved scheme](../images/scheme-of-work-02-approved-form.png)

### 3. Write the Lesson Plan (Instructor)

1. Go to **Education → Teaching Preparation → Lesson Plan** and choose **Add Lesson Plan**.
2. Pick the same **Instructor** and **Course** as the scheme, the **Lesson Date**, and the **Scheme Of Work**. Only an **Approved** scheme of that Instructor and Course is accepted.
3. Press **Choose Scheme Week**, pick the week and press **Select**.
4. Fill in **Objectives** and **Activities** (and optionally **Resources**) and save.
5. **Submit for Approval**. The **Academic Admin** approves or returns it, with the same Actions menu as the scheme.

![Choose Scheme Week dialog](../images/scheme-lesson-and-exam-planning-04-choose-scheme-week.png)

![An Approved Lesson Plan](../images/lesson-plan-03-approved-form.png)

After teaching, the plan is returned (Revise) so the teacher can add a **Reflection**. Details: [Lesson Plan](../reference/lesson-plan.md).

### 4. Build the Exam Paper (Instructor)

1. Go to **Education → Teaching Preparation → Exam Paper** and choose **Add Exam Paper**.
2. Fill **Title**, **Instructor**, **Course**, **Student Group**, **Exam Date** and **Duration Minutes**.
3. Add each question in the **Items** table with its **Marks** and an optional **Section** (for example `Section A`). Each question may appear once and marks must be positive. **Total Marks** adds up on save.
4. Set **Release On**, the earliest time learners may read the paper. It is required before approval.
5. Save and choose **Submit for Review**. The state becomes **In Review**.

![Draft Exam Paper with items, sections and Release On](../images/exam-paper-02-draft-form.png)

### 5. Approve, lock and release (Academic Admin and System Manager)

1. The Academic Admin opens the paper and chooses **Approve** (or **Return** to send it back to Draft).
2. From **Approved** the Academic Admin chooses **Lock**. A Locked paper can be printed and cannot be edited by teachers.
3. At or after **Release On**, a System Manager chooses **Release**. If nobody does, the hourly job `release_exam_papers` releases every Locked paper whose time has passed (see [Scheduled jobs](../administration/scheduled-jobs.md)).
4. Print the paper with the **Exam Paper (Locked)** format. Only Locked and Released papers print.

![A Locked Exam Paper](../images/exam-paper-03-locked-form.png)

![Print preview of the Locked paper](../images/exam-paper-05-locked-print.png)

![A Released Exam Paper](../images/exam-paper-04-released-form.png)

Details and every rule: [Exam Paper](../reference/exam-paper.md).

## What happens in the background

- Each workflow action asks for confirmation. Self-approval is allowed, so a user holding both roles can approve their own document.
- The Workflow State and content fields are locked outside the Actions menu: you cannot edit a Submitted or Approved document. To change it a manager sends it back (Return or Revise).
- Instructors see only their own schemes, lesson plans and papers; managers see all.
- Once a Question is used in a paper it is protected: it cannot be edited after Approval and its attachments must be private files.
- Students and Guardians can read a paper only when it is Released **and** its release time has passed. They cannot read the question bank.

## How to check it worked

1. Open the document: the state indicator shows the new state (Approved green, Locked blue, Released green).
2. As an Instructor, the Approve action is not offered and a Submitted document cannot be edited.
3. As a learner, the paper does not appear in **Exam Paper** before release; after release it does.
4. Open the Error Log list: there should be no `Exam Paper release failed` entries.

## Common problems

| Message | Meaning and fix |
|---|---|
| `You may only prepare documents for your linked Instructor.` | The user's Employee record is not linked to the Instructor. Link them (Instructor **Employee** field and Employee **User ID**). |
| `Select an approved scheme for the same Instructor and Course.` | The scheme is not Approved, or is another Instructor's or another Course's. Approve it first. |
| `Select a week belonging to the approved Scheme of Work.` | Use **Choose Scheme Week** after selecting the scheme. |
| `Scheme weeks must have distinct positive week numbers.` | Fix the week numbers. |
| `Return the document to Draft before changing its content.` or `Not allowed via controller permission check` | The document is no longer editable. Ask the approver to Return it. |
| `Set a release time before approving an examination paper.` | Fill **Release On**. |
| `Each question must occur once and have positive marks.` | Remove duplicates; give each question marks above zero. |
| `Duration must be greater than zero.` / `Add at least one examination question.` | Fill the paper fully. |
| `Make all Question attachments private before using the question in an examination.` | Open the Question and make its attached files private. |
| `Not a valid Workflow Action` on Release | The release time has not been reached, or you are not a System Manager. |
| `Only locked or released examination papers may be printed.` | Lock the paper first. |

> **Unverified:** approvals were done as a user holding every role, not as separate Head Teacher, Academic Admin and System Manager users. The hourly scheduler firing was not observed; `release_exam_papers` was called directly. Learner access was checked through permission queries, not by logging in as a Student or Guardian.

## Related pages

- [Scheme of Work](../reference/scheme-of-work.md)
- [Lesson Plan](../reference/lesson-plan.md)
- [Exam Paper](../reference/exam-paper.md)
- [Timetable generation](timetable-generation.md)
