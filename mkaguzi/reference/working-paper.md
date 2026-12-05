---
title: Working Paper
order: 160
---

A Working Paper is the auditor's documented evidence for one piece of audit work: objective, scope, method, work performed, sample, exceptions, analytical results, conclusion and cross references. It belongs to an Audit Engagement and optionally to one procedure of the engagement's Audit Program. Auditors prepare it, an Audit Reviewer reviews it and an Audit Manager releases it through the Working Paper Sign-off workflow.

**Module:** Audit. **Kind:** tracks changes.

![Working Paper form, Details tab with sample data](../images/working-paper-02-form.png)

## Naming

Naming series (`naming_series` field), default `IIA-WP-.YYYY.-.#####`.

Title field: `wp_title`.

Search fields: `wp_title,engagement_reference`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select | v | `IIA-WP-.YYYY.-.#####` | `IIA-WP-.YYYY.-.#####` |  |
| **Working Paper ID** | `working_paper_id` | Data |  |  |  | Read-only; generated as WP-YYYY-nnnn when empty. Read-only. Not copied. Fetched from `name`. List view. |
| **Engagement Reference** | `engagement_reference` | Link | v |  | -> [Audit Engagement](audit-engagement.md) | Required; the engagement must not be Cancelled or On Hold. List view. List filter. |
| **Procedure Reference** | `procedure_reference` | Link |  |  | -> `Audit Procedure` | Optional Audit Procedure row; its status is updated from the inline findings. |
| **WP Reference No** | `wp_reference_no` | Data | v |  |  | Required free reference; engagement-generated papers use <engagement name>-<nn>. List view. |
| **WP Title** | `wp_title` | Data | v |  |  | List view. |
| **Prepared By** | `prepared_by` | Link | v |  | -> `User` | List filter. |
| **Preparation Date** | `preparation_date` | Date | v |  |  |  |
| **Reviewed By** | `reviewed_by` | Link |  |  | -> `User` |  |
| **Review Date** | `review_date` | Date |  |  |  |  |
| **Review Status** | `review_status` | Select |  | `Not Reviewed` | `Not Reviewed`, `Under Review`, `Review Complete`, `Revision Required` | Controlled by the Working Paper Sign-off workflow. List view. List filter. |

### Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Review Comments** | `review_comments` | Text Editor |  |  |  |  |

### Details - Working Paper Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **WP Type** | `wp_type` | Select | v |  | `Planning Memo`, `Risk Assessment`, `Walkthrough`, `Test of Controls`, `Substantive Test`, `Analytical Review`, `Data Analytics`, `Summary`, `Other` | List view. |
| **Objective** | `objective` | Text |  |  |  |  |
| **Scope** | `scope` | Text |  |  |  |  |
| **Methodology** | `methodology` | Text Editor |  |  |  |  |

### Data & Work - Data Source

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Data Source** | `data_source` | Check |  | `1` |  |  |
| **ERPNext DocType** | `erpnext_doctype` | Link |  |  | -> `DocType` |  |
| **Data Query** | `data_query` | Code |  |  | SQL | SQL text recorded for reference. |

### Data & Work - Work Performed

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Work Performed** | `work_performed` | Text Editor | v |  |  |  |

### Testing & Results - Sample Selection

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Sample Selection** | `sample_selection` | Table |  |  | -> `Sample Item` (child table) | Rows drive Total Sample Size, Items Tested, Exceptions Found and Exception Rate. |

### Testing & Results - Test Results

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Test Results** | `test_results` | Check |  | `1` |  |  |
| **Total Sample Size** | `total_sample_size` | Int |  |  |  | Read-only; number of sample rows. Read-only. |
| **Items Tested** | `items_tested` | Int |  |  |  | Read-only; sample rows not marked Not Tested. Read-only. |
| **Exception Rate** | `exception_rate` | Percent |  |  |  | Read-only; exceptions as a percentage of tested items. Read-only. |
| **Exceptions Found** | `exceptions_found` | Int |  |  |  | Read-only; sample rows with Exception Found ticked. Read-only. |

