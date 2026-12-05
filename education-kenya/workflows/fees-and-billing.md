---
title: Fees and billing
order: 80
---

This workflow takes a school from a fee structure to paid invoices: you define separate structures for Day Scholars and Boarders, turn them into a Fee Schedule that bills every enrolled student in one action, and record each payment against the invoice. The Bursary and collections workflows ([Fee pledges and bursaries](fee-pledges-and-bursaries.md), [Electronic collections](electronic-collections.md)) build on the invoices created here.

## Goal

Every enrolled student receives one Sales Invoice per term from the structure that matches their Student Category, the payment is recorded on the invoice, and the guardian receives a payment SMS.

## Before you start

| Need | Detail |
|---|---|
| Roles | **Bursar** (or **Accounts Manager**) sets up and invoices; the Bursar also records payments. See [Roles and permissions](../getting-started/roles-and-permissions.md). |
| Education Settings, Finance tab | **Default Currency**, **Company**, **Cost Center**, **Default Fee Account**. See [Education Settings](../getting-started/education-settings.md). |
| Accounts | A receivable account and an income account for the company, an enabled bank or cash account for payments. |
| Fee Categories | One **Fee Category** per component (Tuition, Activity, Examination, and so on) with an income account for the company in its **Accounting Defaults**. |
| Student Categories | The app creates `Day Scholar`, `Boarder`, `Quarter Boarder` and `Weekly Boarder`. They match the **Boarder Status** options on the Student. |
| People | Students enrolled in a **Program Enrollment** for the academic year (and term), each in a **Student Group** of the program. |

![Education Settings, Finance tab](../images/fees-and-billing-01-education-settings-finance.png)

## Steps

### 1. Set the finance defaults

Open **Education** > **Education Settings**, go to the **Finance** tab and set **Default Currency**, **Company** and **Cost Center**, plus **Default Fee Account**. Save. The currency must be the currency of the company. If you invoice by Sales Order instead of Sales Invoice, tick **Create Sales Order**; to submit invoices as they are created, tick **Auto Submit Sales Invoice**.

### 2. Create a Fee Structure for each Student Category

1. Open the **Fee Structure** list (type `Fee Structure` in the search bar) and choose **Add Fee Structure**.
2. Choose the **Program**, **Academic Year** and the **Student Category** (`Day Scholar` or `Boarder`). Add **Academic Term** if the structure is for one term.
3. Add one row per **Fees Category** under **Components**, with the **Amount** and an optional **Discount (%)**.
4. Choose the **Receivable Account**.
5. In the **Kenya Fee Details** section, set the **CBC Level**, the **Fee Category** (Tuition Fee, Activity Fee, Examination Fee, Development Fund, Maintenance Fee, Library Fee, Laboratory Fee, Sports Fee, Computer/ICT Fee, Transport Fee, Meals Fee, Boarding Fee or Other) and, for a government-regulated structure, tick **Government Regulated**.
6. Save and submit.

Keep one structure per category: a Day Scholar structure and a Boarder structure for the same program and year. Transport and meals are not added to a fee structure; they are billed from their own workflows ([Transport](transport.md) and [Meals and feeding](meals-and-feeding.md)).

![A Day Scholar Fee Structure with the Kenya Fee Details section](../images/fees-and-billing-02-fee-structure.png)

The structure needs a Student Category and the app asks for it when you save: `Student Category is required on a Fee Structure so Day Scholars and Boarders are billed from separate structures.` If **Government Regulated** is ticked without a **CBC Level**, an orange alert reminds you: `Government-regulated fee structures should specify a CBC Level for MoE reporting.` The structure can still be saved.

### 3. Set the Student Category on every enrollment

A Fee Schedule bills a student by the **Student Category** on their **Program Enrollment**. When you save an enrollment, the app copies the student's **Boarder Status** into **Student Category** if it is blank. For the current or a future academic year the category must end up set; otherwise saving stops with:

`Set the Student Category (or the Boarder Status on student {0}) before enrolling them in {1}. Fee Schedules bill Day Scholars and Boarders by this category.`

Enrollments for past academic years may stay without a category.

![A Program Enrollment with its Student Category](../images/fees-and-billing-06-program-enrollment-category.png)

### 4. Create the Fee Schedule

1. Open the submitted Fee Structure and press **Create Fee Schedule**. A structure with an **Academic Term** opens one new Fee Schedule for that term. A structure without a term opens a dialog: choose the **Fee Plan** (Monthly, Quarterly, Semi-Annually, Term-Wise or Annually), adjust the amount of each instalment so the amounts add up to the structure total (otherwise `Total amount in the table should be equal to the total amount from fee structure`), add the **Student Groups** (only groups of the same program, year, term and Student Category are offered; a row without a group gives `Student Group is mandatory`) and press **Create**. The message `{0} Fee Schedule(s) created` confirms.
2. The schedule copies the **Fee Structure**, **Student Category**, **Program**, **Academic Year**, **Academic Term** and the component rows.
3. Open the schedule, add or check the **Student Groups**, set the **Posting Date** and **Due Date**, and tick **Send Payment Request Email** if the guardian should receive a payment request.
4. Save and submit. The status becomes **Invoice Pending** (or **Order Pending** when **Create Sales Order** is on).

The Fee Schedule needs a Student Category that equals the structure's: `Student Category is required: a Fee Schedule without one bills every enrolled student.` and `Fee Schedule category {0} does not match Fee Structure {1}, which is for category {2}.` (`{2}` shows `(none)` for a structure with no category).

