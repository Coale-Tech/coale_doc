---
title: Scheduled jobs
order: 20
---

Sheria registers background jobs with the Frappe scheduler. They run only when the scheduler is enabled for the site (see **Scheduled Job Type** and **Scheduled Job Log** in the Desk, or `bench --site yoursite.example.com doctor`). Everything below runs without any user clicking a button, so read the *Sends* column before you switch the scheduler on in a live firm.

| When | Job | What it does | Sends |
|---|---|---|---|
| Hourly | Daily brief | In the hour set as **Brief Time** (default 07:00), and only if **Voice Assistant** is enabled and no brief was already sent today, generates and sends the [Daily Brief](../reference/daily-brief.md). | WhatsApp voice note to the partner |
| Daily | Hearing reminders | Sends a WhatsApp message to the **client** of each case that has a Scheduled hearing **tomorrow**. | WhatsApp, only if **Enable WhatsApp Notifications** is on |
| Daily | Overdue instructions | Changes [Staff Instructions](../reference/staff-instruction.md) in status Sent or Delivered whose deadline has passed to **Overdue**. | none |
| Daily | Expire invitations | Changes [Sheria Invitations](../reference/sheria-invitation.md) that are Pending and older than 3 days to **Expired**. | none |
| Daily | IP renewal reminders | For each [IP Registration](../reference/ip-registration.md) with status Registered and a Renewal Reminder Date of today or earlier, emails the Assigned Lawyer and shows a desk notification. | Email, repeated every day until the status or date is changed |
| Weekly | Lawyer metrics | Recalculates, for every active employee marked **Is Lawyer**, the read-only metrics on the Employee form: total and closed cases, close rate, billable hours and fees generated. | none |
| Weekly | Client updates | Emails each client who has a case that is not Closed or Archived a list of those cases and their statuses. The email goes to the primary email address on the client's Contact; a client without one is skipped. | Email to clients |
| Weekly | Pending-fee reminders | WhatsApps each assigned lawyer about unpaid fees on their active matters. | WhatsApp, only if WhatsApp notifications are on |
| Weekly | Overdue-fee reminders | WhatsApps the managing partners about overdue client invoices. | WhatsApp, only if WhatsApp notifications are on |
| Monthly | Archive old cases | Sets cases with status **Closed** and a Closed Date older than **Archive After Years** (default 2) × 365 days to **Archived**. | none |
| Daily (long queue) | Log cleanup | Deletes Activity Log entries older than 90 days. | none |

## Notes

- **The weekly client email is not controlled by the WhatsApp switch.** It goes to the primary email address on each client's Contact. To pause it, disable its Scheduled Job Type (search **Scheduled Job Type** for `send_weekly_client_updates`) or make sure clients have no primary email on their Contact.
- The three WhatsApp jobs and the hearing reminder need the WhatsApp integration configured; see [Voice and WhatsApp setup](voice-and-whatsapp-setup.md).
- Notifications (as opposed to jobs), such as *Hearing Reminder* and *Deadline Approaching*, are run by the standard Frappe notification scheduler; see [Notifications](notifications.md).
- After a failure, check **Scheduled Job Log** and **Error Log** for the job's entries. See [Troubleshooting](troubleshooting.md).

## Testing a job

Jobs that send email or WhatsApp really send. Test them on a sandbox site, never against live client data. A developer can run one from the bench console, for example `frappe.get_attr("sheria.tasks.archive_old_cases")()`.