### Testing & Results

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Errors Found** | `errors_found` | Table |  |  | -> `Error Exception` (child table) |  |

### Testing & Results - Analytical Procedures

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Analytical Procedures** | `analytical_procedures` | Table |  |  | -> `Analytical Procedure Result` (child table) |  |

### Conclusions - Findings

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Findings Identified** | `findings_identified` | Table |  |  | -> `Audit Finding` (child table) | Inline findings; use Promote Findings to Audit Finding to create real Audit Finding records. |

### Conclusions - Conclusions & Recommendations

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Conclusion** | `conclusion` | Text Editor |  |  |  |  |
| **Recommendations** | `recommendations` | Text Editor |  |  |  |  |
| **Management Comments** | `management_comments` | Text Editor |  |  |  |  |

### Conclusions - Cross References

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Cross References** | `cross_references` | Table |  |  | -> `Cross Reference` (child table) |  |

### Version & Attachments - Version Control

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Version Control** | `version_control` | Check |  | `1` |  | When ticked, content changes bump Version Number and add a revision row. |
| **Version Number** | `version_number` | Float |  | `1.0` |  | Read-only; starts at 1.0 and rises by 0.1 per content change. Read-only. |
| **Revision History** | `revision_history` | Table |  |  | -> `Revision` (child table) | Rows are appended automatically; you can also add rows manually. |

### Version & Attachments - Attachments & Notes

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Attachments** | `attachments` | Attach Multiple |  |  |  |  |
| **Notes** | `notes` | Text Editor |  |  |  |  |

## Child tables

### Sample Item

Child table in field `sample_selection` (**Sample Selection**).

One item in the sample of a Working Paper, with its test result and any exception found.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Item ID** | `item_id` | Data | v |  |  | List view. |
| **Item Description** | `item_description` | Text | v |  |  | List view. |
| **Sample Amount** | `sample_amount` | Currency |  |  |  |  |
| **Test Result** | `test_result` | Select |  |  | `Pass`, `Fail`, `Not Tested` |  |
| **Exception Found** | `exception_found` | Check |  |  |  |  |
| **Exception Details** | `exception_details` | Text |  |  |  |  |

- Working Paper counts these rows into Total Sample Size, Items Tested, Exceptions Found and Exception Rate.
- Rows are saved as you enter them. Apply these rules yourself when you fill a row: `Exception Details are required when Exception Found is checked` and sets Exception Found automatically when Test Result is Fail.

### Error Exception

Child table in field `errors_found` (**Errors Found**).

One error or exception recorded in a Working Paper, with type, severity, financial impact, root cause and corrective action.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Error ID** | `error_id` | Data | v |  |  | List view. |
| **Error Type** | `error_type` | Select | v |  | `Mathematical Error`, `Omission`, `Duplication`, `Misclassification`, `Timing Difference`, `Other` | List view. |
| **Error Description** | `error_description` | Text | v |  |  |  |
| **Severity** | `severity` | Select |  |  | `Low`, `Medium`, `High`, `Critical` |  |
| **Impact Amount** | `impact_amount` | Currency |  |  |  |  |
| **Root Cause** | `root_cause` | Text |  |  |  |  |
| **Corrective Action** | `corrective_action` | Text |  |  |  |  |
| **Status** | `status` | Select |  | `Open` | `Open`, `Resolved`, `Accepted` |  |

- Rows are saved as you enter them. Apply these rules yourself when you fill a row: `Corrective Action is required for Critical severity errors` and `Corrective Action is required to mark error as Resolved`.

### Analytical Procedure Result

Child table in field `analytical_procedures` (**Analytical Procedures**).

