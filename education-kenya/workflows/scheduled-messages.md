---
title: Scheduled messages
order: 160
---

This page shows how to send one SMS to a group of guardians at a set time: a class, families who owe fees, or a list of guardians you pick. You write a [Scheduled Message](../reference/scheduled-message.md), choose who receives it and when, and schedule it. A background job sends it when the time comes. A guardian only receives the SMS if their latest Messaging [Guardian Consent](../reference/guardian-consent.md) for the student is Granted at the moment of sending. The page also covers the two other SMS features in the app: fee pledge reminders and the fee payment receipt SMS.

## Before you start

- You need the **System Manager**, **Bursar**, **Head Teacher** or **Academic Admin** role (see [Roles and permissions](../getting-started/roles-and-permissions.md)).
- Guardians must be linked to their students (the **Guardians** table on the Student) and must have a **Mobile Number** on the Guardian record.
- Guardians must have granted Messaging consent, on the portal or on paper. See [Parent portal and consent](parent-portal-and-consent.md). Use the [Guardian Consent Coverage report](../reports/guardian-consent-coverage.md) to see who has not.
- For the SMS to actually go out, a System Manager must:
  - configure **SMS Settings** (the SMS gateway URL and parameters), and
  - tick **Enable Scheduled Messages** on the **Communications** tab of [Education Settings](../getting-started/education-settings.md).

  Both are off on a new site. While either is missing, you can still write and schedule messages, but none are sent.

## Steps

### 1. Switch on sending (System Manager, once)

