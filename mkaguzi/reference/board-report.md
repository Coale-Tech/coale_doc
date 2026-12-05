---
title: Board Report
order: 250
---

A Board Report is the periodic report from internal audit to the board and audit committee. It combines an executive summary, key highlights and risks, quarterly metrics, the financial impact of audit work, the overall assurance opinion and the actions requested of the board. The chief audit executive or audit manager prepares one per reporting period and moves it through review and approval to presentation.

**Module:** Reporting. **Kind:** standard.

![Board Report list view with a sample record](../images/board-report-01-list.png)

## Naming

Naming rule `default`.

Title field: `report_title`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Report ID** | `report_id` | Data | v |  |  | Generated as BR-<year>-Q<quarter>-<NN> when empty at save time. Unique. List view. |
| **Report Title** | `report_title` | Data | v |  |  | List view. |
| **Reporting Period** | `reporting_period` | Select | v |  | `Q1`, `Q2`, `Q3`, `Q4`, `Annual`, `Custom` | List view. |
| **Report Type** | `report_type` | Select | v | `Board Report` | `Board Report`, `Executive Summary`, `Annual Report`, `Special Report` |  |
| **Report Status** | `report_status` | Select | v | `Draft` | `Draft`, `Under Review`, `Approved`, `Presented`, `Archived` | Set by hand; changing it to Approved fills the approval date and user, changing it to Presented triggers the distribution message. List view. |
| **Is Active** | `is_active` | Check |  | `1` |  |  |

### Summary - Executive Summary

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Executive Summary** | `executive_summary` | Text Editor | v |  |  |  |
| **Key Highlights** | `key_highlights` | Small Text |  |  |  |  |
| **Key Risks Identified** | `key_risks` | Small Text |  |  |  |  |
| **Key Recommendations** | `key_recommendations` | Small Text |  |  |  |  |
| **Overall Assurance Opinion** | `overall_assurance_opinion` | Select |  |  | `High Assurance`, `Moderate Assurance`, `Limited Assurance`, `Qualified Opinion`, `Adverse Opinion` |  |
| **Confidence Level (%)** | `confidence_level` | Percent |  |  |  |  |
| **Next Period Focus Areas** | `next_period_focus` | Small Text |  |  |  |  |

### Performance - Audit Coverage & Performance

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Audit Coverage Summary** | `audit_coverage` | Text |  |  |  |  |
| **Total Engagements Completed** | `total_engagements_completed` | Int |  |  |  | Read-only; not calculated by the controller. Read-only. |
| **Total High Risk Findings** | `total_high_risk_findings` | Int |  |  |  | Read-only. |
| **Total Critical Findings** | `total_critical_findings` | Int |  |  |  | Read-only. |
| **Total Open Recommendations** | `total_open_recommendations` | Int |  |  |  | Read-only. |
| **Overall Compliance Score** | `compliance_score` | Percent |  |  |  | Read-only; not calculated by the controller. Read-only. |
| **Material Weaknesses Identified** | `material_weaknesses_identified` | Int |  |  |  | Read-only. |
| **Significant Improvements Noted** | `significant_improvements` | Small Text |  |  |  |  |
| **Budget vs Actual Performance** | `budget_vs_actual` | Data |  |  |  |  |

### Performance - Quarterly Performance Metrics

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Include Quarterly Metrics** | `quarterly_metrics` | Check |  | `1` |  |  |
| **Q1 Engagements** | `q1_engagements` | Int |  |  |  | Read-only. |
| **Q1 Findings** | `q1_findings` | Int |  |  |  | Read-only. |
| **Q1 Compliance Score** | `q1_compliance_score` | Percent |  |  |  | Read-only. |
| **Q1 Budget Utilization** | `q1_budget_utilization` | Percent |  |  |  | Set to the fixed value 85.0 when quarterly metrics are calculated. Read-only. |
| **Q2 Engagements** | `q2_engagements` | Int |  |  |  | Read-only. |
| **Q2 Findings** | `q2_findings` | Int |  |  |  | Read-only. |
| **Q2 Compliance Score** | `q2_compliance_score` | Percent |  |  |  | Read-only. |
| **Q2 Budget Utilization** | `q2_budget_utilization` | Percent |  |  |  | Set to the fixed value 85.0 when quarterly metrics are calculated. Read-only. |

