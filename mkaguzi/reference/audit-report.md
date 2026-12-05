---
title: Audit Report
order: 240
---

An Audit Report is the formal report issued for an Audit Engagement. It holds the executive summary, scope, objectives and methodology, a summary and a detailed list of findings, the overall audit opinion, the review and approval trail, management acknowledgement and the distribution list. Auditors draft it, audit managers review, finalize and issue it, and issuing it closes out the engagement.

**Module:** Audit. **Kind:** submittable, tracks changes.

![Audit Report list view with a sample record](../images/audit-report-01-list.png)

## Naming

Naming series (`naming_series` field), default `IIA-RPT-.YYYY.-.#####`.

Title field: `report_title`.

Search fields: `report_title,engagement_reference,report_status`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select | v | `IIA-RPT-.YYYY.-.#####` | `IIA-RPT-.YYYY.-.#####` |  |
| **Report ID** | `report_id` | Data |  |  |  | Generated as AR-<year>-<NNNN>; the document name comes from the naming series. Read-only. Not copied. Fetched from `name`. List view. |
| **Audit Engagement** | `engagement_reference` | Link | v |  | -> [Audit Engagement](audit-engagement.md) | List view. List filter. |
| **Report Title** | `report_title` | Data | v |  |  | List view. |
| **Report Type** | `report_type` | Select | v |  | `Full Audit Report`, `Executive Summary`, `Management Letter`, `Board Report`, `Follow-up Report`, `Special Report` | List view. List filter. |
| **Report Date** | `report_date` | Date | v |  |  | List view. |
| **Report Period** | `report_period` | Data |  |  |  |  |
| **Report Status** | `report_status` | Select | v |  | `Draft`, `Under Review`, `Finalized`, `Issued` | Driven by the Audit Report Approval workflow; changes to Under Review, Finalized or Issued add a revision row and raise the version. List view. List filter. |
| **Presented At (Committee Meeting)** | `committee_meeting` | Link |  |  | -> [Audit Committee Meeting](audit-committee-meeting.md) | When set and the report is Finalized or Issued, the meeting's CAE Report Received flag is set. |

### Report Content

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Executive Summary** | `executive_summary` | Text Editor |  |  |  |  |
| **Background** | `background` | Text Editor |  |  |  |  |
| **Audit Scope** | `audit_scope` | Text Editor |  |  |  |  |
| **Audit Objectives** | `audit_objectives` | Text Editor |  |  |  |  |
| **Methodology** | `methodology` | Text Editor |  |  |  |  |

### Findings & Opinion - Key Findings Summary

![Audit Report form, Findings & Opinion tab with key findings, detailed findings and the overall opinion](../images/audit-report-04-tab-findings-and-opinion.png)

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Key Findings Summary** | `key_findings_summary` | Table |  |  | -> `Key Finding Summary` (child table) | Filled automatically from Critical and High findings when both finding tables are empty on save, or by Refresh Findings. |

### Findings & Opinion - Detailed Findings

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Detailed Findings** | `detailed_findings` | Table |  |  | -> `Detailed Finding` (child table) | Filled automatically from Critical, High and Medium findings when both finding tables are empty on save, or by Refresh Findings. |
| **Overall Audit Opinion** | `overall_audit_opinion` | Select |  |  | `Satisfactory`, `Satisfactory with Minor Improvements`, `Needs Improvement`, `Unsatisfactory` | Entered by the user; shown in the print format, Report Issued email and report summary. |
| **Opinion Basis** | `opinion_basis` | Text Editor |  |  |  |  |
| **Positive Observations** | `positive_observations` | Text Editor |  |  |  |  |
| **Areas for Improvement** | `areas_for_improvement` | Text Editor |  |  |  |  |
| **Conclusion** | `conclusion` | Text Editor |  |  |  |  |
| **Acknowledgements** | `acknowledgements` | Text |  |  |  |  |

### Appendices & Distribution - Appendices

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Appendices** | `appendices` | Table |  |  | -> `Appendix` (child table) |  |

### Appendices & Distribution - Distribution List

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Distribution List** | `distribution_list` | Table |  |  | -> `Distribution` (child table) |  |

### Approval & Version - Approval Workflow

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Prepared By** | `prepared_by` | Link |  |  | -> `User` | List filter. |
| **Preparation Date** | `preparation_date` | Date |  |  |  |  |
| **Reviewed By** | `reviewed_by` | Link |  |  | -> `User` |  |
| **Review Date** | `review_date` | Date |  |  |  |  |
| **Review Comments** | `review_comments` | Text Editor |  |  |  |  |
| **Approved By** | `approved_by` | Link |  |  | -> `User` |  |
| **Approval Date** | `approval_date` | Date |  |  |  |  |
| **Management Acknowledgement** | `management_acknowledgement` | Check |  |  |  | Entered by the user; no controller check depends on it. |
| **Management Ack Date** | `management_ack_date` | Date |  |  |  |  |
| **Management Ack By** | `management_ack_by` | Link |  |  | -> `User` |  |
| **Report File** | `report_file` | Attach |  |  |  | Attachment for the finished report file; attach the PDF yourself (`generate_report_pdf` sets the status). |
| **Report Template** | `report_template` | Link |  |  | -> [Report Template](report-template.md) | Link to a Report Template; reference information only. |

