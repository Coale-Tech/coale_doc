---
title: Fee Pledge
order: 200
---

A **Fee Pledge** records a guardian's promise to pay a stated amount towards a student's fees by a due date. It is a commitment register, not an accounting document: it posts nothing to the ledger. Payments are ordinary ERPNext **Payment Entries** that point back to the pledge, and the pledge rolls them up into **Met Amount** and **Status**. The Bursar tracks pledges with the [Pledge Status](../reports/pledge-status.md) report; a daily job logs reminders on them. The process is described in [Fee pledges and bursaries](../workflows/fee-pledges-and-bursaries.md).

![Fee Pledge form showing a partly met pledge with its reminder log](../images/fee-pledge-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Student | `student` | Link → Student | Yes | The learner the pledge is for. Shown in the list. Cannot be changed after the first save. |
| Guardian | `guardian` | Link → Guardian | Yes | The person who made the pledge. Must be one of the guardians in the student's **Guardians** table, otherwise save is rejected with `Guardian is not linked to this student`. Cannot be changed after the first save. |
| Fees | `fees` | Link → Fees |  | Optional link to a native Education **Fees** document of the same student (`Fees belongs to another student` otherwise). Not needed when you bill with Fee Schedules and Sales Invoices. Cannot be changed after the first save. |
| Amount | `amount` | Currency | Yes | The pledged amount. Must be positive with at most two decimal places. Cannot be changed after the first save. |
| Pledge Date | `pledge_date` | Date | Yes | Default: today. Cannot be changed after the first save. |
| Due Date | `due_date` | Date | Yes | The date the guardian promised to have paid. Must not be earlier than **Pledge Date**. Editable, so a Bursar can agree a new date with the guardian. |
| Status | `status` | Select |  | `Open`, `Partly Met`, `Met`, `Broken` or `Cancelled`. Default `Open`. Recalculated on every save, see below. |
| Reminder Days Before | `reminder_days_before` | Int |  | How many days before **Due Date** the daily job starts logging reminders. Left blank, it is filled on save from **Pledge Reminder Days Before Due** on the Communications tab of [Education Settings](../getting-started/education-settings.md), or `3` when that is empty. Cannot be negative. |
| Met Amount | `met_amount` | Currency |  | Read-only. The sum of submitted Payment Entries that carry this pledge, plus draft bursary reservations (see below). |
| Reminders | `reminders` | Table → Pledge Reminder |  | Read-only. The reminder log written by the scheduler. |

### Pledge Reminder (child table)

Each row is one log line written by the daily job. The table is read-only on the form and cannot be edited by hand.

| Field label | Fieldname | Type | Description |
|---|---|---|---|
| Sent On | `sent_on` | Datetime | When the job ran. |
| Channel | `channel` | Data | Always `SMS`. |
| Result | `result` | Small Text | What happened: `Disabled`, `No active consent`, `Missing guardian mobile or SMS gateway`, `Dispatched; gateway delivery unconfirmed`, `Dispatch failed; contact the System Manager`. |

## Naming and linked DocTypes

- Name: `EDK-FP-#####` (autoname format). Not submittable; track changes is on. `Pledge Reminder` is a child table (name `EDK-PR-#####`).
- Links to: Student, Guardian, Fees (native Education DocTypes). Referenced by [Bursary Award](bursary-award.md) (**Pledge**) and by the custom **Fee Pledge** field on Payment Entry (see [Custom fields](custom-fields.md)).

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| Bursar | Yes | Yes | Yes |  | report, export, print |
| Head Teacher | Yes |  |  |  | report, export, print |
| Guardian | Yes |  |  |  | report, export, print |

Read access is narrowed by two hooks in `hooks.py` (`has_permission` and `permission_query_conditions`): a user holding any of System Manager, Bursar, Head Teacher, Accounts Manager or Accounts User sees every pledge. Anyone else, including a Guardian portal user, sees only pledges of the students linked to their own Guardian record, and only for `read`, `select` and `print`; a user linked to no student sees nothing. Roles are described on [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

**On save** (`FeePledge.validate`):

1. The amount must be positive with at most two decimal places (`Amount must be positive with at most two decimal places`; a non-number gives `Enter a valid amount`).
2. `Due date cannot precede pledge date`.
3. **Reminder Days Before** is defaulted (see the field table); a negative value gives `Reminder days cannot be negative`.
4. The guardian must belong to the student (`Guardian is not linked to this student`); a **Fees** link must belong to the same student (`Fees belongs to another student`).
5. After the first save, changing student, guardian, fees, amount or pledge date is refused with `Create a new pledge to change its parties or amount`.
6. Reminder rows may only be written by the scheduler: `Reminder logs are maintained by the scheduler`.
7. Setting **Status** to `Cancelled` requires the Bursar role (a user without it gets a plain permission error). Once cancelled, a pledge stays cancelled.
8. **Met Amount** is recomputed (0 on a new pledge) and **Status** is derived, unless the pledge is cancelled:

| Condition (evaluated in this order) | Status |
|---|---|
| Met Amount ≥ Amount | `Met` |
| Due Date is before today | `Broken` |
| Met Amount > 0 | `Partly Met` |
| otherwise | `Open` |

A manual edit of **Status** to anything other than `Cancelled` is therefore overwritten on the next save.

**Met Amount** adds two things: the **Paid Amount** of every submitted Payment Entry whose **Fee Pledge** field names this pledge, and the amounts of bursary allocations whose Payment Entry is still a draft (award in state `Allocated`, linked to this pledge). The draft part means a pledge shows as partly met as soon as the Bursar reserves an award against it, before the payment is posted.

**Triggers.** Submitting or cancelling a linked Payment Entry re-saves the pledge so the roll-up and status refresh. The status of an overdue pledge is also refreshed whenever the daily reminder job re-saves it. Between those events a pledge that has just passed its due date keeps its old status until it is next saved.

**Reminder job.** `bursary.daily_reminders` runs daily (see [Scheduled jobs](../administration/scheduled-jobs.md)) over pledges in status `Open` or `Partly Met`. It skips a pledge until today reaches *Due Date minus Reminder Days Before*, and skips it if a reminder row for today already exists. Otherwise it appends exactly one row per day with `Channel` = `SMS` and a result decided in this order:

| Result | When |
|---|---|
| `No active consent` | The guardian has no latest Messaging consent in state Granted for this student (see [Guardian Consent](guardian-consent.md)). Checked first, even when reminders are switched off. |
| `Disabled` | Consent exists, but **Enable Pledge Reminders** or **Enable Scheduled Messages** (Communications tab of Education Settings) is off. Both default to off. |
| `Missing guardian mobile or SMS gateway` | Enabled, but the guardian has no **Mobile Number** or SMS Settings has no gateway URL. |
| `Dispatched; gateway delivery unconfirmed` | The SMS was handed to the gateway: `Fee pledge <name> is due on <due date>. Please contact the school bursar.` Consent is rechecked immediately before sending. |
| `Dispatch failed; contact the System Manager` | The gateway call raised an error; the error is logged as `Fee pledge reminder failed`. |

The job saves the pledge after appending the row, which also refreshes **Status**: an overdue `Open` pledge becomes `Broken` on that run and then drops out of future runs.

**Deleting.** A pledge with a **Met Amount** or any reminder row cannot be deleted: `Pledges with payments or reminder logs cannot be deleted`. Cancel it instead.

**Buttons.** For a Bursar, on a saved pledge that is not `Met` or `Cancelled`, **Record Payment** opens a new Payment Entry with Payment Type `Receive`, Party Type `Student`, the pledge's student as party, and **Fee Pledge** filled in. That party type posts to the student's own receivable ledger (native **Fees** documents). To record a payment against a Sales Invoice raised from a Fee Schedule, change Party Type to `Customer` and select the student's Customer, then allocate the invoice; the pledge link works with either party type as long as the party is the pledge's student or that student's Customer (`Payment party differs from the pledge student` otherwise). Only a Bursar can submit a Payment Entry that carries a pledge.

## Related pages

- [Fee pledges and bursaries](../workflows/fee-pledges-and-bursaries.md)
- [Pledge Status report](../reports/pledge-status.md)
- [Bursary Award](bursary-award.md)
- [Scheduled messages](../workflows/scheduled-messages.md) and [Parent portal and consent](../workflows/parent-portal-and-consent.md) for the consent and SMS switches
