---
title: Hearings and reminders
order: 20
---

A **Case Hearing** records one court appearance for a matter: when, where, before which judge, and what happened. Creating and updating hearings drives the case status, the reminder emails and the attendance fee notes. Field detail is in [Case Hearing](../reference/case-hearing.md).

## 1. Schedule a hearing

Go to **Legal Practice > Case Hearing > New**. Name series `CH-.#####`.

![Case Hearing form](../images/hearings-and-reminders-01-hearing-form.png)

| Field | Required | Notes |
|---|---|---|
| Case | Yes | The Legal Case. |
| Court, Judge | No | Link to the master records. |
| Hearing Date | Yes | Must not be in the past for a new hearing. |
| Hearing Time | No | |
| Hearing Type | No | Mention, Full Hearing, Ruling, Directions or Settlement Conference. |
| Status | No | Scheduled (default), Completed, Adjourned or Cancelled. |
| Outcome | No | Granted, Denied or Adjourned. Appears once the status is not Scheduled. |
| Next Hearing Date | No | Appears when the outcome is Adjourned. |
| Notes, Attendees | No | |

If the hearing date is earlier than today, saving a new hearing stops with `Hearing date cannot be in the past`. (Imported hearings skip this check so that history can be loaded.)

When the hearing is created, the case moves to **Hearing Scheduled**, unless the case is already Ready for Review, Pending Judgement, Judgement Delivered, Closed or Archived.

## 2. Actions on the hearing

Open the **Actions** menu on a saved hearing.

![Actions menu on the hearing form](../images/hearings-and-reminders-02-actions-menu.png)

| Action | What it does |
|---|---|
| Add Legal Fee | Always on a saved hearing. Opens a new [Legal Fee](../reference/legal-fee.md) dialog for the hearing's case. |
| File Fee Note & Report | Appears once the hearing is Completed or its date is today or earlier. Opens a new [Attendance Fee Note](attendance-fee-notes.md) for this hearing. |
| Send Reminder | Appears for Scheduled hearings dated today or later. Emails the assigned lawyer a reminder. |
| Mark Completed | Appears for Scheduled hearings. Opens the **Record Hearing Outcome** dialog (below). |

**Print > Client Update Letter** prints the hearing on the firm's letter head using the print format *Case Hearing - Client Update Letter*, ready to send to the client.

### Mark Completed

![Mark Completed dialog](../images/hearings-and-reminders-03-mark-completed-dialog.png)

The dialog asks for the **Outcome** (required: Granted, Denied or Adjourned), the **Next Hearing Date** (shown when the outcome is Adjourned) and **Notes**. **Submit** sets the hearing's status to Completed and saves the outcome. The automatic rules below then run.

## 3. What an outcome does

These rules run every time a hearing is saved.

| Outcome | Effect |
|---|---|
| Adjourned, with a Next Hearing Date | A new **Scheduled** hearing is created for that date, and the case status becomes Hearing Scheduled. |
| Granted or Denied | The case status becomes **Judgement Delivered**, and the case's Judgement Date is stamped with today's date if it was empty. |

## 4. Reminders

| Reminder | How it works |
|---|---|
| **Hearing Reminder** notification | An ERPNext Notification on Case Hearing, *Days Before* the Hearing Date (7) for hearings whose status is Scheduled. It is installed enabled but **with no recipients**: open it and add the recipients (for example a role or a user) before it sends anything. The lead time is a field on the Notification, not in Sheria Settings. See [Notifications](../administration/notifications.md). |
| **Send Reminder** button | Sends a reminder to the assigned lawyer's user account now. It stops with `No lawyer assigned to this case` or `Assigned lawyer has no linked user account` when it cannot find a recipient. |
| Daily WhatsApp reminders | The scheduled job `send_hearing_whatsapp_reminders` runs daily and messages the client of every Scheduled hearing that falls **tomorrow**. It runs only when **Enable WhatsApp Notifications** is ticked in [Sheria Settings](../getting-started/sheria-settings.md). See [Scheduled jobs](../administration/scheduled-jobs.md). |

## 5. Hearing list

![Case Hearing list](../images/hearings-and-reminders-04-hearing-list.png)

## Related pages

- [Matter lifecycle](matter-lifecycle.md)
- [Attendance fee notes](attendance-fee-notes.md)
- [Case Hearing reference](../reference/case-hearing.md)
