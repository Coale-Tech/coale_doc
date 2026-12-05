---
title: Audit Committee Briefing
order: 360
---

An Audit Committee Briefing is the Chief Audit Executive's periodic report pack for the audit committee: an executive summary, an overall assurance opinion, headline metrics on audit activity, findings and risk indicators for a reporting window, and narrative sections on observations, risk outlook and recommendations. The metrics are counted automatically from engagements, findings, the audit universe and anomaly alerts. A draft is created for you at the start of each quarter, and the finished briefing is submitted and then presented at an [Audit Committee Meeting](audit-committee-meeting.md).

**Module:** Audit. **Kind:** submittable, tracks changes.

![Audit Committee Briefing list view with a sample record](../images/audit-committee-briefing-01-list.png)

![Audit Committee Briefing form, Details tab with sample data](../images/audit-committee-briefing-02-form.png)

## Naming

Naming series (`naming_series` field), default `IIA-ACB-.YYYY.-.####`.

Title field: `briefing_title`.

Search fields: `briefing_title,fiscal_year,status`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select | v | `IIA-ACB-.YYYY.-.####` | `IIA-ACB-.YYYY.-.####` | Series `IIA-ACB-.YYYY.-.####` (mandatory, defaulted). |
| **Briefing Title** | `briefing_title` | Data | v |  |  | The quarterly job names briefings `Q<n> <year> Audit Committee Briefing` and uses that title to avoid creating duplicates. List view. |
| **Period Type** | `period_type` | Select | v | `Quarterly` | `Quarterly`, `Semi-Annual`, `Annual`, `Ad Hoc` | Quarterly, Semi-Annual, Annual or Ad Hoc; the quarterly job sets Quarterly. List filter. |
| **Fiscal Year** | `fiscal_year` | Link | v |  | -> `Fiscal Year` | Mandatory; the quarterly job fills the user's default fiscal year or the fiscal year that contains today. List filter. |
| **Period Start** | `period_start` | Date | v |  |  | Start of the reporting window; changing it recalculates the metrics. |
| **Period End** | `period_end` | Date | v |  |  | End of the reporting window; changing it recalculates the metrics. |
| **Briefing Date** | `briefing_date` | Date | v | `Today` |  | Defaults to today. List view. |
| **Prepared By** | `prepared_by` | Link | v | `__user` | -> `User` | Defaults to the creating user. |
| **Chief Audit Executive** | `chief_audit_executive` | Link |  |  | -> `User` | Optional user link identifying the CAE presenting the briefing. |
| **Status** | `status` | Select | v | `Draft` | `Draft`, `Under Review`, `Issued`, `Cancelled` | Draft, Under Review, Issued or Cancelled; Issued is set automatically on submit, the other values are set by hand. List view. List filter. |

### Summary - Executive Summary

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Executive Summary** | `executive_summary` | Text Editor |  |  |  |  |
| **Overall Assurance Opinion** | `overall_assurance_opinion` | Select |  |  | `Satisfactory`, `Satisfactory with Minor Issues`, `Needs Improvement`, `Unsatisfactory` | Satisfactory, Satisfactory with Minor Issues, Needs Improvement or Unsatisfactory; entered by the preparer, not calculated. |

### Metrics - Audit Activity Metrics

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Audits Planned** | `audits_planned` | Int |  |  |  | Read-only. |
| **Audits Completed** | `audits_completed` | Int |  |  |  | Read-only. |
| **Audits In Progress** | `audits_in_progress` | Int |  |  |  | Read-only. |
| **Audits Cancelled** | `audits_cancelled` | Int |  |  |  | Read-only. |
| **Completion Rate (%)** | `completion_rate` | Percent |  |  |  | Audits Completed divided by Audits Planned as a percentage, 2 decimals. Read-only. |

