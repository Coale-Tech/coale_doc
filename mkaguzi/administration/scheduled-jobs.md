---
title: Scheduled jobs
order: 10
---

Mkaguzi registers seven scheduled jobs and one set of document-event jobs with the Frappe scheduler. This page lists every job, when it runs, what it reads and writes, how to check that it ran, and how to run it by hand. The jobs are defined in the app and need no setup beyond a running scheduler.

## Prerequisites

- The scheduler is enabled for the site and a scheduler process (`bench schedule`, or the managed equivalent on Frappe Cloud) is running.
- Background workers are running for the `default` and `long` queues. The agent review and security engine jobs use `long`.
- An outgoing Email Account is configured if you want the weekly digest and alert emails (see [Notifications and emails](notifications-and-emails.md)).
- You are a System Manager. Job history is under **Scheduled Job Log**; failures are under **Error Log**.

## The jobs

Times follow the server time zone of the site.

| When | Method | What it does | Page |
|---|---|---|---|
| 00:00 on 1 Jan, Apr, Jul, Oct (`0 0 1 */3 *`) | `mkaguzi.agents.scheduler.run_quarterly_agents` | Runs the Financial, Risk and Compliance agents | [Agents and Ollama](../workflows/agents-and-ollama.md) |
| 06:00 on 1 Jan, Apr, Jul, Oct (`0 6 1 1,4,7,10 *`) | `mkaguzi.audit.doctype.audit_committee_briefing.audit_committee_briefing.create_quarterly_briefing` | Creates a draft Audit Committee Briefing | [Committee, quality and external audit](../workflows/committee-quality-and-external-audit.md) |
| 07:00 every Monday (`0 7 * * 1`) | `mkaguzi.api.email_digest.send_weekly_digest` | Emails the weekly audit digest | Below |
| 02:00 every day (`0 2 * * *`) | `mkaguzi.api.audit_universe_refresh.refresh_all_universe_records` | Refreshes Audit Universe dates and ratings | Below |
| Every hour | `mkaguzi.api.continuous_monitoring.run_all_due_rules` | Runs continuous monitoring rules that are due | [Continuous monitoring](../workflows/continuous-monitoring.md) |
| Every hour | `mkaguzi.security.doctype.security_analytics_engine.security_analytics_engine.run_active_engines` | Runs every Active Security Analytics Engine | [Security and privacy frameworks](../workflows/security-and-privacy-frameworks.md) |
| Every day | `mkaguzi.integration.sync.daily_reconciliation` | Reconciles the ledger through the Financial agent | [Audit trail and integrity](../workflows/audit-trail-and-integrity.md) |

The agents, security engine and reconciliation jobs are described on the pages linked above. The other four are described here.

### Weekly audit digest

`send_weekly_digest` sends one email per recipient. Recipients are enabled users who hold the role **Audit Manager** or **Chief Audit Executive**. A recipient is skipped when all four counts below are zero.

The subject is `Audit Digest — Week of <MMM dd>`. The email is sent immediately (not queued) and contains:

| Section | Content |
|---|---|
| Headline | Number of open Critical and High findings |
| New findings | [Audit Findings](../reference/audit-finding.md) created in the last 7 days (up to 20) |
| Overdue findings | Status not Closed or Accepted as Risk, **Target Completion Date** before today (up to 20) |
| Upcoming | Findings due in the next 14 days (up to 15) |
| Overdue corrective actions | [Corrective Action Plans](../reference/corrective-action-plan.md) not Completed or Cancelled and past their target date (up to 20) |

Rows are coloured by severity (Critical red, High orange, Medium amber, Low blue) and link to the finding or plan; the footer links to the Internal Audit workspace. The job returns the number of emails sent, the number of failures and the recipient list. A failure for one recipient is written to the Error Log as `email_digest: failed for <user>` and the others still go out.

### Nightly universe refresh

`refresh_all_universe_records` updates every active [Audit Universe](../reference/audit-universe.md) record. It needs write permission on Audit Universe and writes straight to the database, so no validation or document events run and the **Modified** time is changed. A failing record is written to the Error Log as `audit_universe_refresh: failed for <name>` and the job continues. The job returns the totals `total`, `updated` and `errors`.

| Field updated | Rule |
|---|---|
| **Last Audit Date** | The latest **Actual Completion Date** of the engagements for the entity whose status is Issued, Finalized or Submitted |
| **Next Scheduled Audit** | **Last Audit Date** plus 3, 6, 12, 24 or 36 months for the audit frequency Quarterly, Semi-Annual, Annual, Bi-Annual or Tri-Annual; nothing for As Needed |
| **Control Environment Rating** | Counted from High and Critical [Anomaly Alerts](../reference/anomaly-alert.md) that are not false positives in the last 12 months: none `Strong`, 1 to 5 `Adequate`, more than 5 `Weak` |
| **Inherent Risk Rating** | The highest rating among the entity's Risk Register entries; unchanged when there are none |