One analytical procedure performed in a Working Paper (ratio, trend, reasonableness or regression test), comparing an expected result with the actual result.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Procedure Name** | `procedure_name` | Data | v |  |  | List view. |
| **Procedure Type** | `procedure_type` | Select |  |  | `Ratio Analysis`, `Trend Analysis`, `Reasonableness Test`, `Regression Analysis`, `Other` |  |
| **Expected Result** | `expected_result` | Float |  |  |  |  |
| **Actual Result** | `actual_result` | Float | v |  |  |  |
| **Variance** | `variance` | Float |  |  |  | Read-only. |
| **Variance %** | `variance_percentage` | Percent |  |  |  | Read-only. |
| **Threshold %** | `threshold` | Percent |  |  |  | Variance percentage tolerance used by the row controller to set Result Status. |
| **Result Status** | `result_status` | Select |  |  | `Within Threshold`, `Above Threshold`, `Below Threshold` | Read-only; intended values Within Threshold, Above Threshold, Below Threshold. Read-only. |
| **Analysis Notes** | `analysis_notes` | Text |  |  |  |  |

- Rows are saved as you enter them. Apply these rules yourself when you fill a row: Variance = Actual - Expected, Variance % = Variance / Expected x 100 (0 when Expected is 0) and Result Status: Above Threshold or Below Threshold when the absolute Variance % exceeds Threshold % (by sign), otherwise Within Threshold.

### Audit Finding

Child table in field `findings_identified` (**Findings Identified**).

An Audit Finding records one issue raised during an audit engagement, written in the condition, criteria, cause, consequence and recommendation (5C) structure. Auditors create it, rate its risk, capture management's response and the corrective action, and track it until it is verified and closed. It is the central record of the findings process: Corrective Action Plans, Follow-up Trackers, Audit Reports and the findings reports and charts are all built on it.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select | v | `IIA-FND-.YYYY.-.#####` | `IIA-FND-.YYYY.-.#####` |  |
| **Finding ID** | `finding_id` | Data |  |  |  | Generated by the controller at naming time as FND-<engagement>-<year>-<NNN>; the document name itself comes from the naming series. Read-only. Not copied. Fetched from `name`. |
| **Audit Engagement** | `engagement_reference` | Link |  |  | -> [Audit Engagement](audit-engagement.md) | List view. List filter. |
| **Working Paper** | `working_paper_reference` | Link |  |  | -> [Working Paper](working-paper.md) |  |
| **Finding Title** | `finding_title` | Data | v |  |  | List view. |
| **Finding Category** | `finding_category` | Select | v |  | `Control Deficiency`, `Non-Compliance`, `Inefficiency`, `Error`, `Fraud Indicator`, `Best Practice Opportunity` | List view. List filter. |

#### Details - Finding Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Condition (What was found)** | `condition` | Text Editor | v |  |  | How issue relates to company goals/expectations |
| **Criteria (What should be)** | `criteria` | Text Editor | v |  |  | What issues were identified and why audit was requested |
| **Cause (Why it happened)** | `cause` | Text Editor |  |  |  | Root cause analysis of the issue |
| **Consequence (Impact/Outcomes)** | `consequence` | Text Editor |  |  |  | Outcomes, financial implications, governance impact |
| **Affected Period** | `affected_period` | Data |  |  |  |  |
| **Affected Locations** | `affected_locations` | Table |  |  | -> `Finding Affected Location` (child table) |  |

#### Details - Evidence

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Evidence** | `evidence` | Table |  |  | -> `Finding Evidence` (child table) |  |
| **Sample Size** | `sample_size` | Int |  |  |  |  |
| **Exceptions Found** | `exceptions_found` | Int |  |  |  |  |
| **Exception Rate** | `exception_rate` | Percent |  |  |  | Read-only percentage = exceptions_found / sample_size x 100, calculated on save. Read-only. |

