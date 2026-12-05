---
title: Frontend access
order: 50
---

Sheria has three ways in: the **Desk** (the standard Frappe interface, with every record), the **Sheria web app** (a faster, lawyer-focused interface at `/sheria`) and the **Sheria Android app**. This page explains how to open each one, who is allowed in, what the layout looks like, and what to do when you cannot get in.

## Who can open the Sheria web app

The web app is for staff. It checks your roles when it loads and lets you in only if you are Administrator or hold at least one of these roles: System Manager, Legal Admin, Lawyer, Legal Assistant. See [Roles and permissions](roles-and-permissions.md).

Anyone else, including clients and external counsel on the portal, sees the message `You do not have permission to access Sheria`. Clients use the client portal instead: see [Client portal and external counsel](../workflows/client-portal-and-external-counsel.md).

What you can do inside the web app is still limited by your own permissions. The web app only reaches a fixed list of DocTypes, and for each one it checks your normal read, write, create and delete rights.

## Open the web app

1. Browse to `https://yoursite.example.com/sheria`.
2. If you are not signed in you are sent to the sign-in page and brought back to `/sheria` afterwards.

   ![The sign-in page the web app redirects to](../images/frontend-access-01-login.png)

3. Enter your email and password, then sign in.
4. The first time you open the web app on a browser, a **Welcome to Sheria** dialog offers **Open Home**, **Create a Legal Case** and **Configure Settings**. Choose **Skip for now** or **Get started**. The dialog is not shown again on that browser.

   ![The welcome dialog](../images/frontend-access-04-welcome-dialog.png)

You can also open it from Desk: the **Sheria** tile on the apps screen leads to `/app/sheria`.

## Find your way around

The left sidebar groups the pages. The groups are **Business** (Home, Calendar, My Tasks, My Notes), **Legal Practice**, **Client Services**, **Voice**, **Contracts**, **Esignature**, **Cloud Sync**, **Legal Advisory**, **IP Registration**, **Investigation**, **External Counsel** and **Reports**. Below the groups you find **Notifications**, **Help** and **Collapse**. Click your name at the top for the user menu and settings.

![The sidebar and a list page](../images/frontend-access-03-sidebar-contracts.png)

- **Search and commands:** press `Ctrl+K` (or `Cmd+K` on a Mac) for the command palette, and `Shift+?` for the help window.
- **Lists and forms:** most DocTypes share one list, detail and form layout; Legal Cases, Case Hearings, Legal Fees, Conveyancing Requests and Contracts have dedicated pages.
- **Case detail:** opens a matter with its tabs, timeline and related records.

  ![A case in the web app](../images/frontend-access-02-case-detail.png)

- **Reports:** under **Reports** you find the case billing summary, case status report and trust account statement. See [Case billing summary](../reports/case-billing-summary.md), [Case status report](../reports/case-status-report.md) and [Trust account statement](../reports/trust-account-statement.md).
- **Settings:** the settings window has General, Brand, Billing, Defaults, Email, Calendar, SLA, Assignment, WhatsApp, Voice Assistant and AI Review sections, plus Users and Profile. They edit [Sheria Settings](sheria-settings.md).
- **Small screens:** below 640 pixels of width the web app switches to a mobile layout.

## Things the web app does not do

- Some DocTypes are Desk only: [Portal Access Grant](../reference/portal-access-grant.md), [Contract Version](../reference/contract-version.md), [Contract Type](../reference/contract-type.md) and [Contract Clause](../reference/contract-clause.md) have no page in the web app. The Desk is at `https://yoursite.example.com/desk`.
- A few records are read-only in the web app: Trust Account Ledger and Legal Opinion Version.
- A contract's milestones, clauses and approvers, and a signature request's signers, are edited in Desk. See [Contracts](../workflows/contracts.md) and [E-signature](../workflows/e-signature.md).

## Install it on a phone or computer

The web app ships a web app manifest (name Sheria, starts at `/sheria`, standalone display) and a service worker that keeps its files cached.

For a native experience use the Android app: see [Android](../developer/android.md).

## Common problems

| Symptom | Cause and fix |
|---|---|
| `You do not have permission to access Sheria` | Your user has none of the four staff roles. Ask a Legal Admin to add one. |
| `DocType {0} is not exposed by the Sheria SPA` | That DocType has no web app page. Use Desk. |
| `DocType {0} is read-only via the Sheria SPA` | The web app never writes that DocType. |
| A page or button is missing | Your roles do not allow it, or the feature is off in [Sheria Settings](sheria-settings.md). |
| Old screens after an update | Reload the page; the service worker updates itself on the next load. |

## Related pages

- [Roles and permissions](roles-and-permissions.md)
- [First-run checklist](first-run-checklist.md)
- [Frontend developer guide](../developer/frontend.md)
- [Android](../developer/android.md)