### Performance

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Q3 Engagements** | `q3_engagements` | Int |  |  |  | Read-only. |
| **Q3 Findings** | `q3_findings` | Int |  |  |  | Read-only. |
| **Q3 Compliance Score** | `q3_compliance_score` | Percent |  |  |  | Read-only. |
| **Q3 Budget Utilization** | `q3_budget_utilization` | Percent |  |  |  | Set to the fixed value 85.0 when quarterly metrics are calculated. Read-only. |
| **Q4 Engagements** | `q4_engagements` | Int |  |  |  | Read-only. |
| **Q4 Findings** | `q4_findings` | Int |  |  |  | Read-only. |
| **Q4 Compliance Score** | `q4_compliance_score` | Percent |  |  |  | Read-only. |
| **Q4 Budget Utilization** | `q4_budget_utilization` | Percent |  |  |  | Set to the fixed value 85.0 when quarterly metrics are calculated. Read-only. |

### Findings & Impact - Key Findings & Issues

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Key Findings Summary** | `key_findings_summary` | Text |  |  |  |  |
| **Critical Findings Details** | `critical_findings` | Text |  |  |  |  |
| **High Priority Issues** | `high_priority_issues` | Text |  |  |  |  |
| **Emerging Risks** | `emerging_risks` | Text |  |  |  |  |
| **Progress on Prior Recommendations** | `progress_on_prior_recommendations` | Text |  |  |  |  |
| **New Initiatives & Projects** | `new_initiatives` | Text |  |  |  |  |
| **Resource Requirements** | `resource_requirements` | Text |  |  |  |  |

### Findings & Impact - Financial Impact & ROI

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Include Financial Impact** | `financial_impact` | Check |  | `1` |  |  |
| **Potential Savings Identified** | `potential_savings_identified` | Currency |  |  |  | Financial impact of findings addressed by open Corrective Action Plans (proxy: no dedicated savings field exists) Calculated on save when Financial Impact is checked from findings with an open CAP. Read-only. |
| **Actual Savings Achieved** | `actual_savings_achieved` | Currency |  |  |  | Financial impact of findings addressed by Completed Corrective Action Plans (proxy) Calculated on save when Financial Impact is checked from findings with a Completed CAP. Read-only. |
| **Cost of Non-Compliance** | `cost_of_non_compliance` | Currency |  |  |  | Financial impact of findings categorised Non-Compliance (proxy for penalties and fines) Calculated on save when Financial Impact is checked from Non-Compliance findings. Read-only. |
| **ROI on Audit Investments** | `roi_on_audit_investments` | Percent |  |  |  | Enter manually; audit cost is not recorded in Mkaguzi, so it is not calculated |
| **Budget Variance Explanation** | `budget_variance_explanation` | Small Text |  |  |  |  |
| **Forecast for Next Period** | `forecast_for_next_period` | Text |  |  |  |  |

### Actions - Board Action Items

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Include Board Action Items** | `board_action_items` | Check |  | `1` |  |  |
| **Immediate Actions Required** | `immediate_actions_required` | Text |  |  |  |  |
| **Strategic Decisions Needed** | `strategic_decisions_needed` | Text |  |  |  |  |
| **Follow-up Required** | `follow_up_required` | Text |  |  |  |  |
| **Board Meeting Date** | `board_meeting_date` | Date |  |  |  |  |
| **Presentation Required** | `presentation_required` | Check |  |  |  |  |
| **Additional Information** | `additional_information` | Text |  |  |  |  |

### Metadata & Attachments - Report Metadata

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Include Report Metadata** | `report_metadata` | Check |  | `1` |  |  |
| **Prepared By** | `prepared_by` | Data |  |  |  | Set to the session user on save when empty. Read-only. |
| **Prepared Date** | `prepared_date` | Date |  |  |  | Read-only. |
| **Reviewed By** | `reviewed_by` | Data |  |  |  | Read-only. |
| **Review Date** | `review_date` | Date |  |  |  | Read-only. |
| **Approved By** | `approved_by` | Data |  |  |  | Read-only. |
| **Approval Date** | `approval_date` | Date |  |  |  | Set to today when the status becomes Approved and no date exists. Read-only. |
| **Distribution List** | `distribution_list` | Small Text |  |  |  | Free text; its presence is only used for the message shown when the report is marked Presented, and it is printed on the report. |