### Approval & Version - Version Control

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Version Number** | `version_number` | Float |  | `1.0` |  | Starts at 1.0 and increases by 0.1 each time the status changes to Under Review, Finalized or Issued. |
| **Revision History** | `revision_history` | Table |  |  | -> `Report Revision` (child table) | Rows are added automatically on status changes; you can also add rows by hand. |
| **Notes** | `notes` | Text Editor |  |  |  |  |

## Child tables

### Key Finding Summary

Child table in field `key_findings_summary` (**Key Findings Summary**).

One row in the Key Findings Summary table of an Audit Report: a short summary line for a high-priority finding.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Finding Reference** | `finding_reference` | Link | v |  | -> [Audit Finding](audit-finding.md) | List view. |
| **Finding Title** | `finding_title` | Data |  |  |  | Read-only. List view. |
| **Risk Rating** | `risk_rating` | Select |  |  | `Critical`, `High`, `Medium`, `Low` | Read-only. List view. |
| **Summary** | `summary` | Text | v |  |  | List view. |
| **Page Reference** | `page_reference` | Data |  |  |  | List view. |

- Rows are created automatically from the engagement's Critical and High findings with the summary `Critical finding related to <finding title>`; edit the summary text as needed.

### Detailed Finding

Child table in field `detailed_findings` (**Detailed Findings**).

One row in the Detailed Findings table of an Audit Report: a finding reproduced in full (condition, criteria, cause, effect, recommendation, management response, action plan and target date) for the report.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Finding Reference** | `finding_reference` | Link | v |  | -> [Audit Finding](audit-finding.md) | List view. |
| **Include in Report** | `include_in_report` | Check |  | `1` |  | Rows with this unchecked are skipped by the Audit Report Standard print format. List view. |
| **Finding Number** | `finding_number` | Data |  |  |  | Set by the Audit Report controller on save. List view. |
| **Finding Title** | `finding_title` | Data |  |  |  | Read-only. List view. |
| **Condition** | `condition` | Text Editor |  |  |  | Read-only. |
| **Criteria** | `criteria` | Text Editor |  |  |  | Read-only. |
| **Cause** | `cause` | Text Editor |  |  |  | Read-only. |
| **Effect** | `effect` | Text Editor |  |  |  | Read-only. |
| **Recommendation** | `recommendation` | Text Editor |  |  |  | Read-only. |
| **Management Response** | `management_response` | Text Editor |  |  |  | Read-only. |
| **Action Plan** | `action_plan` | Text |  |  |  | Read-only. List view. |
| **Target Date** | `target_date` | Date |  |  |  | Read-only. List view. |

- Rows are created automatically from the engagement's Critical, High and Medium findings, and numbered `Finding 1`, `Finding 2`, ... on every save of the report. Untick `include_in_report` to leave a row out of the printed report.

### Appendix

Child table in field `appendices` (**Appendices**).

One row in the Appendices table of an Audit Report: a numbered, titled appendix with rich-text content.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Appendix Number** | `appendix_number` | Data | v |  |  | List view. |
| **Appendix Title** | `appendix_title` | Data | v |  |  | List view. |
| **Appendix Content** | `appendix_content` | Text Editor |  |  |  |  |

### Distribution

Child table in field `distribution_list` (**Distribution List**).

One row in the Distribution List table of an Audit Report: a named recipient, their title and email, the distribution method (Email, Hard Copy or Portal), the date sent and a read-receipt flag.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Recipient Name** | `recipient_name` | Data | v |  |  | List view. |
| **Recipient Title** | `recipient_title` | Data |  |  |  |  |
| **Recipient Email** | `recipient_email` | Data |  |  |  |  |
| **Distribution Method** | `distribution_method` | Select | v |  | `Email`, `Hard Copy`, `Portal` | List view. |
| **Sent Date** | `sent_date` | Date |  |  |  |  |
| **Read Receipt** | `read_receipt` | Check |  |  |  |  |

- Rows are printed on the Audit Report Standard format. No controller sends the report to these recipients or fills `sent_date`.

### Report Revision

Child table in field `revision_history` (**Revision History**).

One row in the Revision History table of an Audit Report: the date, user and description of a change, with an optional file of that version.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Revision Date** | `revision_date` | Datetime | v |  |  | List view. |
| **Revised By** | `revised_by` | Link | v |  | -> `User` | List view. |
| **Changes Made** | `changes_made` | Text | v |  |  |  |
| **Version File** | `version_file` | Attach |  |  |  |  |

