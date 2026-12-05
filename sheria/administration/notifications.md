---
title: Notifications
order: 10
---

Installation adds eight standard Frappe **Notification** records in the module *Legal Practice*. They send email when a case, hearing, service request or task changes. You manage them from the **Notification** list (search for it, or open `/desk/notification`).

> **Add recipients before you rely on them.** The notifications are installed **enabled but with no recipients**, so out of the box they send nothing. Open each notification you want, add a row in **Recipients** (for example a Receiver By Document Field such as `assigned_lawyer`, or a fixed email address), and save.

## The eight notifications

| Notification | On | Fires | Subject |
|---|---|---|---|
| Hearing Reminder | Case Hearing | 7 days before **Hearing Date**, if status is Scheduled | `Hearing Reminder: <case> on <date>` |
| Case Assigned | Legal Case | When **Assigned Lawyer** changes | `Case <id> assigned to you` |
| Case Status Changed | Legal Case | When **Status** changes | `Case <id> status changed to <status>` |
| Service Request Submitted | Service Request | When a request is created | `New Service Request: <id>` |
| Service Request Approved | Service Request | When **Status** changes to Approved | `Service Request <id> Approved` |
| Service Request Rejected | Service Request | When **Status** changes to Rejected | `Service Request <id> Rejected` |
| Task Assigned - Legal | Task | When the assignment changes, for tasks linked to a Legal Case | `Task assigned: <subject>` |
| Deadline Approaching | Legal Case | 3 days before **Deadline Date**, if status is not Closed or Archived | `Deadline approaching for case <id>` |

All use the Email channel. Changing **Days Before** on *Hearing Reminder* or *Deadline Approaching* changes the lead time.

## Notifications versus scheduled WhatsApp messages

Notifications are Frappe's own feature and respect the usual **Email Account** settings. The WhatsApp reminders to clients (hearings tomorrow, pending and overdue fees) are separate jobs; see [Scheduled jobs](scheduled-jobs.md) and [Voice and WhatsApp setup](voice-and-whatsapp-setup.md).

## Requirements

- An outgoing **Email Account** that is enabled, otherwise messages queue in **Email Queue** and fail.
- The Frappe scheduler running, because *Days Before* notifications are evaluated daily.

The notifications are exported with the app (as fixtures), so changes you make to the standard eight can be overwritten the next time the app's fixtures are imported. Copy a notification under a new name if you want a change that survives updates.

## Related pages

- [First-run checklist](../getting-started/first-run-checklist.md)
- [Troubleshooting](troubleshooting.md)