#### Risk

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Risk Area** | `risk_area` | Link |  |  | -> [Audit Universe](audit-universe.md) | List filter. |
| **Risk Category** | `risk_category` | Select |  |  | `Financial`, `Operational`, `Compliance`, `IT`, `Reputational`, `Strategic` |  |
| **Risk Rating** | `risk_rating` | Select |  |  | `Critical`, `High`, `Medium`, `Low` | Derived from `risk_score` when likelihood and impact are both set; otherwise entered by hand. Used by Audit Report population, Management Dashboard counts, AI review and the CAP priority mapping. List view. List filter. |
| **Severity** | `severity` | Select |  |  | `Critical`, `High`, `Medium`, `Low` | Entered by hand and never calculated; used by the Open Findings by Severity report, number cards, charts and the Finding Assigned email. List view. |
| **Risk Score** | `risk_score` | Int |  |  |  | Calculated as likelihood score times impact score (1 to 25) whenever both fields are set. |
| **Likelihood** | `likelihood` | Select |  |  | `Rare`, `Unlikely`, `Possible`, `Likely`, `Almost Certain` |  |
| **Impact** | `impact` | Select |  |  | `Insignificant`, `Minor`, `Moderate`, `Major`, `Catastrophic` |  |
| **Financial Impact** | `financial_impact` | Currency |  |  |  |  |
| **Financial Impact Type** | `financial_impact_type` | Select |  |  | `Actual Loss`, `Potential Loss`, `Revenue Leakage`, `Inefficiency Cost`, `Opportunity Cost` |  |

#### Recommendation

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Recommendation** | `recommendation` | Text Editor | v |  |  |  |

#### Recommendation - Corrective Action Plan

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Action Plan Description** | `action_plan_description` | Text Editor |  |  |  |  |
| **Responsible Person** | `responsible_person` | Link |  |  | -> `User` | List view. |
| **Responsible Department** | `responsible_department` | Link |  |  | -> `Department` |  |
| **Target Completion Date** | `target_completion_date` | Date |  |  |  | List view. |
| **Estimated Cost** | `estimated_cost` | Currency |  |  |  |  |
| **Resources Required** | `resources_required` | Text |  |  |  |  |
| **Milestones** | `milestones` | Table |  |  | -> `Finding Action Milestone` (child table) | Rows are entered by the user; the row-level checks defined on Finding Action Milestone are not invoked when the finding is saved. |

#### Response - Management Response

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Management Agrees** | `management_agrees` | Select |  |  | `Agree`, `Partially Agree`, `Disagree` |  |
| **Management Comments** | `management_comments` | Text Editor |  |  |  |  |
| **Response Date** | `response_date` | Date |  |  |  |  |
| **Responded By** | `responded_by` | Link |  |  | -> `User` |  |
| **Finding Status** | `finding_status` | Select | v |  | `Open`, `Action in Progress`, `Pending Verification`, `Closed`, `Accepted as Risk`, `Management Override` | Moves through the Audit Finding Closure workflow; each change is logged to `status_history` and as a timeline Comment. List view. List filter. |
| **Status History** | `status_history` | Table |  |  | -> `Finding Status Change` (child table) | Rows are appended automatically on save with the reason `Status updated via system`. |

#### Response - Follow-up

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Follow-up Required** | `follow_up_required` | Check |  | `1` |  | List view. |
| **Follow-up Frequency** | `follow_up_frequency` | Select |  |  | `Monthly`, `Quarterly`, `Semi-Annual`, `Annual`, `One-time` |  |
| **Next Follow-up Date** | `next_follow_up_date` | Date |  |  |  | Calculated on save from the response date and `follow_up_frequency`; independent of any Follow-up Tracker. |
| **Follow-up History** | `follow_up_history` | Table |  |  | -> `Finding Follow-up Activity` (child table) | Child rows are entered by the user; the row-level checks defined on Finding Follow-up Activity are not invoked when the finding is saved. |
| **Overdue Days** | `overdue_days` | Int |  |  |  | Read-only; today minus target completion date, recalculated only when the finding is saved. Read-only. |
| **Escalation Required** | `escalation_required` | Check |  |  |  | Set to 1 on save when `overdue_days` is greater than 0. Read-only. |
| **Escalation Level** | `escalation_level` | Select |  |  | `Manager`, `CAE`, `Audit Committee`, `Board` | Set on save from `overdue_days`: Manager up to 30 days, CAE 31-60, Audit Committee 61-90, Board over 90. |

