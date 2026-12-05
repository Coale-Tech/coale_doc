---
title: Web forms and print formats
order: 40
---

Mkaguzi installs five Web Forms for auditees, stakeholders and reporters who work outside the desk, and five Print Formats for audit documents. This page lists each one: where it is published, who may use it, which fields it shows, what happens on submit, and what it does not do.

## Prerequisites

- The site is reachable from the people who will use the forms. Forms without login are available to anyone who has the address.
- For login forms the user is a website or system user with permission on the underlying DocType.
- To change a form or format: **System Manager**. Both are standard records shipped with the app, so a migrate can overwrite edits; duplicate a record and edit the copy.
- No web form or print format ships for the agent, audit trail or security records.

## Web forms

All five are published. Attachments are limited to 5 MB. Open **Web Form** in the desk to see them; the public address is `https://<your-site>/<route>`.

| Web form | Route | Login | Based on |
|---|---|---|---|
| Audit Information Request | `/audit-data-request` | Required | [Audit Engagement](../reference/audit-engagement.md) |
| Stakeholder Survey — Audit Quality Feedback | `/stakeholder-survey` | Not required | [Stakeholder Survey](../reference/stakeholder-survey.md) |
| Report a Concern | `/report-concern` | Not required | [Whistleblower Report](../reference/whistleblower-report.md) |
| Corrective Action Plan Status Update | `/cap-status-update` | Required | [Corrective Action Plan](../reference/corrective-action-plan.md) |
| Management Response to Audit Finding | `/management-response` | Required | [Audit Finding](../reference/audit-finding.md) |

### Audit Information Request

Lets a process owner supply information for an engagement. Button: **Submit Information**.

| Field label | Behaviour |
|---|---|
| Engagement ID, Engagement Title, Period Start, Period End, Process Owner, Audit Objectives | Shown, read only |
| Data Periods | Editable table (**Audit Engagement Data Period** rows) |
| Additional Notes | Editable |

After submit the user sees `Information received. The audit team has been notified and will follow up if further clarification is needed.` and is returned to `/me`. The form saves into the existing engagement. Editing a saved record, multiple entries and deletion are not allowed; printing and attachments are.

> **Unverified:** how an auditee is given access to a specific engagement through this form (the engagement-level sharing or permission set-up) is not shown in the app's files.

### Stakeholder Survey — Audit Quality Feedback

Anonymous survey of audit quality. Button: **Submit Survey**. Multiple submissions are allowed and the anonymous flag is set.

| Field label | Notes |
|---|---|
| Survey Title | Required |
| Audit Engagement | Required, link |
| Your Role | Process Owner, Department Head, C-Suite Executive, Audit Committee, External Auditor, Other |
| Submission Date | Required, default today |
| Submit Anonymously | Check box |
| Overall Satisfaction | Rating, required |
| I would recommend this audit team to others | Strongly Agree to Strongly Disagree |
| What Worked Well, Areas for Improvement, Other Comments | Free text |

Success message: `Thank you for your feedback. Your survey has been submitted successfully and will be reviewed by the Quality Assurance team.` The user is returned to `/`.

### Report a Concern

Confidential ethics and misconduct report. Button: **Submit Report**. No login; multiple submissions allowed; anonymous flag set.

| Field label | Notes |
|---|---|
| Report Title | Required |
| Concern Category | Required: Fraud, Financial Misconduct, Theft / Asset Misappropriation, Bribery / Corruption, Conflict of Interest, Discrimination / Harassment, Safety / Health, Environmental, Regulatory Violation, Data Privacy Breach, IT Security, Accounting Irregularity, Policy Violation, Other Ethics Concern |
| Submit Anonymously | Ticked by default |
| Your Name, Your Email | Shown only when **Submit Anonymously** is unticked |
| Your Role | Default Employee; Contractor, Customer, Vendor / Supplier, Former Employee, Third Party, Unknown |
| Concern Description | Required |
| Location of Concern | Free text |
| Evidence Available | Check box |
| Evidence Description | Shown when evidence is ticked |

Success message: `Your report has been received. The audit team will review confidentially. If you provided contact info, you may be contacted for follow-up.`

The record is saved as the Guest user with these values: Severity Classification `Medium`, Received Via `Web Form`, Triage Status `Unreviewed`, Outcome `Pending`, Confidentiality Level `Elevated`. When **Submit Anonymously** is ticked the reporter name and email are cleared. The audit team then triages the report (see [Whistleblower and stakeholder feedback](../workflows/whistleblower-and-stakeholder-feedback.md)). **No notification is sent when a report is submitted**; the audit team must check the **Whistleblower Report** list.

### Corrective Action Plan Status Update

Lets an action owner report progress. Button: **Save Update**. Editing an existing record is allowed; multiple entries are not.