![A submitted Fee Schedule waiting to be invoiced](../images/fees-and-billing-04-fee-schedule-pending.png)

### 5. Bill the students

On the submitted schedule, choose **Create Sales Invoice** (or **Create Sales Order**). The status moves through **In Process** to **Invoice Created**, and the dashboard counts the invoices.

![A Fee Schedule after invoicing](../images/fees-and-billing-03-fee-schedule-created.png)

Open **Accounts → Sales Invoice** and filter by the Fee Schedule to review the invoices. By default they are saved as **Draft**: review and submit them (select all, then **Actions → Submit**), or turn on **Auto Submit Sales Invoice** beforehand.

![The two draft invoices created by the schedule](../images/fees-and-billing-05-invoices-from-schedule.png)

### 6. Record the payment

1. Open the submitted Sales Invoice and choose **Create → Payment**, or open **Accounts → Payment Entry**, choose **Receive**, party type Customer, and pick the student's Customer.
2. Select the invoice in **Payment References**, enter the amount and the **Account Paid To**, and give the **Cheque/Reference No** (receipt or M-Pesa code).
3. Submit.

M-Pesa Paybill payments received on the school's Paybill create this Payment Entry for the Bursar after approval, see [Electronic collections](electronic-collections.md). Pledges and bursary awards also pay invoices through a Payment Entry, see [Fee pledges and bursaries](fee-pledges-and-bursaries.md).

### 7. The payment SMS

When a Payment Entry that settles a student's Sales Invoice is submitted, the **Fee Payment SMS** notification sends this text to the invoice's Customer **Mobile No**:

`Fees payment of {amount} for {customer name} received, receipt {payment entry}. New balance: {outstanding}. Thank you. {company}`

Edit the wording or switch it off on the **Notification** list (search for **Fee Payment SMS**). It needs an SMS gateway in **SMS Settings** and a mobile number on the Customer.

![The Fee Payment SMS notification](../images/fees-and-billing-07-fee-payment-sms-notification.png)

### 8. Library fines

A student's library fine becomes a draft Sales Invoice for the same Customer and is submitted and paid like any other invoice. See [Library circulation](library-circulation.md).

## What happens in the background

- Saving a Fee Structure checks the Student Category (and the CBC Level for government-regulated ones). Submitting it creates an Item for every Fee Category component that does not have one.
- Saving a Fee Schedule checks that its category and Fee Structure agree. It also warns when a component is not part of the Fee Structure, or when the total exceeds the structure's total.
- **Create Sales Invoice** picks the submitted Program Enrollments that match the schedule's academic year, term and **Student Category** for each Student Group, and creates one invoice per student with quantity 1 for every component. A student without a Customer gets one. With more than 10 students the work is queued and needs a bench worker; with 10 or fewer it runs immediately.
- If any invoice cannot be created, no invoices are kept, the status becomes **Failed** and the **Error Log** field on the schedule explains why.
- A submitted payment refreshes the invoice's outstanding amount and, for pledges, awards and collections, the linked records ([Fee Pledge](../reference/fee-pledge.md), [Bursary Award](../reference/bursary-award.md), [Electronic Collection](../reference/electronic-collection.md)).

## How to check it worked

1. The Fee Schedule shows **Invoice Created** and its dashboard lists one invoice per enrolled student of the groups.
2. The invoices carry the amounts of the Fee Structure for the right Student Category (for example Sh 22,000 for the Day Scholar structure).
3. After the payment is submitted, the invoice **Outstanding Amount** is reduced and the status is **Partly Paid** or **Paid**.
4. If the SMS gateway and the Customer mobile number are set, the Communication shows the SMS.

## Common problems

| Message or symptom | Meaning and fix |
|---|---|
| `Student Category is required on a Fee Structure so Day Scholars and Boarders are billed from separate structures.` | Choose the category on the Fee Structure. |
| `Student Category is required: a Fee Schedule without one bills every enrolled student.` | Choose the category on the Fee Schedule. |
| `Fee Schedule category {0} does not match Fee Structure {1}, which is for category {2}.` | Use the category of the structure, or the structure of the category. |
| `Set the Student Category (or the Boarder Status on student {0}) before enrolling them in {1}. ...` | Set the Student Category on the enrollment, or the Boarder Status on the Student. |
| `Accounting Defaults are not set in row {0} for component {1}` | Add an income account for the company in the Fee Category's **Accounting Defaults**. |
| `Discount cannot be greater than 100%  in row {0}` | Reduce the discount on the component. |
| Schedule status is **Failed** | Read the **Error Log** field, correct it (for example the company currency and the receivable account currency must match), and create the schedule again. |
| No invoices after **Create Sales Invoice** for more than 10 students | The work is queued; a bench worker must be running. |
| No payment SMS | Check **SMS Settings**, the Customer **Mobile No**, and that the notification is enabled. |

> **Unverified:** SMS delivery was not exercised because the sandbox has no SMS gateway. Invoice creation was run for schedules of up to two students, so the queued path (more than 10 students) was not run.

## Related pages

- [Education Settings](../getting-started/education-settings.md)
- [Fee pledges and bursaries](fee-pledges-and-bursaries.md)
- [Electronic collections](electronic-collections.md)
- [Library circulation](library-circulation.md)
- [Custom fields added by the app](../reference/custom-fields.md)
