---
title: Scheduled Message
order: 410
---

A **Scheduled Message** is one SMS to guardians, written now and sent at a set time. It has an audience (a class, guardians who owe fees, or a named list of guardians), a body and a send time. When you schedule it, the system builds a fixed recipient list of guardian and student pairs in the **Recipients** table (child DocType **Message Recipient**). A background job sends it later, but only when dispatch is switched on in [Education Settings](../getting-started/education-settings.md) and an SMS gateway is configured. Each guardian's Messaging [Guardian Consent](guardian-consent.md) is checked again just before their SMS. See [Scheduled messages](../workflows/scheduled-messages.md) for the full procedure.

![Scheduled Message list showing messages in Draft and Scheduled status](../images/scheduled-message-01-list.png)

![A scheduled message with its Send At time, Scheduled status and two Pending recipients](../images/scheduled-message-02-scheduled-recipients.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Audience | `audience` | Select | Yes | `Class`, `Fees Balance` or `Guardian List`. List column. |
| Filters | `filters` | Code | Yes | A JSON object that selects the audience. `Class`: `{"student_group":"Grade 9 Blue"}`. `Fees Balance`: `{"minimum_balance":5000,"company":"Mwangaza Academy"}` (`company` is optional). `Guardian List`: `{"guardians":["EDU-GRD-2026-00001","EDU-GRD-2026-00002"]}`. |
| Body | `body` | Small Text | Yes | The SMS text. It is sent exactly as typed, with no placeholders. |
| Send At | `send_at` | Datetime | Yes | The earliest time the message may be sent, in the site time zone. List column. |
| Status | `status` | Select |  | `Draft`, `Scheduled`, `Sending`, `Sent` or `Failed`. Default `Draft`. Read-only; changed only by the system. List column. |
| Recipients | `recipients` | Table → Message Recipient |  | Built by **Schedule Message**. Read-only. |

### Message Recipient (child table)

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Guardian | `guardian` | Link → Guardian | Yes | The guardian to text. |
| Student | `student` | Link → Student | Yes | The student this guardian is linked to. A guardian with two children in the audience gets one row per child. |
| Mobile | `mobile` | Data |  | Copied from the Guardian's **Mobile Number** at scheduling, then refreshed just before sending. |
| Result | `result` | Data |  | The outcome for this row (see [Recipient results](#recipient-results)). |

## Naming and type

- Named by random hash (for example `tfgqqseebc`). Not submittable. Changes are tracked.
- Message Recipient is a child table. It exists only inside a Scheduled Message.
- Links to Student Group (through the filters), Company, Guardian and Student. Nothing links to a Scheduled Message.

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Report, Export |
| Bursar | Yes | Yes | Yes |  | Report, Export |
| Head Teacher | Yes | Yes | Yes |  | Report, Export |
| Academic Admin | Yes | Yes | Yes |  | Report, Export |

The **Schedule Message** action (`messaging.schedule`) also requires one of these four roles and write permission on the record. No role has delete permission, and a message that has left Draft cannot be deleted by anyone (see below).

## Status lifecycle

| Status | Set by | Meaning |
|---|---|---|
| Draft | Default on create | You can edit it freely. It has no recipients. |
| Scheduled | **Schedule Message** | The recipient list is fixed. The message is waiting for **Send At**. |
| Sending | Dispatch job | The job has started on this message. |
| Sent | Dispatch job | Every row was handled with no gateway failure. Rows can still show `Skipped: ...`. |
| Failed | Dispatch job | At least one row ended in `Failed: ...`. |

The system does not resend a Failed message. To try again, create a new message.

## Recipient results

| Result | Meaning |
|---|---|
| `Pending` | Set at scheduling. The row has not been processed yet. |
| `Skipped: no mobile number` | The Guardian has no **Mobile Number** at send time. |
| `Skipped: guardian unlinked` | The guardian is no longer in the student's guardians table. |
| `Failed: SMS gateway not configured` | **SMS Settings** has no gateway URL and no app provides an SMS sender. |
| `Skipped: no active consent` | The guardian's latest Messaging decision for this student is not Granted, or there is none. |
| `Submitted to gateway` | The SMS was handed to the gateway. This does not confirm delivery to the handset. |
| `Failed: gateway error` | The gateway call raised an error. Details are in the **Error Log** (`Scheduled guardian message failed`). |

## Controller behaviour

On every save (`messaging.validate_message`):

| Rule | Message |
|---|---|
| Filters are not valid JSON or not an object | `Audience filters must be a JSON object.` |
| Class filters are anything other than one `student_group` string | `Class requires a student_group string.` |
| The student group does not exist | `Student group does not exist.` |
| Fees Balance filters have unknown keys or no `minimum_balance` | `Fees Balance requires minimum_balance and optional company.` |
| `minimum_balance` is zero, negative or not a number | `Minimum balance must be a positive number.` |
| The company does not exist | `Invalid company.` |
| Guardian List filters have no `guardians` list, or the list is empty | `Guardian List requires a non-empty guardians list.` |
| More than 1000 guardian IDs, or an empty ID | `Choose between 1 and 1000 guardian IDs.` |
| A listed guardian does not exist | `An audience guardian does not exist.` |
| Body is empty | `Message body is required.` |
| Editing a message that is no longer Draft | `Scheduled and dispatched messages cannot be edited.` |
| Typing a status or recipient rows by hand | `Use Schedule to build the recipient list.` |

On delete: a message that is not Draft gives `Scheduled and dispatched messages cannot be deleted.`

**Schedule Message** button (Draft messages only, for users who can write). If the form has unsaved changes it shows `Save your changes before scheduling.` It then asks `Schedule this message for the selected audience? Actual sending requires explicit site configuration.` and calls `messaging.schedule`, which:

1. Refuses unless the message is Draft and **Send At** is in the future: `Only draft messages with a future send time can be scheduled.`
2. Resolves the audience to guardian and student pairs:
   - **Class**: active students in the Student Group.
   - **Fees Balance**: students on submitted Fees or Sales Invoices with an outstanding amount at or above `minimum_balance`, limited to `company` if given.
   - **Guardian List**: the listed guardians.

   In every case, only guardians in a student's guardians table are included. If no pair is found: `No linked guardians match the audience.`
3. Writes one `Pending` row per pair, copies each guardian's mobile number, sets Status to Scheduled and replies `Message scheduled. Dispatch requires explicit site configuration.`

Consent is not checked at scheduling, so guardians without consent still appear as `Pending`. They are skipped at send time.

**Dispatch** (`messaging.dispatch_due`, scheduled every 5 minutes; see [Scheduled jobs](../administration/scheduled-jobs.md)) does nothing while **Enable Scheduled Messages** is off. When it is on, the job picks up to 100 Scheduled messages whose **Send At** has passed, oldest first. It marks each one Sending, works through its `Pending` rows in the order of the results table above, then sets Sent or Failed.

## Related pages

- [Scheduled messages](../workflows/scheduled-messages.md)
- [Guardian Consent](guardian-consent.md)
- [Guardian Consent Coverage report](../reports/guardian-consent-coverage.md)
- [Education Settings](../getting-started/education-settings.md)
