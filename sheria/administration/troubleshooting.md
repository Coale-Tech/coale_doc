---
title: Troubleshooting
order: 100
---

Symptoms, likely causes and fixes. Check **Error Log**, **Scheduled Job Log** and **Email Queue** in the desk first; most problems leave a line there.

## A lawyer cannot see a case

- A Lawyer sees only the cases where they are the **Assigned Lawyer**. Open the case as a Legal Admin and check that field.
- The lawyer's user must be linked to an **Employee** (the Employee's *User ID*), and that Employee must be the assigned lawyer.
- The user needs the **Lawyer** role. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Reports are empty or show fewer rows than expected

Reports honour the same access rules as the lists. Run the report as a Legal Admin to compare. The Case Status Report stops at 100 rows, Case Billing Summary at 200 and Trust Account Statement at 500; narrow the filters. See [Reports](../reports/case-status-report.md).

## Nobody receives notification emails

1. The notifications are installed with **no recipients**. Add recipients; see [Notifications](notifications.md).
2. Check that an outgoing **Email Account** is enabled and look for failures in **Email Queue**.
3. Check that the scheduler is running: *Days Before* notifications (Hearing Reminder, Deadline Approaching) are evaluated daily.

## Hearing reminders did not go out on WhatsApp

The job sends to the client of a case with a Scheduled hearing tomorrow, and only when **Enable WhatsApp Notifications** is on. Check that the client has a mobile number and that WhatsApp is configured; see [Voice and WhatsApp setup](voice-and-whatsapp-setup.md) and [Scheduled jobs](scheduled-jobs.md).

## Scheduled jobs do not run

Confirm the scheduler is enabled for the site and that a worker is running. Failed runs appear in **Scheduled Job Log**. A case changes status when a user changes it, and through the monthly archive job.

## Sales Order or invoice cannot be created

See the billing section of [Error messages](error-messages.md). The most common causes are no Company in Sheria Settings, no client on the case, or an existing Sales Order.

## The trust balance looks wrong

The balance is the sum of submitted transactions. Draft transactions do not count. Open the [Trust Account Statement](../reports/trust-account-statement.md) for the client to see each movement. Remember that a **Payment** or **Withdrawal** lowers the balance and an **Adjustment** raises it. Trust movements do not create ERPNext accounting entries.

## The AI review does nothing

AI features are off until **Enable AI Review** is on in the AI Review tab and a provider and model are configured. See [AI providers and models](ai-providers-and-models.md).

## An invitation link says "Invalid or expired key"

Invitations expire after three days, and a link can be used once. Send a new invitation from [Sheria Invitation](../reference/sheria-invitation.md).

## The web app shows an old screen after an update

The web app is cached by the browser. Reload with the cache cleared, or ask the administrator to run a build; see [Installation](../getting-started/installation.md).

## Still stuck

Collect the **Error Log** entry (its title and traceback), the document name and what you clicked, and send them to support at the address on your agreement.
