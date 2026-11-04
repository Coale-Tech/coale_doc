---
title: Getting Started
order: 20
---

This section takes a new site from "app not installed" to "first journey scored, approved and tracked". Read the pages in this order:

| Page | What it covers |
|---|---|
| [Installation](./installation.md) | Prerequisites, `bench get-app` and `install-app`, what the install hook creates, the front-end build, importing the two workflows (and why the commands in `INSTALL.md` need a small change), verification |
| [Settings and configuration](./settings.md) | Every setting the app uses: Travel Policy, Push Notification Settings, Alert Configuration, SMS Settings, the site-config keys, and which of them have an effect today |
| [Roles and permissions](./roles-and-permissions.md) | The six roles, the role names the code actually uses, the DocType by role matrix taken from the DocType JSON files, report and page access, portal access |
| [First-run checklist](./first-run-checklist.md) | A short ordered list to run through before the first real journey |
| [Traveller portal access](./traveller-portal-access.md) | How a person becomes a traveller, how they sign in to the portal, and what works for them today |

After these pages, continue with the [workflows](../workflows/README.md): each one is a business process written step by step.

## What you need to know first

- The app is called **Journey Management** in Desk (module `journey_management`, product name **JourneyGuard**). Desk entry point: **Journey Management** workspace, URL `/app/journey-management`.
- Several behaviours documented here are defects found while exercising the app on a sandbox site (Frappe 16.26.3). They are called **Known issues** and each has the exact error text. The full list, with fixes, is in [Troubleshooting](../administration/troubleshooting.md#known-issues-verified-on-the-sandbox). Read the [first-run checklist](./first-run-checklist.md) before you promise any alerting to a client.
- Every page says which behaviour was seen on screen and which was only read from the code. Statements marked `[INFERENCE]` or `> **Unverified:**` were not run.
