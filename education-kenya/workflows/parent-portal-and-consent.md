---
title: Parent portal and consent
order: 150
---

Guardians use the self-service page at `/guardian` on the school's website. There they can see their children's fees, pledges and bursaries, library loans, class timetable and published results. They can also grant or revoke consent and make a Senior School pathway choice. This page explains how the school gives a guardian access, what the guardian sees, how consent is recorded on the portal or from a signed paper form, how results are released to families, and how sign-ins are audited. Every consent decision is stored as a [Guardian Consent](../reference/guardian-consent.md) record, and every guardian sign-in creates a [Parent Login Log](../reference/parent-login-log.md) row.

## Before you start

- To set up guardian access you need the **System Manager** role, or a role that can create Users and edit Guardians and Students.
- To record a paper consent form you need the **System Manager** role. **Bursar**, **Head Teacher** and **Academic Admin** can read consent but cannot record it. See [Roles and permissions](../getting-started/roles-and-permissions.md).
- To publish results you need **System Manager**, **Academic Admin** or **Head Teacher**.
- Each guardian needs a **Guardian** record with a **Mobile Number** (for SMS) and an **Email Address**.

## Steps

### 1. Give the guardian access (school office)

1. Open the **Guardian** record (**Education > Student Management > Guardian**) and check the **Email Address** and **Mobile Number**.
2. Create a website **User** for the guardian with that e-mail address and give it the **Guardian** role.
3. Set the user in the Guardian's **User** field. If you leave **User** empty, the portal still recognises a signed-in user whose e-mail matches the Guardian's **Email Address**.
4. Open each child's **Student** record and add the Guardian to the **Guardians** table.

The portal only ever shows children whose Student record lists the guardian. Learners whose Student record has a **User** can also sign in to `/guardian` and see their own records. They can make a pathway choice but cannot record consent.

### 2. The guardian signs in

The guardian opens `/guardian`. If they are not signed in, the page shows **Sign in**, which goes to the login page and returns to `/guardian` afterwards.

![Guardian self-service page before sign-in, with the Sign in button](../images/parent-portal-and-consent-01-signed-out.png)