#### Verification - Verification

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Verification Required** | `verification_required` | Check |  | `1` |  |  |
| **Verification Date** | `verification_date` | Date |  |  |  |  |
| **Verified By** | `verified_by` | Link |  |  | -> `User` |  |
| **Verification Method** | `verification_method` | Select |  |  | `Document Review`, `Re-testing`, `Observation`, `Interview`, `Data Analysis` |  |
| **Verification Results** | `verification_results` | Text Editor |  |  |  |  |
| **Verification Status** | `verification_status` | Select |  |  | `Pending`, `Verified-Closed`, `Verified-Partially Implemented`, `Not Implemented` |  |
| **Verification Evidence** | `verification_evidence` | Attach |  |  |  |  |

#### Closure & History - Closure Information

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Closure Date** | `closure_date` | Date |  |  |  | Defaults to the submit date when the finding is submitted without one. |
| **Closed By** | `closed_by` | Link |  |  | -> `User` | Defaults to the user who submits the finding. |
| **Closure Reason** | `closure_reason` | Select |  |  | `Fully Implemented`, `Accepted as Risk`, `No Longer Applicable`, `Management Override` |  |
| **Closure Notes** | `closure_notes` | Text Editor |  |  |  |  |
| **Approval Required for Closure** | `approval_required_for_closure` | Check |  |  |  |  |
| **Closure Approved By** | `closure_approved_by` | Link |  |  | -> `User` |  |
| **Closure Approval Date** | `closure_approval_date` | Date |  |  |  |  |

#### Closure & History - Reporting

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Include in Report** | `include_in_report` | Check |  | `1` |  |  |
| **Reported to Management** | `reported_to_management` | Check |  |  |  |  |
| **Reported to Audit Committee** | `reported_to_audit_committee` | Check |  |  |  |  |
| **Reported to Board** | `reported_to_board` | Check |  |  |  |  |
| **Report Reference** | `report_reference` | Link |  |  | -> [Audit Report](audit-report.md) | Link to the Audit Report that includes the finding. Set by you; the Audit Report does not fill it. |

#### Closure & History - Related Findings

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Related Findings** | `related_findings` | Table |  |  | -> `Finding Related Finding` (child table) |  |
| **Repeat Finding** | `repeat_finding` | Check |  |  |  | Entered by the user; used by the repeat findings KPI and the print format. |
| **Previous Finding Reference** | `previous_finding_reference` | Link |  |  | -> [Audit Finding](audit-finding.md) |  |
| **Previous Finding Date** | `previous_finding_date` | Date |  |  |  |  |
| **Repeat Count** | `repeat_count` | Int |  |  |  |  |
| **Attachments** | `attachments` | Attach |  |  |  |  |
| **Notes** | `notes` | Text Editor |  |  |  |  |
| **Created By** | `created_by` | Link |  |  | -> `User` | Read-only. |
| **Created On** | `created_on` | Datetime |  |  |  | Read-only. |
| **Last Modified** | `last_modified` | Datetime |  |  |  | Read-only. |

#### Closure & History - Agent Information

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Source Agent** | `source_agent` | Select |  |  | `Financial`, `Risk`, `Compliance` | Set by the automated agents that create the finding. Read-only. |
| **Auto Generated** | `auto_generated` | Check |  |  |  | Checked by the automated agents; user-created findings leave it unchecked. Read-only. |
| **Agent Execution Log** | `agent_execution_log` | Link |  |  | -> [Agent Execution Log](agent-execution-log.md) | Read-only. |

#### AI Review - Assessment

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **AI Review Status** | `ai_review_status` | Select |  |  | `Pending`, `Reviewed`, `Skipped`, `Failed` | Set to Pending by the agents when they create a finding, then to Reviewed or Failed by the AI review job. Read-only. |
| **AI Severity Suggestion** | `ai_severity_suggestion` | Select |  |  | `Critical`, `High`, `Medium`, `Low` | Read-only. |
| **Severity Mismatch** | `severity_mismatch` | Check |  |  |  | Set by the AI review job when the AI's suggested severity differs from `risk_rating`. Read-only. |
| **AI Model Used** | `ai_model_used` | Data |  |  |  | Read-only. |
| **AI Reviewed On** | `ai_reviewed_on` | Datetime |  |  |  | Read-only. |

