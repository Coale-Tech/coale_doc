---
title: Notifications and emails
order: 20
---

Mkaguzi sends email in three ways: standard Frappe Notifications that the app installs, emails written directly in code (the weekly digest, AI severity mismatch, security alerts), and workflow email alerts. It also installs ten Email Template records for use in notifications and in the Email dialog. This page lists every one of them, what triggers it, who receives it, and how to change or switch it off.

## Prerequisites

- An outgoing **Email Account** (default outgoing) is configured and enabled on the site. Without it, notifications are queued and fail in the **Email Queue**.
- Recipients have a valid email address on their **User** record and are enabled.
- You are a System Manager to edit Notifications and Email Templates.

## Notifications installed by Mkaguzi

Open **Notification** (awesome bar) and filter **Name** by `Mkaguzi`. All seven are enabled, send an email, and also create a system notification in the bell menu.

| Notification | DocType | Fires when | Recipients |
|---|---|---|---|
| `Mkaguzi - Finding Assigned` | [Audit Finding](../reference/audit-finding.md) | **Responsible Person** changes and has a value | The **Responsible Person** |
| `Mkaguzi - Finding Overdue` | Audit Finding | One day after **Target Completion Date**, while **Finding Status** is Open, Action in Progress or Pending Verification | The **Responsible Person** |
| `Mkaguzi - CAP Status Update` | [Corrective Action Plan](../reference/corrective-action-plan.md) | **Status** changes | The **Responsible Person** and **Accountable Person** |
| `Mkaguzi - CAP Overdue` | Corrective Action Plan | One day after **Target Completion Date**, while **Status** is not Completed or Cancelled | The **Responsible Person** and **Accountable Person** |
| `Mkaguzi - Engagement Quality Review` | [Audit Engagement](../reference/audit-engagement.md) | **Status** changes to Quality Review and a **Quality Reviewer** is set | The **Quality Reviewer** |
| `Mkaguzi - Audit Report Issued` | [Audit Report](../reference/audit-report.md) | The report is submitted with **Report Status** `Issued` | **Prepared By**, **Reviewed By**, **Approved By** |
| `Mkaguzi - Anomaly Alert High Severity` | [Anomaly Alert](../reference/anomaly-alert.md) | A new alert has **Severity** High or Critical and **Status** New | All users with the role **Internal Auditor** |

The "overdue" notifications are date based: Frappe evaluates them once a day through its own daily notification job, not through a Mkaguzi job.

Each notification carries its own subject and message. Subjects: `Audit Finding Assigned: <finding title>`; `OVERDUE: Audit Finding <name> — Action Required`; `Corrective Action Plan Status Update: <title>`; `OVERDUE: Corrective Action Plan <name> — <title>`; `Quality Review Required: <engagement title>`; `Audit Report Issued: <report title>`; and `[<Severity>] Anomaly Alert: <Alert Type> — Immediate Review Required` (the message states that the alert must be reviewed within 24 hours).

**Notes.** The Anomaly Alert notification is addressed to the role **Internal Auditor**, which installation does not create among its nine roles. Create that role and assign it to the users who should receive the alert. The same applies to the permission rows that name it (see [Roles and permissions](../getting-started/roles-and-permissions.md)).

### Change a notification

Notifications are fixtures: every `bench migrate` imports them again and overwrites edits made to the shipped records. To change behaviour:

1. Open the notification, press the three-dot menu and choose **Duplicate**.
2. Rename the copy (for example `Local - Finding Assigned`) and edit the subject, condition, recipients or message.
3. Untick **Enabled** on the original `Mkaguzi - ...` record.

A migrate sets the shipped record back to enabled, so re-check it after upgrades.

## Email Templates

Open **Email Template** and filter **Name** by `Mkaguzi`. Each is an HTML template that uses the Jinja variable `doc` for the document. The shipped Notifications above hold their own copy of the message and do not read these records, so editing a template does not change a notification.

| Template | Subject | Banner or use |
|---|---|---|
| `Mkaguzi - Finding Assigned` | `Audit Finding Assigned: {{ doc.finding_title }}` | ACTION REQUIRED banner |
| `Mkaguzi - Finding Overdue` | `OVERDUE: Audit Finding {{ doc.name }} — Action Required` | OVERDUE banner |
| `Mkaguzi - CAP Status Update` | `Corrective Action Plan Status Update: {{ doc.title }}` | STATUS CHANGE banner |
| `Mkaguzi - CAP Overdue` | `OVERDUE: Corrective Action Plan {{ doc.name }} — {{ doc.title }}` | OVERDUE banner |
| `Mkaguzi - Engagement Quality Review Required` | `Quality Review Required: {{ doc.engagement_title }}` | Quality review request |
| `Mkaguzi - Report Issued` | `Audit Report Issued: {{ doc.report_title }}` | Report issued notice |
| `Mkaguzi - Engagement Status Change` | `Audit Engagement Status Updated: {{ doc.engagement_title }}` | STATUS CHANGE banner; no shipped Notification uses it |
| `Mkaguzi - Follow-up Due` | `Follow-up Due in 7 Days: {{ doc.finding_title }}` | REMINDER banner; no shipped Notification uses it |
| `Mkaguzi - Audit Committee Briefing` | `Audit Committee Briefing: {{ doc.report_title }}` | For manual use from an Audit Report's **Email** dialog |
| `Mkaguzi - Anomaly Alert` | `[{{ doc.severity }}] Anomaly Alert Detected: {{ doc.alert_type }}` | Not used by a shipped Notification, and no code sends it |

