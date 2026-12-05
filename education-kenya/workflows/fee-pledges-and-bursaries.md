---
title: Fee pledges and bursaries
order: 90
---

This workflow covers money that is promised rather than paid. A guardian can promise to pay a stated amount by a date (a **Fee Pledge**), and a sponsor can agree to fund part of a student's fees (a **Bursary Award**). The Bursar tracks both, the Head Teacher approves awards, and every payment still reaches the books through an ordinary ERPNext Payment Entry that the Bursar submits.

## Goal

Pledges show how much of each promise has been met and send a consent-gated reminder before the due date. Bursary awards are approved once, applied to the student's invoices in steps, and each step is a draft Payment Entry waiting for the Bursar.

## Before you start

| Need | Detail |
|---|---|
| Roles | **Bursar** prepares pledges, sponsors and awards, allocates and submits payments. **Head Teacher** approves or rejects awards. See [Roles and permissions](../getting-started/roles-and-permissions.md). |
| Education Settings | Finance tab: **Company**, **Default Currency**, **Cost Center**, **Default Payment Account** and **Default Mode of Payment**. Allocation stops until all five are set. See [Education Settings](../getting-started/education-settings.md). |
| Invoices | A submitted **Sales Invoice** (or **Fees**) with an outstanding balance for the student, see [Fees and billing](fees-and-billing.md). |
| People | The **Student**, a **Guardian** linked to that student, and for sponsors a **Customer** for the sponsor. |
| Reminders (optional) | The guardian's messaging consent, **Enable Pledge Reminders** and **Enable Scheduled Messages** on the Communications tab, and an SMS gateway in **SMS Settings**. |

## Steps

### 1. Record a fee pledge

1. Open the **Fee Pledge** list and choose **Add Fee Pledge**.
2. Choose the **Student** and a **Guardian** of that student. Enter the **Amount** the guardian promised, the **Pledge Date** and the **Due Date**. Optionally link a **Fees** document and set **Reminder Days Before** (how many days before the due date the reminder is sent).
3. Save. The status is **Open** and **Met Amount** is zero.

![The Fee Pledge list](../images/fee-pledge-02-list.png)

The pledge keeps its parties and amount after the first save: change them by creating a new pledge (`Create a new pledge to change its parties or amount`). See [Fee Pledge](../reference/fee-pledge.md) for every field.

### 2. Record payments against a pledge

Open the pledge and press **Record Payment**. A Payment Entry opens with type Receive, the student as the party and the pledge filled in. To pay an invoice raised from a Fee Schedule, change Party Type to Customer, choose the student's Customer and allocate the invoice. Submit it (the Bursar only).

After the entry is submitted, the pledge's **Met Amount** and **Status** are refreshed: **Partly Met** while some of the amount is paid, **Met** when the amount is reached, **Broken** when the due date has passed with the pledge unmet. A Bursar can also set the status to **Cancelled** for a pledge that is withdrawn.

![A partly met pledge with its reminder log](../images/fee-pledge-01-form.png)

### 3. The pledge reminder

Every day the scheduler looks at pledges that are **Open** or **Partly Met** and have reached their reminder day. For each one it adds one line to the **Reminders** table. The text of the SMS is `Fee pledge {name} is due on {date}. Please contact the school bursar.` The line's **Result** tells what happened:

| Result | Meaning |
|---|---|
| `No active consent` | The guardian has not granted messaging consent for this student. Nothing is sent. |
| `Disabled` | Consent exists, but **Enable Pledge Reminders** or **Enable Scheduled Messages** is off. |
| `Missing guardian mobile or SMS gateway` | The guardian has no mobile number or SMS Settings has no gateway URL. |
| `Dispatched; gateway delivery unconfirmed` | The SMS was handed to the gateway. |
| `Dispatch failed; contact the System Manager` | The gateway call raised an error, which is logged as `Fee pledge reminder failed`. |

The job needs the scheduler running. See [Scheduled jobs](../administration/scheduled-jobs.md) and, for consent, [Guardian Consent](../reference/guardian-consent.md).

### 4. Register a bursary sponsor

Open the **Bursary Sponsor** list and choose **Add Bursary Sponsor**. Enter the **Sponsor Name**, choose the **Customer** that represents the sponsor, and optionally add **Contact** details. Save.

![The Bursary Sponsor list](../images/fee-pledges-and-bursaries-03-sponsor-list.png)

See [Bursary Sponsor](../reference/bursary-sponsor.md).

### 5. Prepare the award

1. Open the **Bursary Award** list and choose **Add Bursary Award**.
2. Choose the **Sponsor** and **Student**. Enter the **Amount** (the ceiling the sponsor will pay), the **Basis** (the reason for the award) and the **Valid From** and **Valid To** dates.
3. Optionally choose a **Pledge** of the same student; allocations then count towards that pledge.
4. Save. The **Workflow State** is **Draft**.
5. When the paperwork is ready, open **Actions** and choose **Submit for Approval**. The award becomes **Pending Approval**.

![An award in Draft with the Submit for Approval action](../images/fee-pledges-and-bursaries-04-award-draft-actions.png)

After the award leaves Draft, its sponsor, student, amount, basis, dates and pledge are locked (`Submitted award details are protected`).

### 6. Approve or reject (Head Teacher)

The Head Teacher opens the award in **Pending Approval** and chooses **Approve Award** or **Reject Award** from **Actions**. Approval makes the award **Approved**; rejection is final and cannot be reversed.

