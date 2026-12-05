---
title: MoE returns
order: 110
---

This workflow covers the statutory returns a Kenyan school sends to the Ministry of Education (MoE) through NEMIS: choosing the template, opening a submission for the reporting period, tracking it from draft to acknowledgement, and keeping an eye on the due dates. The MoE Reporter keeps the returns, the Academic Admin helps prepare them, the Bursar owns the financial return and the Head Teacher reviews.

## Goal

Every return the school owes has a submission with a due date, a status that shows how far it has got, the proof that it was sent (date, method, NEMIS reference) and the Ministry's acknowledgement attached.

## Before you start

| Need | Detail |
|---|---|
| Roles | **MoE Reporter** creates and edits submissions. **Academic Admin** can create and edit from the list. **Head Teacher** reads. A **System Manager** maintains the templates. See [Roles and permissions](../getting-started/roles-and-permissions.md). |
| Templates | The ten standard [MoE Return Templates](../reference/moe-return-template.md) `EMIS-001` to `EMIS-010` are installed with the app. |
| Switch | **Enable MoE Compliance** on the **School** tab of [Education Settings](../getting-started/education-settings.md) is a school record. The return screens are available without it. |
| Scheduler | The daily deadline check and the monthly enrolment draft only run when the site scheduler is on. See [Scheduled jobs](../administration/scheduled-jobs.md). |

## Steps

### 1. Review the templates

Open **Education → Kenya MoE Compliance → MoE Return Template**. Each template shows its **Return Type**, **Frequency**, **Due Date Rule**, **Reminder Days Before Due** and **Responsible Role**. The **Responsible Role** is the role that receives deadline reminders: for example **Bursar** for the financial return `EMIS-007` and **Catering Manager** for the school feeding return `EMIS-010`. A **System Manager** can change a template or add one for a return the standard list does not cover.

![MoE Return Template report view](../images/moe-returns-01-templates-list.png)

### 2. Open a submission for the period

1. Open **Education → Kenya MoE Compliance → MoE Return Submission** and choose **Add MoE Return Submission**.
2. Choose the **MoE Return Template**. **Template Name** and **Return Type** appear when you save.
3. Enter the **Reporting Period** as text, for example `Term 3 2026` or `November 2026`.
4. Enter the **Due Date**. The template's **Due Date Rule** tells you the date, for example 31 July for `EMIS-007`; the app does not work it out for you, and a submission without a due date is never reminded or marked overdue.
5. Leave **Status** at `Draft` and save. The name is `MOE-<template>-<period>-<number>`.

![A draft submission for the termly enrolment return](../images/moe-return-submission-02-draft.png)

On the first of each month the system also opens a `Draft` enrolment submission (`EMIS-001`) for the new month if there is none; enter its **Due Date** when you pick it up.

### 3. Prepare and review the return

Collect the figures from your school records and the reports for that return, and attach the prepared file to **Generated Report File**. Use **Internal Notes** for anything the next person needs to know. Move **Status** forward as the work progresses:

| Status | Use it when |
|---|---|
| `Draft` | The return is being collected. |
| `Validating` | The figures are being checked. |
| `Ready for Review` | The return is complete and waits for the Head Teacher or the responsible officer. |
| `Submitted` | The return has been sent. |
| `Acknowledged` | The Ministry has confirmed receipt. |
| `Rejected` | The Ministry sent it back. Correct it and send it again. |
| `Overdue` | The due date passed before it was sent. The daily job sets it. |

### 4. Record the submission

When the return is sent, open the submission and fill in **Submission Date**, **Submitted By**, **Submission Method** (`NEMIS Portal`, `Email`, `Physical Delivery`, `API Upload` or `County Office`) and, when you have it, the **NEMIS Reference Number**. Set **Status** to `Submitted` and save.

### 5. Record the acknowledgement

Attach the Ministry's receipt in **MoE Acknowledgement**, enter the **NEMIS Reference Number** and set **Status** to `Acknowledged`. If the Ministry rejects the return, set `Rejected`, note the reason in **Internal Notes**, correct it and send it again, either by moving the same submission back to `Draft` or by opening a new submission for the period.

![An acknowledged submission with its date, method and NEMIS reference](../images/moe-return-submission-01-acknowledged.png)

### 6. Watch the deadlines

Open the **MoE Return Submission** list and filter **Status** to `Draft`, `Validating` and `Ready for Review`, then sort by **Due Date**. Submissions that missed their date show `Overdue`.

![MoE Return Submission list with every status](../images/moe-returns-02-submissions-list.png)

The reminders themselves are described below. Check this list at the start of each week and at the start of each term.

## What happens in the background

- **Daily deadline check.** For each open submission with a due date, from *Due Date − Reminder Days Before Due* the job publishes a realtime event `moe_deadline_reminder` to the users holding the template's **Responsible Role**. After the due date it sets the status to `Overdue`. The reminder is not stored as a notification, so use the list as your main check.
- **Monthly enrolment draft.** On the first of the month the job opens the `EMIS-001` draft for the month named like `December 2026`, with no due date.
- **Daily attendance snapshot.** Writes one line to the site log with the attendance records of the day. The `EMIS-008` return is built from the attendance records themselves.
- Saving a submission copies **Template Name** and **Return Type** from the template.

See [Scheduled jobs](../administration/scheduled-jobs.md) for how to check that the jobs ran.

## How to verify

- The submission shows the template name and type, a due date and a status.
- A sent return shows the submission date, submitter, method and NEMIS reference.
- An acknowledged return has the acknowledgement attached and the status `Acknowledged`.
- The MoE Return Submissions number card on the Education workspace counts all submissions (see [Dashboard cards and charts](../reports/dashboard-cards-and-charts.md)); open the list to see them by status.

## Common errors and fixes

| Message or symptom | Cause and fix |
|---|---|
| No reminder arrives and the status never becomes `Overdue`. | The submission has no **Due Date**, or its status is already `Submitted`, `Acknowledged` or `Rejected`. Enter the due date while the return is open. |
| The reminder is not seen on screen. | Reminders are sent as realtime events and are not stored. Check the list filtered to the open statuses and sorted by **Due Date**. |
| A user cannot open or change a submission although the role table lists the role. | Individual submissions are limited to **System Manager**, **Head Teacher** and **MoE Reporter** (read only for Head Teacher). Give the user the **MoE Reporter** role. See [MoE Return Submission](../reference/moe-return-submission.md#permissions). |
| The template cannot be changed. | Only a **System Manager** can edit templates. |
| Two submissions exist for one period. | The name carries a running number, so a period can be opened twice. Keep one, and delete the other if it is a duplicate. |

## Related pages

- [MoE Return Template](../reference/moe-return-template.md)
- [MoE Return Submission](../reference/moe-return-submission.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
- [Dashboard cards and charts](../reports/dashboard-cards-and-charts.md)
