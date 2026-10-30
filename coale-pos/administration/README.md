---
title: Administration
order: 60
---

This section covers everything a system administrator or IT manager needs to run Coale POS in production: scheduled background tasks, email and realtime notifications, the POS activity audit trail, the Android companion client, the upgrade procedure, and a symptom-by-symptom troubleshooting guide.

## Pages in this section

| Page | What it covers |
|---|---|
| [Scheduled Jobs](scheduled-jobs.md) | Every scheduler entry in `hooks.py` and `tasks.py`: cadence, trigger, and what each job does to the database |
| [Notifications](notifications.md) | Emails and Frappe Notification Logs the app emits; how to view and configure them |
| [Activity Log](activity-log.md) | The POS audit trail recorded in `tabActivity Log`; what is written, who can read it, and how to query it |
| [Android Client](android-client.md) | The companion Android app: architecture, build requirements, configuration, and pointing it at a site |
| [Upgrading](upgrading.md) | `bench update` procedure, frontend rebuild, `patches.txt` history, service-worker cache bust, and post-upgrade checks |
| [Troubleshooting](troubleshooting.md) | Symptom table: blank POS, stale PWA, login loops, missing items, price mismatches, print failures, sync stuck |

## Quick links

- Desk workspace screenshot: see [Scheduled Jobs](scheduled-jobs.md).
- Error logs: **Desk → Error Log**, filter `method` contains `POS`.
- Activity audit: **Desk → Activity Log**, filter `reference_doctype` = `Sales Invoice` or `POS Opening Entry`.