To send one of these, open the document, choose **Email** from the menu and pick the template in the dialog; the subject and body are filled with the current document. To make one automatic, create a Notification on the matching DocType and paste the template's content into its message.

The [Audit Finding](../reference/audit-finding.md) and [Corrective Action Plan](../reference/corrective-action-plan.md) workflows also have email alerts switched on; recipients depend on the transition (see [Findings and corrective actions](../workflows/findings-and-corrective-actions.md)).

## Emails sent directly by the app

| Email | Trigger | Recipients | Subject |
|---|---|---|---|
| Weekly digest | Monday 07:00 (see [Scheduled jobs](scheduled-jobs.md)) | Enabled users with the role Audit Manager or Chief Audit Executive | `Audit Digest — Week of <MMM dd>` |
| AI severity mismatch | AI review finds a different severity (see [Agents and Ollama](../workflows/agents-and-ollama.md)) | Enabled users holding a role in **Notification Roles (comma-separated)**; an SMS goes with it | `⚠️ AI Severity Mismatch: <finding id>` |
| Finding without a corrective plan | The **Risk Rating** of an existing Audit Finding changes to Critical or High, the finding has a **Responsible Person**, and no Corrective Action Plan exists for it | The **Responsible Person** | `Action needed: <rating> risk finding without a corrective plan` |
| Security alert | Advanced Security Framework, Security Analytics Engine (see [Security and privacy frameworks](../workflows/security-and-privacy-frameworks.md)) | **Default Notification Recipients** in Mkaguzi Settings, or the engine's `email.recipients` | `Security Alert: <Threat Type>` or `Security Alert: HIGH` |
| API notifications | `mkaguzi.api.audit_api.send_notification`, called by integrations | The recipients passed in the call; plain text | `Audit Finding: <finding title>`, `Audit Completed: <audit title>`, `Integrity Check Failed: <module>` or `Audit System Notification: <type>` |

### Settings that hold recipients

In [Mkaguzi Settings](../getting-started/mkaguzi-settings.md) three fields hold addresses:

| Field label | Read by the system |
|---|---|
| **Default Notification Recipients** | Yes, by the Advanced Security Framework alerts |
| **Sync Alert Recipients** | Reference setting; no automatic action depends on it |
| **Integrity Alert Recipients** | Reference setting; no automatic action depends on it |

## Records that you send by hand

- Submitting a [Whistleblower Report](../reference/whistleblower-report.md) through the web form or the desk sends no notification.
- Audit Committee Briefing, Audit Committee Meeting and the other committee and governance records send no email by themselves.
- The quarterly briefing job creates a draft only.
- Anomaly Alerts that come from the failed login check or from monitoring rules send mail only through the Notification above (High and Critical), plus the engine email when configured.

## How to verify

1. Open the **Email Queue** after the event (for example set a **Responsible Person** on a test finding). A row with the notification subject should appear and move to `Sent`.
2. For an Email Template, open a test document, choose **Email** from the menu, pick the template and read the filled subject and body before sending.
3. For the digest, run `bench --site <site> execute mkaguzi.api.email_digest.send_weekly_digest` on a sandbox and read the returned counts.

## Common errors

| Symptom | Cause | Fix |
|---|---|---|
| No emails at all | No default outgoing Email Account, or it is disabled. | Configure one under **Email Account**. |
| Email stays in **Email Queue** as `Not Sent` or `Error` | Mail server rejected it. | Open the queue row and read the error. |
| Anomaly Alert email not received | The role `Internal Auditor` does not exist or has no enabled members. | Create the role and assign users. |
| Finding Assigned not sent | **Responsible Person** was set at creation without a later change, or the user has no email address. | The rule fires on value change; set a valid email on the user. |
| Overdue notice not received | The finding is closed or past a status the rule excludes, or the daily Frappe notification job has not run. | Check **Finding Status** and the scheduler. |
| Edits to a `Mkaguzi - ...` notification disappeared | A `bench migrate` re-imported it. | Duplicate the notification and edit the copy. |

## Related pages

- [Scheduled jobs](scheduled-jobs.md)
- [Findings and corrective actions](../workflows/findings-and-corrective-actions.md)
- [Whistleblower and stakeholder feedback](../workflows/whistleblower-and-stakeholder-feedback.md)
- [Troubleshooting](troubleshooting.md)