| Field label | Behaviour |
|---|---|
| Plan ID, Title, Audit Finding | Shown, read only |
| Status | Required: Draft, Approved, In Progress, On Hold, Completed, Cancelled |
| Completion Percentage, Last Progress Update, Progress Notes, Identified Issues, Mitigation Actions, Actual Completion Date | Editable |

Success message: `Status update saved. The audit team will review your submission.` Redirect `/me`. Saving runs the normal plan rules, the `Mkaguzi - CAP Status Update` notification, and (on Completed) the update of the finding (see [Findings and corrective actions](../workflows/findings-and-corrective-actions.md)).

### Management Response to Audit Finding

Lets management respond to a finding. Button: **Submit Response**. Editing is allowed.

| Field label | Behaviour |
|---|---|
| Finding ID, Finding Title, Condition (What was found), Recommendation | Shown, read only |
| Do you agree with this finding? | Required: Agree, Partially Agree, Disagree |
| Management Comments | Required |
| Action Plan Description, Responsible Person, Target Completion Date | Editable |
| Responded By | Default the current user |
| Response Date | Default today |

Success message: `Thank you. Your response has been recorded and forwarded to the audit team.` Redirect `/me`. The form does not change **Finding Status**. Setting **Responsible Person** triggers the `Mkaguzi - Finding Assigned` notification (see [Notifications and emails](notifications-and-emails.md)).

## Print formats

All five are standard Jinja formats on A4 paper with 15 mm margins, font size 14, and the page number hidden. Open a document, then **Menu** > **Print**, and pick the format under **Print Format**.

| Print format | DocType | Content |
|---|---|---|
| Audit Engagement Memo | Audit Engagement | Header; Engagement Details; Objectives & Scope; Engagement Timeline (Planning, Fieldwork, Reporting); Audit Team table (name, role, responsibility, budgeted hours); Auditee Information |
| Audit Report Standard | [Audit Report](../reference/audit-report.md) | Executive Summary, Background, Audit Objectives, Scope, Methodology, Key Findings Summary, Detailed Findings, Opinion Basis, Positive Observations, Areas for Improvement, Conclusion, Acknowledgement & Signatures; distribution table; page breaks between sections |
| Board Report Standard | [Board Report](../reference/board-report.md) | Title `INTERNAL AUDIT BOARD REPORT`; Executive Summary; Audit Activity Summary; Quarterly Performance Metrics table (Quarter, Engagements, Findings, Compliance %, Budget Util %); Key Findings & Issues; Corrective Action Plan Status; Financial Impact & ROI; Forward Look; Board Action Items; Report Signatories |
| Audit Finding Sheet | Audit Finding | Title; Condition, Criteria, Cause, Consequence; Financial Impact; Recommendation; Corrective Action Plan block; Milestones table; Management Response; Verification & Closure; a REPEAT FINDING banner when the finding is a repeat |
| CAP Status Letter | Corrective Action Plan | Letter date and addressee; subject line `RE: Corrective Action Plan Status Update - <name>` followed by the finding reference; status block; Action Plan; Milestone Progress; Progress Notes; Identified Issues / Blockers; Mitigation Actions; Next Steps; Expected Outcomes; signature `Internal Audit Function`; footer `<name> - CONFIDENTIAL` |

To make one the default for a DocType, open **Customize Form** (or **Property Setter**) for that DocType and set **Default Print Format**. To save a PDF, use **Menu** > **Print** > **PDF**.

## Background behaviour

- Web form saves run the DocType's own validation and permission checks as the logged-in user (or Guest for anonymous forms).
- Guest submissions are inserted with the defaults listed for each form; no code in the app emails anyone on submit, except the notifications already described for the CAP and finding forms.

## How to verify

1. Open the route in a private browser window. Anonymous forms load without login; login forms redirect to `/login`.
2. Submit a test **Report a Concern** and find it in the **Whistleblower Report** list with **Triage Status** `Unreviewed`.
3. Print an Audit Finding with the **Audit Finding Sheet** format and check the sections.

## Common errors

| Symptom | Cause | Fix |
|---|---|---|
| The route shows a 404 page | The web form is unpublished, or the site cache is stale. | Tick **Published** on the Web Form; clear the cache. |
| `Not permitted` after submitting a login form | The user lacks permission on the DocType or on that record. | Share the engagement, finding or plan with the user. |
| Reporter name and email are empty after submit | **Submit Anonymously** was ticked. | Untick it to supply contact details. |
| A new concern was never noticed | No notification is sent. | Review the list on a schedule. |

## Related pages

- [Whistleblower and stakeholder feedback](../workflows/whistleblower-and-stakeholder-feedback.md)
- [Findings and corrective actions](../workflows/findings-and-corrective-actions.md)
- [Audit reports and board reporting](../workflows/audit-reports-and-board-reporting.md)
- [Notifications and emails](notifications-and-emails.md)
