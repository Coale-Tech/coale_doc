---
title: First run checklist
order: 20
---

Work through these steps in order after [installation](installation.md). Each step names the screen and the setting, and links to the page that explains it.

| # | Step | Where | Why it matters |
|---|---|---|---|
| 1 | Set the **Company** | Sheria Settings > General | Billing refuses to run without a company: `No company is configured. Set a company in Sheria Settings to bill clients.` The global default company is used if this is blank. |
| 2 | Check the **Courts**, **Case Types** and **Practice Areas** | Legal Practice sidebar | Install seeds a starter list. Add the courts and case types you actually file in. See [Court](../reference/court.md) and [Case Type](../reference/case-type.md). |
| 3 | Make each lawyer an **Employee** and tick **Is Lawyer** | Employee form | Cases are assigned to an Employee. The Employee's user link decides what a Lawyer sees. See [Roles and permissions](roles-and-permissions.md). |
| 4 | Set each lawyer's **Hourly Billing Rate** | Employee form | Timesheet rows that name a case take their billing rate from here. See [Billing and invoicing](../workflows/billing-and-invoicing.md). |
| 5 | Give users roles | User form | Legal Admin runs the firm, Lawyer works matters, Legal Assistant has a reduced menu, Client sees only their own matters. |
| 6 | Create **Attendance Fee Rates** | Attendance Fee Rate list | One row per hearing type; the rate is used when a lawyer files an attendance fee note. See [Attendance fee notes](../workflows/attendance-fee-notes.md). |
| 7 | Decide invoice behaviour | Sheria Settings > Billing | Leave **Auto-submit Sales Invoices** off to review drafts first. Optionally choose a **Default Billing Item**. |
| 8 | Enter a **Default Currency** and **Admin Email** | Sheria Settings > General | The admin email receives messages from the public contact form. |
| 9 | Set the brand name, logo and favicon | Sheria Settings > General > Brand | Used by the single-page app. See [Frontend access](frontend-access.md). |
| 10 | Add notification recipients | Notification list | Eight notifications are installed enabled but with no recipients, so they send nothing yet. Add recipients to the ones you want. See [Notifications](../administration/notifications.md). |
| 11 | Turn on optional features | Sheria Settings > General (WhatsApp Notifications, Voice Assistant), AI Review, Document Management | Each is off by default and needs credentials. See [AI providers and models](../administration/ai-providers-and-models.md) and [Voice and WhatsApp setup](../administration/voice-and-whatsapp-setup.md). |
| 12 | Create a test matter | Legal Case > New | Walk it through the [matter lifecycle](../workflows/matter-lifecycle.md) before real clients are loaded. |

## Make sure the scheduler is running

The reminders, weekly client updates, archive job and IP renewal alerts are Frappe scheduled jobs. They run only when the site's scheduler is enabled and a worker is running. See [Scheduled jobs](../administration/scheduled-jobs.md) for the list.

## Related pages

- [Sheria Settings](sheria-settings.md)
- [Troubleshooting](../administration/troubleshooting.md)