- Rows are appended automatically when `report_status` changes to Under Review, Finalized or Issued (text `Status changed to <status>`), and you can add rows by hand.

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| Chief Audit Executive | v | v | v | v | v | v | v | v | v | v |
| Audit Manager | v | v | v |  | v | v | v | v | v | v |
| Auditor | v | v | v |  |  |  |  | v | v | v |
| Quality Reviewer | v | v |  |  |  |  |  | v | v | v |
| Audit Reviewer | v |  |  |  |  |  |  | v | v | v |
| Audit Committee Member | v |  |  |  |  |  |  | v |  | v |
| System Manager | v | v | v | v | v | v | v | v | v | v |

## Linked DocTypes

- [Audit Engagement](audit-engagement.md): via `engagement_reference`
- [Audit Committee Meeting](audit-committee-meeting.md): via `committee_meeting`
- `User` (stock Frappe/ERPNext DocType): via `prepared_by`, `reviewed_by`, `approved_by`, `management_ack_by`, `Report Revision.revised_by`
- [Report Template](report-template.md): via `report_template`
- [Audit Finding](audit-finding.md): via `Key Finding Summary.finding_reference`, `Detailed Finding.finding_reference`

## Behaviour

- Naming: the document name comes from the naming series `IIA-RPT-.YYYY.-.#####`. The read-only `report_id` is generated as `AR-<year>-<NNNN>`.
- Date checks (errors): `Preparation Date cannot be after Report Date`, `Review Date cannot be after Report Date`, `Approval Date cannot be after Report Date`.
- Automatic finding population: on save, when `engagement_reference` is set and both `key_findings_summary` and `detailed_findings` are empty, all Audit Findings of that engagement are read. Findings with `risk_rating` Critical or High become rows in Key Findings Summary, each with the fixed summary text `Critical finding related to <finding title>`. Findings rated Critical, High or Medium become rows in Detailed Findings (condition, criteria, cause, effect from the finding's consequence, recommendation, management response from `management_comments`, action plan from `action_plan_description`, target date from `target_completion_date`). Low findings are not added. If either table already has rows nothing is added.
- Finding numbering: on every save the rows in Detailed Findings are numbered `Finding 1`, `Finding 2` and so on in row order.
- Version control: when `report_status` changes to Under Review, Finalized or Issued, a row is appended to Revision History (current date and time, the session user, `Status changed to <status>`) and `version_number` is increased by 0.1.
- On update, when `report_status` is Issued and the linked Audit Engagement is not already Issued or Cancelled, the engagement's `status` is set to Issued.
- On update, when `committee_meeting` is set and `report_status` is Finalized or Issued, `cae_report_received` is checked on the linked Audit Committee Meeting.
- Form button Actions > Refresh Findings (shown on saved reports that have an engagement): after confirmation (`Rebuild the finding tables from the current Audit Findings? This replaces existing rows.`) it calls `mkaguzi.audit.doctype.audit_report.audit_report.refresh_findings`, which empties both finding tables, repopulates them from the engagement's findings with the same rules as above, saves the report and reports `Refreshed: {0} key, {1} detailed`. It fails with `Report has no linked engagement to pull findings from` when no engagement is set.
- Whitelisted `create_audit_report(engagement_name, report_type='Full Audit Report')` builds an unsaved Draft report titled `Audit Report - <engagement title>`, with `report_period` `<start> to <end>`, `prepared_by` the current user, `preparation_date` today, and background, scope and objectives pre-filled from the engagement. It throws `Audit report already exists for this engagement` if any report is already linked to the engagement.
- Whitelisted `get_report_summary(report_name)` returns the report id, engagement, type, status, number of detailed finding rows, the count of Critical and High findings among them, and the overall opinion.
- Whitelisted `generate_report_pdf(report_name)` sets `report_status` to Finalized, saves the report and shows `Report PDF generation initiated. Please check the report file attachment.` It does not create a file; attach the PDF in `report_file` yourself (or print using the Audit Report Standard print format).
- Workflow: the Audit Report Approval workflow drives `report_status` (Draft, Under Review, Finalized, Issued). Issued is the submitted state.
- Notification: Mkaguzi - Audit Report Issued emails `prepared_by`, `reviewed_by` and `approved_by` when the report is submitted with `report_status` Issued; subject `Audit Report Issued: <report title>`.
- The Distribution List rows record recipients, method (Email, Hard Copy, Portal), sent date and read receipt. They are printed on the Audit Report Standard print format; no controller sends mail to them.
- `report_template` links to a Report Template; the Audit Report controller does not read it.
- Status changes are logged as timeline Comments by `mkaguzi.hooks_handlers.log_status_change` (field `report_status`). Deleting a report first stores a copy in an Audit Archive record.

## Related pages

- [Reference index](README.md)