Each sign-in writes a Parent Login Log row for every Guardian record the user owns (see [step 7](#7-review-guardian-sign-ins-school-office)). If no child is linked yet, the page says `No students are linked to your account. Contact the school office to verify your guardian link.`

### 3. Choose a child and a section

The **Student** list at the top shows every linked child. The guardian picks one and clicks **View student**. The tabs show:

| Tab | What it shows |
|---|---|
| **Fees** | Submitted Fees records and Sales Invoices for the child, with date, due date, amount and balance. |
| **Pledges and bursaries** | The child's [Fee Pledges](../reference/fee-pledge.md) (amount, met, due, status) and [Bursary Awards](../reference/bursary-award.md) (amount, allocated, valid until, status). |
| **Library** | Library loans: copy, due, returned, status and fine. See [Library circulation](library-circulation.md). |
| **Timetable** | Course Schedules of the child's active Student Groups: course, date, time and room. |
| **Published results** | Submitted Assessment Results that the school has released (see [step 6](#6-release-results-to-families-academic-staff)): course, term, score, maximum and grade. |
| **Consent** | The guardian's latest decision for each consent purpose, and the form to change it. |
| **Pathways** | The child's Senior School pathway choice for the current academic year. |

Lists show 20 rows per page, with **Previous page** and **Next page** buttons. An empty section reads `No records in this section. If you expected a record, contact the school office.`

![Guardian portal for Hassan Ibrahim showing the tabs and the Fees section](../images/parent-portal-and-consent-02-fees-tab.png)

### 4. Record consent on the portal (guardian)

Open the **Consent** tab. **Your consent decisions** lists the latest decision for each purpose, or `Not granted` if there is none:

| Purpose | What it controls |
|---|---|
| Messaging | SMS from [Scheduled Messages](scheduled-messages.md) and fee pledge reminders. Checked immediately before each SMS. |
| Data Sharing | Required before a [pathway choice](pathway-choice-and-placement.md) can be submitted, approved or placed. |
| Photo | Recorded and reported. The app does not act on it automatically. |
| Trip | Recorded and reported. The app does not act on it automatically. |

![Consent tab before any decision: every purpose shows Not granted](../images/parent-portal-and-consent-03-consent-tab.png)

Choose a **Purpose**, choose **Grant consent** or **Revoke consent** under **Decision**, and click **Record consent decision**. The page shows `Consent decision recorded.` and the list updates. If the user owns several Guardian records linked to this child, the decision is recorded for each of them. Earlier decisions stay in the history; to change a decision, record a new one.

![Consent tab after granting Messaging and Data Sharing consent](../images/parent-portal-and-consent-05-consent-recorded.png)

### 5. Record consent from a paper form (System Manager)

When a guardian returns a signed paper form, go to **Education > Parents > Guardian Consent** and click **+ Add Guardian Consent**. Fill in:

- **Guardian** and **Student** (the guardian must be in the student's guardians table);
- **Purpose** and **Status** (Granted or Revoked);
- **Captured Via** = `Paper` (the form defaults to `Portal`).

Click **Save**. Keep the signed form on file. A saved consent cannot be edited or deleted. If the guardian changes their mind, record a new decision. `USSD` cannot be used yet: `USSD consent is unavailable until an aggregator is configured.`

![New Guardian Consent form with Guardian, Student, Purpose, Status and Captured Via](../images/parent-portal-and-consent-04-paper-consent-new.png)

The **Guardian Consent** list shows every decision. Use the [Guardian Consent Coverage report](../reports/guardian-consent-coverage.md) to find guardians who have not decided.

![Guardian Consent list with Granted and Revoked decisions](../images/guardian-consent-01-list.png)

### 6. Release results to families (academic staff)

Results reach the portal only when the school releases them. Open a submitted **Assessment Result**, tick **Guardian Published** ("Release submitted results to linked guardians and the student.") and click **Update**. The field can be changed after submission. Only **System Manager**, **Academic Admin** and **Head Teacher** can see or change it. Untick it to withdraw the result from the portal. Draft and cancelled results never appear on the portal.

![Submitted Assessment Result with the Guardian Published checkbox](../images/parent-portal-and-consent-08-guardian-published.png)

### 7. Review guardian sign-ins (school office)

Go to **Education > Parents > Parent Login Log**. Each row shows the Guardian, the user, the time of the sign-in and the IP address. These rows are written only by the sign-in process and cannot be created, changed or deleted by hand.

![Parent Login Log list with guardian sign-ins](../images/parent-login-log-01-list.png)

## What happens in the background

- On every page and action, the portal checks that the signed-in user is linked to the child: either the child's own user, or a user who owns a Guardian in the child's guardians table. Otherwise it shows `You are not linked to this student.`
- Portal consent decisions are saved with **Captured Via** = `Portal` and the server time in **Captured On**. A guardian cannot record Paper or USSD consent, or consent for a child they are not linked to.
- If any portal action raises an error (for example, a validation error), the whole action is undone and the error message is shown at the top of the tab.
- Revoking Messaging consent also stops messages that were already scheduled, because consent is checked immediately before each SMS.

## For integrators

The portal page is built on whitelisted methods in `frappe_education_kenya.portal`. They are callable by a signed-in guardian or learner for a linked child:

| Method | HTTP | Purpose |
|---|---|---|
| `fee_statement(student, start, limit)` | GET | Fees and Sales Invoices |
| `pledges(student, start, limit)` | GET | Fee pledges and bursary awards |
| `library_items(student, start, limit)` | GET | Library loans |
| `timetable(student, start, limit)` | GET | Course Schedules |
| `results(student, start, limit)` | GET | Published, submitted Assessment Results |
| `set_consent(student, purpose, granted)` | POST | Record a consent decision (guardians only); `granted` is a boolean |
| `choose_pathway(student, first, second, rationale)` | POST | Create or update the Draft pathway choice |
| `submit_pathway(student, name)` | POST | Apply **Submit Choice** to the Draft choice |

The GET methods return `{"data": [...], "start", "limit", "has_more"}` (`fee_statement` returns one such page each for fees and invoices). `limit` must be 1 to 100 and `start` cannot be negative: `Page size must be between 1 and 100; start cannot be negative.`

## Common problems

| Problem | Cause and fix |
|---|---|
| `No students are linked to your account. Contact the school office to verify your guardian link.` | The Guardian is not in any Student's guardians table, or the Guardian's **User** is not this user and its e-mail does not match. Fix the links in step 1. |
| `You are not linked to this student.` | The guardian opened a link for a child they are not linked to. |
| `Only a linked guardian can grant or revoke consent.` | A learner signed in. Only a guardian can record consent. |
| `Guardians must record consent through the portal.` | A user without the System Manager role tried to record Paper consent in Desk. |
| `Guardian is not linked to this student.` | The Guardian on a paper consent is not in the Student's guardians table. Add the guardian first. |
| `Consent history cannot be edited. Create a new consent decision.` | Record a new decision instead of editing the old one. |
| `Choose grant or revoke.` | The guardian submitted the consent form without choosing a decision. |
| A result does not appear on the portal | The result is not submitted, or **Guardian Published** is not ticked. |