![An award waiting for the Head Teacher](../images/fee-pledges-and-bursaries-05-award-pending-actions.png)

![An approved award with the Allocate Bursary button](../images/fee-pledges-and-bursaries-06-award-approved.png)

### 7. Allocate the award to an invoice

1. On an **Approved** (or **Allocated**) award, press **Allocate Bursary**.
2. Choose the **Target Type** (**Sales Invoice** or **Fees**), the invoice or Fees document, and the **Amount** to apply. The target must be submitted, have an outstanding balance at least equal to the amount, and belong to the student.
3. Press **Create Draft Payment Entry**. The message `Draft Payment Entry created; Bursar submission is required` appears and the draft Payment Entry opens.

![The Allocate Bursary dialog](../images/fee-pledges-and-bursaries-07-allocate-dialog.png)

The award becomes **Allocated** and **Allocated Amount** grows. You can allocate again until the award amount is used up (`Allocation exceeds the award amount`) or its **Valid To** date passes (`Award is outside its validity dates`). Allocating the same amount to the same invoice again returns the existing draft instead of creating a second one.

![An allocated award with its allocation row](../images/bursary-award-01-form.png)

### 8. Submit the Payment Entry

Review the draft Payment Entry: the party is the student's Customer (not the sponsor's), the **Bursary Award** and **Fee Pledge** fields are filled in and the invoice is listed in **Payment References**. A **Bursar** submits it. Discounted invoices and invoices with payment-term allocations must be paid through the standard Payment Entry form instead.

![The draft Payment Entry created by the allocation](../images/fee-pledges-and-bursaries-09-draft-payment-entry.png)

Cancelling the draft or the submitted entry frees that part of the award for a new allocation.

### 9. Review the position

The award list shows every award with its state, and the two reports give the overview: [Pledge Status](../reports/pledge-status.md) and [Bursary Allocation](../reports/bursary-allocation.md).

![The Bursary Award list](../images/bursary-award-02-list.png)

## What happens in the background

- A pledge's **Met Amount** adds the submitted Payment Entries that carry the pledge, plus the awards' draft allocations for it, so the pledge shows progress as soon as a bursary is reserved.
- A Payment Entry with a pledge or award can only be submitted by a Bursar, and its amount, party and references must still match the reservation; otherwise submission stops with a message such as `Payment amount differs from the award reservation`.
- Submitting or cancelling the Payment Entry refreshes the award's **Allocated Amount** and the pledge's **Met Amount** and status.
- Pledges, sponsors and awards cannot be removed once they have history: a pledge with payments or reminders cannot be deleted (`Pledges with payments or reminder logs cannot be deleted`), and only an unallocated Draft award can be deleted.
- Users without a finance role (for example a Guardian) see only the pledges and awards of their own students.

## How to check it worked

1. The pledge shows the right **Met Amount** and **Status**, and the **Reminders** table has one line per day a reminder was due.
2. The award shows **Allocated** with a row per allocation, each with its Payment Entry.
3. In the sandbox, award `EDK-BA-00128` (amount Sh 8,000) has Sh 6,000 allocated to invoice `ACC-SINV-2026-00005`; its draft Payment Entry `ACC-PAY-2026-00003` is waiting for the Bursar, and pledge `EDK-FP-00075` (Sh 10,000) shows Sh 6,000 met and is **Partly Met**.
4. After the Bursar submits the entry, the invoice's outstanding amount is reduced and the guardian receives the [fee payment SMS](fees-and-billing.md).

## Common problems

| Message | Meaning and fix |
|---|---|
| `Configure company, currency, payment account, payment mode and cost center in Education Settings (Finance tab)` | Fill the Finance tab fields. |
| `Only approved awards can be allocated` | The award is not Approved or Allocated. Get the Head Teacher's approval. |
| `Award is outside its validity dates` | Today is before **Valid From** or after **Valid To**. |
| `Allocation exceeds the award amount` | The allocations would pass the award ceiling. Lower the amount. |
| `A different allocation already exists for this invoice` | A draft or submitted allocation of another amount exists for that invoice. Cancel it first. |
| `Select a submitted target with an outstanding balance` | The invoice is a draft, cancelled, or already paid. |
| `Invoice does not belong to this student's Customer` | Pick the invoice of the student's own Customer. |
| `Amount exceeds the outstanding balance` | Reduce the amount to the invoice's outstanding. |
| `Use the standard Payment Entry form for invoices with discounts or payment-term allocations` | Pay that invoice from the Payment Entry form. |
| `Use the Allocate Bursary button to choose a target and create a draft Payment Entry` | Do not move an award to Allocated from the Actions menu. |
| `Guardian is not linked to this student` | Choose a Guardian from the student's own record. |
| `Create a new pledge to change its parties or amount` | Create a new pledge instead of editing the original. |
| `Payment party differs from the pledge student` | The party of the Payment Entry must be the pledge's student or that student's Customer. |

> **Unverified:** the approval step was run by a user holding both the Bursar and Head Teacher roles, not by separate people. SMS delivery of reminders was not exercised because the sandbox has no SMS gateway and the scheduler is not running.

## Related pages

- [Fee Pledge](../reference/fee-pledge.md)
- [Bursary Award](../reference/bursary-award.md)
- [Bursary Sponsor](../reference/bursary-sponsor.md)
- [Pledge Status report](../reports/pledge-status.md)
- [Bursary Allocation report](../reports/bursary-allocation.md)
- [Fees and billing](fees-and-billing.md)