#### AI Review - Risk Narrative

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **AI Risk Narrative** | `ai_risk_narrative` | Small Text |  |  |  | Read-only. |

#### AI Review - Analysis

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **AI Root Cause Analysis** | `ai_root_cause_analysis` | Text Editor |  |  |  | Read-only. |
| **AI Recommendation Refinement** | `ai_recommendation_refinement` | Text Editor |  |  |  | Read-only. |

#### AI Review - Raw AI Response

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **AI Review Notes** | `ai_review_notes` | Text Editor |  |  |  | Read-only. |

- Naming: the document name comes from the naming series `IIA-FND-.YYYY.-.#####`. The read-only `finding_id` is generated separately as `FND-<engagement name, or GEN when no engagement>-<year of the engagement's Period Start, or the current year>-<NNN>`, where NNN is the highest existing sequence for that prefix plus one, padded to 3 digits.
- Risk score and rating: when both `likelihood` and `impact` are set, `risk_score` = likelihood score x impact score. Likelihood scores are Rare 1, Unlikely 2, Possible 3, Likely 4, Almost Certain 5. Impact scores are Insignificant 1, Minor 2, Moderate 3, Major 4, Catastrophic 5. `risk_rating` is then set from the score: 16 or more Critical, 10 or more High, 6 or more Medium, otherwise Low. If either field is empty, `risk_score` and `risk_rating` are left as entered.
- `severity` is never calculated. It is a separate Select (Critical, High, Medium, Low) that you set yourself; the Open Findings by Severity report, the Critical Findings number card and the Findings by Severity chart use `severity`, while Audit Report, Management Dashboard and AI review use `risk_rating`.
- Exception rate: when `sample_size` is greater than 0 and `exceptions_found` is set, `exception_rate` = `exceptions_found` / `sample_size` x 100.
- Date checks: `Target Completion Date cannot be before Response Date` (error) when both dates are set and the target is earlier than the response date. `Verification Date cannot be before Closure Date` (error) when both are set. If `closure_date` is later than `target_completion_date` a message `Finding closed after target completion date` is shown and the save continues.
- Overdue handling runs on every save: `overdue_days` = today minus `target_completion_date` when positive. When `overdue_days` is greater than 0, `escalation_required` is checked and `escalation_level` is set to Manager (1-30 days), CAE (31-60), Audit Committee (61-90) or Board (more than 90). Otherwise `overdue_days` is 0, `escalation_required` is cleared and `escalation_level` is blanked. The values are not refreshed by a scheduled job; they change only when the finding is saved. The calculation does not look at `finding_status`.
- Next follow-up date: when `follow_up_required` is checked and `follow_up_frequency` is set, `next_follow_up_date` = (`response_date`, else `created_on`, else the save date) plus 30 (Monthly), 90 (Quarterly), 180 (Semi-Annual) or 365 (Annual) days. One-time sets nothing. When `response_date` is empty the base is the save date, so the value moves forward on each save.
- Status guard: `validate` contains a hard-coded transition table (Open to Action in Progress, Accepted as Risk or Management Override; Action in Progress to Pending Verification, Accepted as Risk or Management Override; Pending Verification to Closed or Action in Progress; Closed, Accepted as Risk and Management Override are final) that raises `Invalid status transition from {0} to {1}`. The guard is skipped when an active Workflow exists for Audit Finding, and the shipped Audit Finding Closure workflow is active, so status moves are governed by the workflow.
- Status history: each save of an existing finding appends a row to `status_history` (previous status, new status, today's date, the session user, reason `Status updated via system`). A Comment `Finding Status changed from <old> to <new>` is also added to the timeline by the `on_update` event handler `mkaguzi.hooks_handlers.log_status_change` when `finding_status` changes.
- High-risk notification: when an existing finding's `risk_rating` changes to Critical or High, `responsible_person` is set and no Corrective Action Plan is linked to the finding, an email with the subject `Action needed: {rating} risk finding without a corrective plan` is sent to the responsible person. The finding does not create a CAP in this case. Mail failures are written to the Error Log under `Audit Finding Notification`.
- Automatic draft CAP: on update, when `finding_status` changes to Action in Progress, `responsible_person`, `responsible_department` and `target_completion_date` are all set and no CAP exists for the finding, a draft Corrective Action Plan is created and inserted (permissions ignored) using the same mapping as the Corrective Action Plan button, and the message `Draft Corrective Action Plan {0} created.` is shown.
- Submit: `before_submit` raises `Only closed findings can be submitted` unless `finding_status` is Closed. On submit `closure_date` defaults to today and `closed_by` to the session user.
- Form buttons (`audit_finding.js`): Create > Corrective Action Plan (shown on saved findings; maps the finding into a new CAP). AI Review > Re-run AI Review (shown only when `ai_review_status` is Reviewed or Failed; asks for confirmation, calls `mkaguzi.agents.ai_reviewer.rerun_ai_review` and queues a new review). The form header shows an indicator `AI Review: <status>` (Pending orange, Reviewed green, Failed red, Skipped grey) and a red indicator `Severity Mismatch: Agent (<risk_rating>) vs AI (<ai_severity_suggestion>)` when `severity_mismatch` is set. The AI Review section is visible when `ai_review_status` is set and is not Pending.
- Whitelisted methods: `mkaguzi.findings.doctype.audit_finding.audit_finding.make_corrective_action_plan(source_name, target_doc=None)` maps title (`finding_title` to `title`), `recommendation` to `action_description`, `audit_finding`, `responsible_person`, `responsible_department`, `target_completion_date` and `priority` (from `risk_rating`, default Medium) and returns an unsaved CAP. `mkaguzi.findings.doctype.audit_finding.audit_finding.get_finding_summary(engagement=None)` returns `{total, by_status, by_risk, by_category}` for the engagement, or an empty object when no engagement is passed.
- Workflow: the Audit Finding Closure workflow drives `finding_status` (Open, Action in Progress, Pending Verification, Closed, Accepted as Risk, Management Override). See the workflow notes for roles and actions.
- Deleting a finding first stores a copy in an Audit Archive record (`on_trash` handler `mkaguzi.hooks_handlers.archive_on_trash`).
- Repeat-finding fields (`repeat_finding`, `previous_finding_reference`, `previous_finding_date`, `repeat_count`) are entered by the user; no controller sets or checks them. They are read by the repeat-findings KPI and printed on the Audit Finding Sheet.
- Findings raised by the automated agents are created with `finding_status` Open, `source_agent`, `auto_generated` checked, `ai_review_status` Pending and `severity` and `risk_rating` set to the agent's severity; they are then queued for AI review when AI is enabled.

### Cross Reference

Child table in field `cross_references` (**Cross References**).

A cross reference from a Working Paper to another working paper, audit program, risk assessment, audit report or other document, with an optional page number.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Reference Type** | `reference_type` | Select | v |  | `Working Paper`, `Audit Program`, `Risk Assessment`, `Audit Report`, `Other Document` | List view. |
| **Reference ID** | `reference_id` | Data | v |  |  | List view. |
| **Reference Title** | `reference_title` | Data |  |  |  |  |
| **Page Number** | `page_number` | Data |  |  |  |  |
| **Notes** | `notes` | Text |  |  |  |  |

### Revision

Child table in field `revision_history` (**Revision History**).

One revision history row of a Working Paper: version number, date, reviser, reason and a description of the change.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Version Number** | `version_number` | Float | v |  |  | List view. |
| **Revision Date** | `revision_date` | Date | v |  |  | List view. |
| **Revised By** | `revised_by` | Link | v |  | -> `User` |  |
| **Revision Reason** | `revision_reason` | Select |  |  | `Content Update`, `Review Feedback`, `Error Correction`, `Additional Information`, `Other` |  |
| **Changes Made** | `changes_made` | Text | v |  |  |  |

- Rows are appended automatically by Working Paper when Version Control is ticked and its content changes (reason Content Update); you can also add rows by hand.

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| Chief Audit Executive | v | v | v | v | v | v | v |
| Audit Manager | v | v | v |  | v | v | v |
| Auditor | v | v | v |  | v | v | v |
| Quality Reviewer | v | v |  |  | v | v | v |
| Audit Reviewer | v |  |  |  | v | v | v |
| Audit Committee Member | v |  |  |  | v |  | v |
| System Manager | v | v | v | v | v | v | v |

## Linked DocTypes

- [Audit Engagement](audit-engagement.md): via `engagement_reference`, `Audit Finding.engagement_reference`
- `Audit Procedure`: via `procedure_reference`
- `User` (stock Frappe/ERPNext DocType): via `prepared_by`, `reviewed_by`, `Audit Finding.responsible_person`, `Audit Finding.responded_by`, `Audit Finding.verified_by`, `Audit Finding.closed_by`, `Audit Finding.closure_approved_by`, `Audit Finding.created_by`, `Revision.revised_by`
- `DocType` (stock Frappe/ERPNext DocType): via `erpnext_doctype`
- [Working Paper](working-paper.md): via `Audit Finding.working_paper_reference`
- [Audit Universe](audit-universe.md): via `Audit Finding.risk_area`
- `Department` (stock Frappe/ERPNext DocType): via `Audit Finding.responsible_department`
- [Audit Report](audit-report.md): via `Audit Finding.report_reference`
- [Audit Finding](audit-finding.md): via `Audit Finding.previous_finding_reference`
- [Agent Execution Log](agent-execution-log.md): via `Audit Finding.agent_execution_log`

## Behaviour

- Working Paper ID is assigned as `WP-<year>-<nnnn>` (next number after the highest ID for the year) when empty.
- Date checks: `Preparation Date cannot be in the future` and `Review Date cannot be before Preparation Date`.
- A working paper cannot be saved for an engagement whose Status is Cancelled or On Hold: `Cannot create Working Paper for engagement in '{0}' status`.
- When Procedure Reference is set and the owning Audit Program has an engagement different from this paper's engagement, the save fails with `Procedure does not belong to the selected engagement` (template programs are not checked).
- When the Sample Selection table has rows the paper calculates Total Sample Size (all rows), Items Tested (rows whose Test Result is not Not Tested), Exceptions Found (rows with Exception Found ticked) and Exception Rate = Exceptions Found / Items Tested x 100 (0 when no item is tested).
- When Procedure Reference is set and Findings Identified has rows, the linked procedure's status is written directly: Issues Found if any inline finding is Open or Action in Progress (a blank finding status counts as Open), otherwise Completed.
- Version control (when Version Control is ticked and the document is not new): if Objective, Scope, Methodology, Work Performed, Conclusion, Recommendations or Findings Identified differ from the saved value, Version Number increases by 0.1 and a Revision History row is appended (today, current user, reason Content Update, text `Working paper content updated`).
- Form button Actions > Promote Findings to Audit Finding appears on a saved paper that has inline findings. After confirmation it calls `promote_findings_to_audit_finding`, which creates one draft Audit Finding per row (status Open, linked to this paper and its engagement, using the row's title, category, condition, criteria, recommendation, risk inputs, cause and effect where present and placeholder text `To be documented` otherwise), then reloads the form with the alert `Created {0} Audit Finding(s)`. It raises `This working paper has no inline findings to promote` if there are no rows.
- Whitelisted `create_working_paper_from_procedure(procedure_name)` sets Engagement Reference (from the procedure's program), Procedure Reference, title (the procedure section, otherwise its number), WP Type (Test of Controls for Inspection procedures, otherwise Substantive Test), Objective (the procedure's control objective) and Prepared By (current user) and inserts the paper.
- Whitelisted `get_working_papers_by_engagement(engagement_name)` and `get_working_papers_by_procedure(procedure_name)` list papers, newest first.
- Working Paper Sign-off workflow drives Review Status: Not Reviewed, Under Review, Revision Required and Review Complete (see the workflow page).
- Deleting a working paper writes a snapshot to Audit Archive first. Draft papers are created automatically when an engagement enters Fieldwork and by `mkaguzi.api.workpaper_templates.instantiate_workpaper`.

## Related pages

- [Reference index](README.md)
