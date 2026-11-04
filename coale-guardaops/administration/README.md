---
title: Administration
order: 60
---

This section is for the person who keeps Coale GuardaOps running: what runs in the background, what the app sends, which server methods the web and mobile apps call, where errors show up, how biometric data is retired, how translation works, how phones are supported, and what is known to be broken.

## Pages

| Page | Read it to |
|---|---|
| [Scheduled jobs](scheduled-jobs.md) | Know the six scheduler jobs (no-show detection every 15 minutes, daily coverage, hourly escalation and translation retry, daily overdue flag and data retention), what each changes and how to run or monitor them. |
| [Notifications](notifications.md) | See every e-mail, SMS, realtime and push message, who gets it, and which channels are live and which are placeholders. |
| [API reference](api-reference.md) | Look up every whitelisted method the apps call: arguments, permissions, effects, return shape. |
| [Logs and error messages](logs-and-errors.md) | Find where a failure is recorded and what each message means. |
| [Data retention](data-retention.md) | Understand how long face verification data is kept and how consent withdrawal works. |
| [Translation and languages](translation.md) | Configure DeepL and understand EN/FR handling and failed translations. |
| [Mobile app administration](mobile-app-administration.md) | Connect phones, understand roles, offline sync, updates and device security. |
| [Troubleshooting](troubleshooting.md) | Diagnose problems and read the list of known issues with exact error texts. |

## Things to know first

- Everything runs on the standard Frappe scheduler and workers. The app adds no queue and no service of its own; translation uses the `long` queue.
- Access to the app's Desk workspace is limited to System Manager and the six `GuardForce ...` roles created at install (Guard, Site Supervisor, Ops Manager, Country Manager, Regional Director, Admin). Per-DocType permissions are on each [reference page](../reference/README.md).
- Several documented features depend on pieces that are not complete in the source: push notifications, billing invoice generation, the SOS SMS fallback on the phone, and the GuardForce Settings DocType. They are collected in [Troubleshooting](troubleshooting.md#known-issues).
- For code-level detail (hooks, structure of the web and Android apps, extending the app) see the [Developer](../developer/README.md) section.
