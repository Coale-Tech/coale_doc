---
title: Scheduled jobs
order: 10
---

The app registers two Frappe scheduler jobs in `hooks.py`. Both live in `dairy_management/tasks.py`. They run only when the scheduler is enabled for the site.

| Method | Frequency | Purpose |
|---|---|---|
| `dairy_management.tasks.check_permit_expiry` | Daily | Updates [Dairy Permit](../reference/dairy-permit.md) statuses and creates reminder ToDos |
| `dairy_management.tasks.check_cooling_temperature` | Hourly | Creates a ToDo when a cooling tank stays above the temperature threshold |

Check the scheduler with `bench --site <site> doctor` and enable it with `bench --site <site> enable-scheduler`.

## check_permit_expiry

Two steps, in order.

**1. Expire permits.** Permits whose status is Active or Expiring Soon and whose expiry date is before today are set to **Expired** in one update. The count is written to the site log (`dairy_management: auto-expired N permit(s)`).

**2. Renewal reminders.** For each of three day marks (90, 60 and 30), the job selects Active permits whose expiry date has not passed. For each one it:

- sets the status to **Expiring Soon**, and
- creates a ToDo, unless a ToDo for that permit with the same day mark in its text already exists, for each user holding the **Dairy Compliance Officer** role. The ToDo text is "<permit type> (<permit no>) expires in N days on <expiry date>", with priority Medium (90 or 60) or High (30), dated today, and references the permit.

The job commits after each day mark. Permits whose status you set to Suspended are not touched, and the status shown on a permit form is also recalculated on every save (see [Permits and compliance](../workflows/permits-and-compliance.md)).

Sample result: running the job on a site with permits `PH-0007` (expires 2026-12-20) and `KDB-LIC-0001` (expires 2027-01-09) set both to Expiring Soon and gave the compliance user ToDos such as "KDB Permit (KDB-LIC-0001) expires in 90 days on 2027-01-09".

## check_cooling_temperature

Reads **Temperature Alert Threshold (°C)** (default 8) and **Alert After Minutes Above Threshold** (default 30) from [Dairy Settings](../getting-started/system-settings.md). It selects [Cooling Records](../reference/cooling-record.md) whose status is **Cooling**, whose **Latest Temperature** is above the threshold and which were last modified more than that many minutes ago. For each such record without an open ToDo, it creates a high-priority ToDo for every user holding the **Dairy Operations Manager** role: "Temperature alert: <record> at <temperature>°C (threshold: <threshold>°C) at <center>".

> **Unverified:** the hourly cooling job was read from the code and not executed on the sample site, where the scheduler is paused.

## Operating notes

- Alerts go to users by role, so keep at least one active user in each role.
- To stop an alert for a cooling record, save a reading at or below the target so the status becomes At Target.
- A failed job appears in **Error Log** and **Scheduled Job Log**.