**Residual Risk Rating** and the risk appetite flag are not recalculated by the job.

### Quarterly Audit Committee briefing

`create_quarterly_briefing` creates an [Audit Committee Briefing](../reference/audit-committee-briefing.md) in `Draft` named `Q<n> <year> Audit Committee Briefing` (type Quarterly, covering the quarter that has just started, **Briefing Date** today). Running it twice for the same quarter creates one record. The job sends no email and does not fill the distribution list.

### Hourly continuous monitoring

`run_all_due_rules` runs every enabled [Continuous Monitoring Rule](../reference/continuous-monitoring-rule.md) whose **Next Run** is blank or due, then moves **Next Run** forward by one hour, day, week or month for the frequencies Hourly, Daily, Weekly and Monthly. **On Demand** rules have **Next Run** cleared and therefore run at every hourly tick. Each run reads up to 500 records (2,000 for duplicate detection) and creates [Monitoring Exceptions](../reference/monitoring-exception.md) and Anomaly Alerts; an alert is not duplicated while one is New, Under Review or Confirmed. A rule that errors does not stop the others; its error is logged as `CMR run failed: <rule>`.

Installation seeds three rules, all Daily and set to auto-create an Anomaly Alert: `PI-DUP-BILL` and `PE-DUP-REF` (enabled) and `JE-NO-REMARK` (disabled).

**Notes.** **Auto Create Finding**, **Notify Role** and **Notify User** on a rule are reference settings that the job does not act on; record them for your own use.

## Document-event jobs

These run when a document is saved, not on a clock: the Audit Trail Entry hooks, status-change comments, archive on delete, and reload of the agent registry. See [Audit trail and integrity](../workflows/audit-trail-and-integrity.md) and [Hooks and events](../developer/hooks-and-events.md).

## What is not scheduled

- **Sync Frequency** on [Module Sync Status](../reference/module-sync-status.md), and **Enable Auto Sync** and **Sync Interval (Hours)** in Mkaguzi Settings, are reference settings that no job depends on. Start a module sync through the API (see [DocType catalog and module sync](doctype-catalog-and-module-sync.md)).
- Agents run from the quarterly schedule, the buttons and the API; **Execution Schedule (Cron)** on an Agent Configuration is a note field for your own records.

## Run a job by hand

1. On the bench host run: `bench --site <site> execute <method>`, with the method path from the table. For example `bench --site <site> execute mkaguzi.api.email_digest.send_weekly_digest`.
2. Read the printed result. Check **Error Log** for failures.

The weekly digest is also a whitelisted method (`/api/method/mkaguzi.api.email_digest.send_weekly_digest`). It sends real email to real recipients, so test it on a sandbox site.

## How to verify

1. Open **Scheduled Job Log**, filter **Scheduled Job Type** by the method name (for example `send_weekly_digest`), and check **Status** `Complete` and the time.
2. Open **Scheduled Job Type** and confirm the job is listed and **Stopped** is not ticked.
3. After the nightly refresh, open an Audit Universe record and check **Next Scheduled Audit**.

## Common errors

| Symptom | Cause | Fix |
|---|---|---|
| No job ever runs | The scheduler is disabled for the site, or no scheduler process is running. | Enable the scheduler (**System Settings**, or `bench --site <site> enable-scheduler`) and start the scheduler process. |
| Job appears in **Scheduled Job Log** as `Failed` | An exception in the job. | Open the matching **Error Log** entry. |
| Weekly digest not received | The user is not an enabled Audit Manager or Chief Audit Executive, all counts were zero, or no outgoing Email Account exists. | Check the role, the counts, and the Email Account. |
| `audit_universe_refresh: failed for <name>` | One Audit Universe record could not be updated. | Read the Error Log traceback for that record. |
| `CMR run failed: <rule>` | One continuous monitoring rule raised an error. | See [Continuous monitoring](../workflows/continuous-monitoring.md). |
| Quarterly agents did not run | The date is not the first of January, April, July or October, or no Agent Configuration is active. | See [Agents and Ollama](../workflows/agents-and-ollama.md). |

## Related pages

- [Notifications and emails](notifications-and-emails.md)
- [Troubleshooting](troubleshooting.md)
- [Agents and Ollama](../workflows/agents-and-ollama.md)
- [Continuous monitoring](../workflows/continuous-monitoring.md)
