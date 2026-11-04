---
title: Administration
order: 60
---

Operating K9 Management System after installation: what runs in the background, what is sent to whom, which APIs the frontend uses, where to look when something fails, and how to fix the usual problems.

- [Scheduled jobs](./scheduled-jobs.md) - the six scheduler tasks, schedules, what each reads and writes, and known defects.
- [Workflows, notifications and fixtures](./workflows-and-fixtures.md) - the two workflows, the four notification rules, roles and the data the app installs.
- [Frontend APIs](./frontend-apis.md) - whitelisted methods called by the Vue frontend and mobile clients, with rate limits and security checks.
- [Logs](./logs.md) - Error Log titles, the K9 Security Audit Log, the bench logger.
- [Error messages](./error-messages.md) - every message the app raises, where it comes from and what to do.
- [Troubleshooting](./troubleshooting.md) - symptom-first fixes.

Settings that drive the background jobs live in [K9 System Settings](../reference/k9-system-settings.md); the constants in `k9sms/config/constants.py` are described in [Hooks and configuration](../developer/hooks-and-configuration.md).