Go to **Education > Settings > Education Settings** and open the **Communications** tab. Tick **Enable Scheduled Messages** and save. The same tab holds the pledge reminder settings described [below](#fee-pledge-reminders).

![Communications tab of Education Settings with Pledge Reminder Days Before Due, Enable Pledge Reminders and Enable Scheduled Messages](../images/scheduled-messages-02-communications-tab.png)

Then set up the gateway in **SMS Settings** (search for it in the awesome bar). Your SMS provider gives you the gateway URL and parameter names.

### 2. Write the message

Go to **Education > Parents > Scheduled Message** and click **+ Add Scheduled Message**. Fill in:

- **Audience**: `Class`, `Fees Balance` or `Guardian List`.
- **Filters**: a short JSON object that matches the audience:

  | Audience | Filters example | Who is included |
  |---|---|---|
  | Class | `{"student_group":"Grade 9 Blue"}` | Linked guardians of every active student in the Student Group. |
  | Fees Balance | `{"minimum_balance":5000,"company":"Mwangaza Academy"}` | Linked guardians of students with a submitted Fees record or Sales Invoice that has at least 5,000 outstanding. `company` is optional. |
  | Guardian List | `{"guardians":["EDU-GRD-2026-00001","EDU-GRD-2026-00002"]}` | The listed guardians (1 to 1000), for each student they are linked to. |

- **Body**: the SMS text, sent exactly as written. Keep it short; long texts may be split or charged as several SMS by your provider.
- **Send At**: the earliest date and time to send. The time zone is shown under the field.

Click **Save**. The message stays in **Draft**, and you can change it as often as you like.

![A draft Scheduled Message with Guardian List audience, filters, body and send time, and the Schedule Message button](../images/scheduled-messages-01-draft-form.png)

### 3. Schedule it

On the saved draft, click **Schedule Message** and confirm the prompt `Schedule this message for the selected audience? Actual sending requires explicit site configuration.` The system:

- builds the **Recipients** table with one row per guardian and student, the guardian's mobile number and the result `Pending`;
- sets **Status** to **Scheduled**;
- shows `Message scheduled. Dispatch requires explicit site configuration.`

From now on the message cannot be edited or deleted. To change it, create a new message. Consent is checked at send time, not here, so a guardian without consent still appears as `Pending` until the send runs.

![A scheduled message for the Grade 9 Blue class with two Pending recipients](../images/scheduled-message-02-scheduled-recipients.png)

### 4. Let it send

A background job runs every 5 minutes (see [Scheduled jobs](../administration/scheduled-jobs.md)). Once **Send At** has passed, it picks up the message, sets it to **Sending**, and for each `Pending` row:

1. reads the guardian's current mobile number,
2. checks the guardian is still linked to the student,
3. checks an SMS gateway is configured,
4. checks the guardian's latest Messaging consent is Granted,
5. hands the SMS to the gateway.

The message ends as **Sent**, or **Failed** if any row failed. Each run handles at most 100 due messages, oldest **Send At** first. Later ones wait for the next run.

## What happens in the background

- Sending is off by default. While **Enable Scheduled Messages** is unticked, the job does nothing, and scheduled messages wait in Scheduled status. If you tick it later, overdue messages are sent on the next run.
- Revoking consent takes effect for messages already scheduled, because consent is checked immediately before each SMS.
- The app records `Submitted to gateway` when the gateway accepts the SMS. It does not receive delivery reports, so this does not prove the phone received it.

## Check the result

Open the message. **Status** shows Sent or Failed, and the **Result** column of each recipient row shows what happened:

| Result | What to do |
|---|---|
| `Submitted to gateway` | Nothing. The SMS was handed to your provider. |
| `Skipped: no active consent` | Ask the guardian to grant Messaging consent, then send a new message if needed. |
| `Skipped: no mobile number` | Add a **Mobile Number** to the Guardian. |
| `Skipped: guardian unlinked` | The guardian was removed from the student after scheduling. No action needed. |
| `Failed: SMS gateway not configured` | Configure **SMS Settings**, then create and schedule a new message. |
| `Failed: gateway error` | Check the **Error Log** for `Scheduled guardian message failed` and your provider's account. |

The **Scheduled Message** list shows the status of every message.

![Scheduled Message list with Draft and Scheduled messages](../images/scheduled-message-01-list.png)

## Fee pledge reminders

When a guardian has an open [Fee Pledge](../reference/fee-pledge.md), a daily job texts them as the due date approaches. They get one reminder per day, starting **Reminder Days Before Due** days before the due date (the default for new pledges comes from **Pledge Reminder Days Before Due** on the Communications tab). The SMS reads `Fee pledge <pledge> is due on <date>. Please contact the school bursar.`

A reminder is only sent when all of these are true:

- **Enable Pledge Reminders** and **Enable Scheduled Messages** are both ticked;
- the guardian's latest Messaging consent for the student is Granted;
- the guardian has a mobile number and SMS Settings has a gateway URL.

Every day the job still logs a row in the pledge's **Reminders** table, with a result such as `Disabled`, `No active consent`, `Missing guardian mobile or SMS gateway`, `Dispatched; gateway delivery unconfirmed` or `Dispatch failed; contact the System Manager`. See [Fee pledges and bursaries](fee-pledges-and-bursaries.md).

## Fee payment receipt SMS

The app installs an SMS notification named **Fee Payment SMS** (enabled on install; the school can edit or disable it under **Notification**). When a receipt **Payment Entry** is submitted against a student's Sales Invoice, the notification texts the **Mobile No** of the invoice's Customer:

`Fees payment of <amount> for <customer> received, receipt <payment entry>. New balance: <outstanding>. Thank you. <company>`

This SMS works independently of scheduled messages: it does not use the **Enable Scheduled Messages** switch or Messaging consent. It is sent only if SMS Settings is configured and the Customer has a mobile number. Re-installing or migrating the app does not overwrite a Fee Payment SMS that the school has edited. See [Fees and billing](fees-and-billing.md).

## Common problems

| Problem | Cause and fix |
|---|---|
| `Only draft messages with a future send time can be scheduled.` | **Send At** is in the past, or the message is already scheduled. Set a future time and save before scheduling. |
| `No linked guardians match the audience.` | The class has no active students with guardians, no student owes that much, or the listed guardians are not linked to any student. |
| `Student group does not exist.` | Check the exact Student Group name in the filters, including capital letters. |
| `Audience filters must be a JSON object.` | Use double quotes and curly braces, for example `{"student_group":"Grade 9 Blue"}`. |
| `Minimum balance must be a positive number.` | Write the amount as a number without quotes, for example `5000`. |
| `Scheduled and dispatched messages cannot be edited.` | Create a new message instead. |
| Message stays in Scheduled after its time | **Enable Scheduled Messages** is off, or the scheduler is disabled on the site. |
| `Save your changes before scheduling.` | Save the form, then click **Schedule Message**. |