### Metadata & Attachments - Attachments & Supporting Documents

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Include Attachments** | `attachments` | Check |  | `1` |  |  |
| **Supporting Documents** | `supporting_documents` | Text |  |  |  |  |
| **Presentation Slides** | `presentation_slides` | Attach |  |  |  | Stored attachment; `generate_board_presentation` does not create it. |
| **Detailed Reports Reference** | `detailed_reports` | Text |  |  |  |  |
| **Data Analytics Summary** | `data_analytics` | Text |  |  |  |  |
| **External References** | `external_references` | Text |  |  |  |  |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |
| Internal Auditor | v | v | v | v | v | v | v |
| Audit Manager | v |  |  |  | v | v | v |

## Behaviour

- Naming: the document gets a system-generated name; the controller sets the required `report_id` (when empty) to `BR-<year>-Q<quarter>-<NN>`, using the quarter of the current date and a 2-digit sequence for that year and quarter.
- Date checks (errors): `Prepared Date cannot be after Review Date`, `Review Date cannot be after Approval Date`, `Approval Date cannot be after Board Meeting Date`.
- Quarterly metrics: when `quarterly_metrics` is checked, the Q1 to Q4 fields are recalculated on every save for the current calendar year. `q<n>_engagements` counts Audit Engagements created in the quarter with status Finalized or Issued; `q<n>_findings` counts Audit Findings created in the quarter; `q<n>_compliance_score` = Compliance Checks with status Compliant / all Compliance Checks created in the quarter (cancelled documents excluded) x 100, or 0 when there are none; `q<n>_budget_utilization` is set to the fixed value 85.0.
- Financial impact: when `financial_impact` is checked, `potential_savings_identified` = the sum of `financial_impact` on findings that have a Corrective Action Plan in Draft, Approved, In Progress or On Hold; `actual_savings_achieved` = the same sum for findings with a Completed CAP; `cost_of_non_compliance` = the sum of `financial_impact` on findings whose category is Non-Compliance.
- On save, `prepared_by` is set to the session user and `prepared_date` to today when empty.
- On update when `report_status` changes to Approved with no approval date, `approval_date` is set to today and `approved_by` to the current user.
- On update when `report_status` changes to Presented, `board_meeting_date` is set and `distribution_list` is not empty, the message `Board report has been marked as presented. Notifications sent to distribution list.` is shown. The message does not send mail.
- The totals `total_engagements_completed`, `total_high_risk_findings`, `total_critical_findings`, `total_open_recommendations`, `compliance_score` and `material_weaknesses_identified` are read-only and are not calculated by the controller; they are printed by the Board Report Standard format and returned by `get_board_report_summary`.
- Whitelisted `mkaguzi.reporting.doctype.board_report.board_report.create_quarterly_board_report(quarter=None, year=None)` returns an unsaved Draft report titled `Board Report - Q<n> <year>` with a prepared executive summary; it throws `Board report for Q{0} {1} already exists` when a report with that period and a matching `BR-<year>-Q<n>` id exists. Quarter and year default to the current ones.
- Whitelisted `get_board_report_summary(report_name)` returns the id, title, period, status, engagement and finding totals, compliance score, potential and actual savings and the board meeting date.
- Whitelisted `generate_board_presentation(report_name)` shows `Board presentation generation initiated. Please check the presentation slides attachment.` and returns `{message: 'Presentation generation started'}`; it does not create slides.
- Whitelisted `get_quarterly_trends()` returns engagements, findings and compliance scores for Q1 to Q4 of the current year with the labels Q1 to Q4; its compliance figure is based on Compliance Requirement records marked Compliant.
- The Board Report Standard print format lays out the report for the audit committee: header and assurance opinion, executive summary, highlights, risks, activity summary table, quarterly metrics (a quarter row appears only when it has engagements or findings), key findings, corrective action status, financial impact, forward look, board action items and signatories.
- The `report_status` values (Draft, Under Review, Approved, Presented, Archived) are changed by hand; no workflow is attached.

## Related pages

- [Reference index](README.md)