### Metrics - Findings Metrics

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Total Findings** | `total_findings` | Int |  |  |  | Read-only. |
| **Critical Findings** | `critical_findings` | Int |  |  |  | Read-only. |
| **High Findings** | `high_findings` | Int |  |  |  | Read-only. |
| **Findings Closed** | `findings_closed` | Int |  |  |  | Read-only. |
| **Findings Open** | `findings_open` | Int |  |  |  | Read-only. |
| **Findings Overdue** | `findings_overdue` | Int |  |  |  | Counts findings whose Overdue Days is above 0 at the time the metrics were last computed. Read-only. |

### Metrics - Risk Indicators

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **High Risk Areas** | `high_risk_areas_count` | Int |  |  |  | Counts all Audit Universe records rated High or Critical for inherent risk, regardless of the period. Read-only. |
| **Anomaly Alerts** | `anomaly_alerts_count` | Int |  |  |  | Counts High and Critical Anomaly Alerts detected in the period. Read-only. |

### Narrative - Narrative

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Key Observations** | `key_observations` | Text Editor |  |  |  |  |
| **Risk Outlook** | `risk_outlook` | Text Editor |  |  |  |  |
| **Recommendations to Committee** | `recommendations_to_committee` | Text Editor |  |  |  |  |
| **Forward Look** | `forward_look` | Text Editor |  |  |  |  |

### Distribution - Distribution

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Distribution List** | `distribution_list` | Small Text |  |  |  | One recipient per line One recipient per line; stored for reference only. |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| Chief Audit Executive | v | v | v | v | v | v | v | v | v | v |
| Audit Manager | v | v | v |  | v | v | v | v | v | v |
| Audit Reviewer | v |  |  |  |  |  |  | v | v | v |
| Audit Committee Member | v |  |  |  |  |  |  | v |  | v |
| System Manager | v | v | v | v | v | v | v | v | v | v |

## Linked DocTypes

- `Fiscal Year` (stock Frappe/ERPNext DocType): via `fiscal_year`
- `User` (stock Frappe/ERPNext DocType): via `prepared_by`, `chief_audit_executive`

## Behaviour

- Validation: `Period End cannot be before Period Start` stops the save when the end date is earlier than the start date.
- Metrics are computed on validate when the briefing is new or when Period Start or Period End changed; they are not refreshed on other edits, so the numbers are a snapshot of the last time the period was set. All metric fields are read-only.
- Audit activity: counts [Audit Engagement](audit-engagement.md) records whose own Period Start is on or after the briefing's Period Start and whose Period End is on or before the briefing's Period End. Audits Planned is that count. Audits Completed counts status Issued, Closed or Finalized; Audits In Progress counts Planning, Fieldwork, Reporting, Management Review or Quality Review; Audits Cancelled counts Cancelled or On Hold. Completion Rate is completed divided by planned times 100, rounded to 2 decimals, or 0 when nothing was planned.
- Findings: counts [Audit Finding](audit-finding.md) records created between Period Start and Period End. Total Findings is that count; Critical Findings and High Findings count severity Critical and High; Findings Closed counts finding status Closed or Accepted as Risk; Findings Open is everything else; Findings Overdue counts findings with Overdue Days greater than 0.
- Risk indicators: High Risk Areas is the number of Audit Universe records with inherent risk rating High or Critical (all records, not limited to the period). Anomaly Alerts is the number of Anomaly Alert records with severity High or Critical and a detection date inside the period.
- Each metric query is guarded; if the underlying DocType cannot be queried the corresponding counts are set to 0 instead of failing the save.
- On submit the Status is set to `Issued` directly in the database. There is no cancel handler: cancelling the document does not change the Status field.
- A scheduled job, `create_quarterly_briefing`, creates a Draft briefing on the first day of each quarter; see the API reference and the governance workflow notes.
- The Distribution List field holds one recipient per line for reference; no code in the app sends the briefing to those recipients.
- Permissions: Chief Audit Executive and System Manager (full including delete), Audit Manager (create, write, submit, cancel, amend), Audit Reviewer (read, report, export, print), Audit Committee Member (read, report, print).

## Related pages

- [Reference index](README.md)
