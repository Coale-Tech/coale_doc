---
title: Committee, quality and external audit
order: 20
---

This page covers the governance records that sit around the audit function: the [Audit Committee Briefing](../reference/audit-committee-briefing.md) the Chief Audit Executive prepares for the committee, the [Audit Committee Meeting](../reference/audit-committee-meeting.md) that records what the committee decided, the [Quality Assessment](../reference/quality-assessment.md) that scores the audit function against the IIA standards, and the [External Auditor Coordination](../reference/external-auditor-coordination.md) record that tracks an external firm's engagement and your reliance on its work.

## Goal

By the end of this procedure you have:

- a quarterly briefing with audit and findings metrics, an assurance opinion and narrative, issued to the committee;
- a meeting record with attendees, agenda, decisions, action items and approved minutes, with committee actions noted on the findings they concern;
- a quality assessment with a conformance score for each standards category, an overall rating and an improvement plan;
- an external audit coordination record with contacts, document requests, a reliance assessment and outcomes.

## Prerequisites

| Task | Roles that can do it |
|---|---|
| Create, edit, submit and cancel an Audit Committee Briefing | Chief Audit Executive and System Manager (also delete); Audit Manager (create, edit, submit, cancel) |
| Read an Audit Committee Briefing | Audit Reviewer, Audit Committee Member |
| Create, edit, submit and cancel an Audit Committee Meeting | Chief Audit Executive, Audit Manager, System Manager |
| Read, edit and submit an Audit Committee Meeting | Audit Committee Member |
| Read an Audit Committee Meeting | Auditor |
| Create, edit, submit and cancel a Quality Assessment | Chief Audit Executive, Audit Manager, System Manager |
| Read and edit a Quality Assessment | Audit Reviewer, Quality Reviewer |
| Read a Quality Assessment | Audit Committee Member |
| Create, edit, submit and cancel an External Auditor Coordination | Chief Audit Executive, Audit Manager, System Manager |
| Edit an External Auditor Coordination | Quality Reviewer |
| Read an External Auditor Coordination | Auditor, Audit Committee Member |

- See [Roles and permissions](../getting-started/roles-and-permissions.md) for the full matrix.
- A **Fiscal Year** record exists. The briefing requires one.
- Audit Engagements, [Audit Findings](../reference/audit-finding.md) and [Audit Universe](../reference/audit-universe.md) records exist for the period if you want the briefing metrics to show real figures.

None of these four DocTypes has a Frappe workflow. Each is submittable, and **Status** is a plain select that you set by hand unless this page says the system sets it. No print format ships for them, so the standard print view and the Email dialog are what you use to distribute them.

## Where to find the records

Open the **Internal Audit** workspace. **Audit Committee Briefing** and **Audit Committee Meeting** are in the sidebar group **Reports**. **Quality Assessment** and **External Auditor Coordination** are in the group **Execute**.

![Internal Audit sidebar, Reports group, with Audit Committee Briefing and Audit Committee Meeting](../images/workspaces-and-navigation-06-reports-and-analytics.png)

![Internal Audit sidebar, Execute group, with Quality Assessment and External Auditor Coordination](../images/workspaces-and-navigation-03-audit-execution.png)

## Part 1: Brief the audit committee

### 1. Let the quarterly job draft the briefing, or create one

At 06:00 on 1 January, 1 April, 1 July and 1 October the scheduler runs `create_quarterly_briefing`. It creates a **Draft** briefing for the calendar quarter that has just started:

| Field | Value set by the job |
|---|---|
| Briefing Title | `Q<n> <year> Audit Committee Briefing`, for example `Q2 2026 Audit Committee Briefing` |
| Period Type | Quarterly |
| Fiscal Year | Your default fiscal year, otherwise the fiscal year that contains today |
| Period Start, Period End | First and last day of the quarter |
| Briefing Date | Today |
| Prepared By | The user the scheduler runs as |
| Status | Draft |

The read-only metrics (step 3) are calculated for that window when the briefing is created. If a briefing with the same title exists, the job returns it and creates nothing, so a repeated run is safe. Complete **Distribution List**, the narrative and the opinion yourself, and send the briefing with the standard **Email** action. See [Scheduled jobs](../administration/scheduled-jobs.md).

To prepare a briefing by hand, open **Reports** > **Audit Committee Briefing** > **Add Audit Committee Briefing**.

| Field | Required | Notes |
|---|---|---|
| Series | Yes | `IIA-ACB-.YYYY.-.####`. |
| Briefing Title | Yes | |
| Period Type | Yes | Quarterly (default), Semi-Annual, Annual, Ad Hoc. |
| Fiscal Year | Yes | Link. |
| Period Start, Period End | Yes | `Period End cannot be before Period Start` blocks the save. |
| Briefing Date | Yes | Default today. |
| Prepared By | Yes | Default you. |
| Chief Audit Executive | No | Link to User. |
| Status | Yes | Draft (default), Under Review, Issued, Cancelled. |

**Notes.** The method that creates a quarterly briefing has no button on the form; create a briefing by hand when you need one outside the quarterly schedule.

### 2. Write the summary and narrative

On the **Summary** tab write the **Executive Summary** and choose **Overall Assurance Opinion**: Satisfactory, Satisfactory with Minor Issues, Needs Improvement or Unsatisfactory. On the **Narrative** tab fill **Key Observations**, **Risk Outlook**, **Recommendations to Committee** and **Forward Look**.

### 3. Read the metrics

The **Metrics** tab is read-only and is calculated for the period between **Period Start** and **Period End**.

| Group | Fields | How they are counted |
|---|---|---|
| Audit Activity Metrics | Audits Planned, Audits Completed, Audits In Progress, Audits Cancelled, Completion Rate (%) | From Audit Engagements whose own period lies inside the briefing period. |
| Findings Metrics | Total Findings, Critical Findings, High Findings, Findings Closed, Findings Open, Findings Overdue | From Audit Findings created inside the briefing period. |
| Risk Indicators | High Risk Areas, Anomaly Alerts | **High Risk Areas** counts every Audit Universe record rated High or Critical for inherent risk (not limited to the period). **Anomaly Alerts** counts alerts of High or Critical severity detected inside the period. |

The system recalculates the metrics only when the record is new or **Period Start** or **Period End** changes. While the briefing is still a draft, saving it with a different period date recalculates the figures; saving it with the dates unchanged does not.

### 4. Review and issue

Set **Status** to **Under Review** by hand while the CAE reviews the draft. Then choose **Submit**. On submit the system sets **Status** to **Issued**.

On the **Distribution** tab, **Distribution List** is a text record of recipients, one per line. Send the briefing to them with the standard **Email** action.

**Notes.** Cancelling a submitted briefing leaves **Status** at Issued. Distribution is manual: use the standard **Email** action or your own mail. The `Mkaguzi - Audit Committee Briefing` email template (subject `Audit Committee Briefing: {{ doc.report_title }}`) refers to fields of the Audit Report, not the briefing; pick it in the Email dialog of an [Audit Report](../reference/audit-report.md), not of a briefing. See [Notifications and emails](../administration/notifications-and-emails.md).

## Part 2: Hold the meeting and approve the minutes

### 5. Create the meeting

Open **Reports** > **Audit Committee Meeting** > **Add Audit Committee Meeting**.

| Field | Required | Notes |
|---|---|---|
| Series | Yes | `IIA-ACM-.YYYY.-.####`. |
| Meeting Title | Yes | |
| Meeting Date | Yes | |
| Meeting Time | No | |
| Meeting Type | Yes | Regular Quarterly (default), Special Session, Annual Review, Closed Session, Joint Session. |
| Location | No | |
| Briefing Reference | No | Link to the Audit Committee Briefing for this meeting. |
| Chairperson | Yes | Link to User. |
| Secretary, Chief Audit Executive | No | Link to User. |
| Status | Yes | Scheduled (default), In Progress, Minutes Drafted, Approved, Cancelled. |

On the **Attendees** tab add one row per person: **Attendee User** or **Attendee Name**, **Role at Meeting** (required: Chairperson, Member, Secretary, Chief Audit Executive, Observer, Management Representative, External Auditor, Guest), **Attendance Status** (Present default, Absent, Remote, Late Arrival) and **Remarks**. Saving a meeting with no attendees shows `No attendees recorded for this meeting.` and still saves.

On the **Agenda & Discussion** tab fill **Agenda**, **Discussion Summary** and **Decisions Made**, and tick **Audit Plan Approved**, **CAE Report Received** and **Risk Outlook Reviewed** as they apply.

On the **Action Items** tab add one row per action: **Action Description** (required), **Responsible Person**, **Due Date**, **Priority** (High, Medium default, Low), **Status** (Open default, In Progress, Completed, Deferred, Cancelled), **Linked Finding** (an Audit Finding) and **Closure Notes**.

On the **Minutes & Documentation** tab write the **Minutes**, and set **Next Meeting Date** and **Attachments List** if needed.

### 6. Approve and submit the minutes

1. Set **Status** to **Minutes Drafted** while the secretary prepares the minutes.
2. To approve, either set **Status** to **Approved** and save, or choose **Submit**.
   - If you set Status to Approved on a draft and **Minutes Approved By** is empty, the system fills **Minutes Approved By** with you and **Minutes Approved Date** with today.
   - On **Submit** the system sets **Status** to **Approved**.
3. On submit, every action item that has a **Linked Finding** adds a comment on that Audit Finding: `Audit Committee action: <description> (assigned to <person>, due <date>)`. Open the finding to see the comment.

**CAE Report Received** is also ticked for you. When an [Audit Report](../reference/audit-report.md) names the meeting in **Presented At (Committee Meeting)** and its status is Finalized or Issued, the system ticks **CAE Report Received** on that meeting. See [Audit reports and board reporting](audit-reports-and-board-reporting.md).

**Notes.** Action items are records on the meeting; track the follow-up in your own task list or create a ToDo yourself. The finding comment is added once, when the meeting is submitted. Send briefing and meeting notices with the standard **Email** action.

## Part 3: Assess the quality of the audit function

### 7. Create the assessment

Open **Execute** > **Quality Assessment** > **Add Quality Assessment**.

| Field | Required | Notes |
|---|---|---|
| Series | Yes | `IIA-QA-.YYYY.-.####`. |
| Assessment Title | Yes | |
| Assessment Type | Yes | Ongoing Internal, Periodic Internal, External Assessment, Self-Assessment with Independent Validation. |
| Assessment Period Start, Assessment Period End | Yes | |
| Lead Assessor | Yes | Link to User. |
| External Assessor Firm | No | For external assessments. |
| Status | Yes | Planned (default), In Progress, Draft Report, Final Report, Approved, Completed. |
| Report Date, Next Assessment Due | No | |

### 8. Rate each standard

On the **Conformance** tab, **Standards Conformance** has one row per standard:

| Column | Required | Options |
|---|---|---|
| Standard Number | Yes | For example `1000`, `1100`, `2010`. |
| Standard Title | Yes | |
| Standard Category | Yes | Attribute (1000-1300), Performance (2000-2600), Implementation Guide. |
| Conformance Rating | Yes | Generally Conforms, Partially Conforms, Does Not Conform, Not Applicable. |
| Evidence Observed, Gaps Identified, Recommendations | No | |
| Priority | No | Critical, High, Medium (default), Low. |

On every save the system scores the rows:

| Rating | Score |
|---|---|
| Generally Conforms | 1.0 |
| Partially Conforms | 0.5 |
| Does Not Conform | 0.0 |
| Not Applicable | Left out |

**Attribute Score** is the average of the Attribute rows times 100 (one decimal). **Performance Score** is the average of the Performance rows times 100. **Overall Conformance Rating** comes from the average of the two scores when both exist, otherwise from the one that exists: 90 or above is Generally Conforms, 60 up to but not including 90 is Partially Conforms, below 60 is Does Not Conform. Implementation Guide rows are not scored. With no scored rows both scores are 0 and the overall rating shows Does Not Conform.

Worked example: four Attribute rows (three Generally Conforms, one Partially Conforms) give 87.5. Two Performance rows (one Generally Conforms, one Does Not Conform) give 50.0. The overall figure is (87.5 + 50.0) / 2 = 68.75, so the rating is Partially Conforms.

### 9. Plan improvements and record approval

On the **Strengths & Opportunities** tab fill **Key Strengths**, **Improvement Opportunities** and **Recommendations Summary**. On the **Action Plan** tab, **Improvement Actions** has one row per action: **Action Description** (required), **Related Standard**, **Responsible Owner**, **Target Completion Date**, **Priority**, **Status** (Open default, In Progress, Completed, Deferred), **Completion Date** and **Closure Notes**.

On the **Approval & Communication** tab record **Reviewed by CAE**, **CAE Review Date**, **Presented to Audit Committee Date**, and tick **Audit Committee Acknowledged** and **Communicated to Stakeholders**. The **References** tab holds **IIA Standards Version** (default `2024 Global Internal Audit Standards`) and **Reference Documents**.

Move **Status** forward by hand and **Submit** when the report is final.

**Notes.** The approval and communication fields are for your own records; no step requires them before you submit. The `get_latest_assessment` method returns the assessment with the latest Report Date among those in Final Report, Approved or Completed status. Stakeholder feedback that supports the IIA stakeholder-feedback expectation is collected through the [Stakeholder Survey](whistleblower-and-stakeholder-feedback.md).

## Part 4: Coordinate with the external auditor

### 10. Create the coordination record

Open **Execute** > **External Auditor Coordination** > **Add External Auditor Coordination**.

| Field | Required | Notes |
|---|---|---|
| Series | Yes | `IIA-EXT-.YYYY.-.####`. |
| Coordination Title | Yes | |
| External Firm | Yes | Name of the firm. |
| Audit Type | Yes | Financial Statement Audit, Regulatory Examination, IT Audit, SOX Audit, Grant Audit, Tax Audit, ESG Assurance, Forensic Audit, Other. |
| Regulatory Body | No | Free text. |
| Fiscal Year | No | |
| Engagement Period Start, Engagement Period End | Yes | `Engagement Period End cannot be before Period Start` blocks the save. |
| Status | Yes | Planned (default), In Progress, Fieldwork, Reporting, Completed, Cancelled. |
| Entry Meeting Date, Exit Meeting Date, Report Issued Date | No | |

On the **Details** tab choose the **Internal Lead** (required) and optionally the **Internal Engagement Reference** (an [Audit Engagement](../reference/audit-engagement.md)), and add **Coordination Notes**. **External Contacts** has one row per person: **Contact Name** (required), **Role**, **Email**, **Phone**, **Is Primary** and **Notes**.

On the **Scope & Approach** tab, **Audit Scope** is required. **Key Areas Covered**, **Methodology Notes** and **Materiality Threshold** are optional.

### 11. Assess reliance

On the **Reliance** tab:

1. Tick **Reliance Planned** if you intend to rely on the external auditor's work or have them rely on yours.
2. Choose **Reliance Evaluation**: Not Assessed (default), High Reliance, Moderate Reliance, Limited Reliance, No Reliance. Write the **Reliance Rationale**.
3. Tick **Independence Verified** and **Competence Verified** when you have checked them.
4. Tick **Reliance Approved** when the CAE approves.

The form refuses to approve before planning (`Cannot approve reliance without first planning reliance`) and warns when Reliance Planned is ticked but the evaluation is still Not Assessed (`Reliance planned but reliance evaluation is Not Assessed.`).

### 12. Track document requests

In **Document Requests** (same tab) add one row per request from the external team: **Document Description** and **Requested Date** (both required), **Required By**, **Requested By Role** (Engagement Partner, Manager, Senior, Other), **Internal Provider**, **Status** (Pending default, In Progress, Provided, Declined, Overdue), **Provided Date** and **Notes**. Each time you save the record, rows still Pending or In Progress whose **Required By** date has passed change to **Overdue**.

### 13. Record outcomes and close

On the **Outcomes & Fees** tab record **External Findings Count**, **Material Findings Count**, **Management Letter Received**, **Findings Shared with Internal**, a **Findings Summary**, the **Audit Fee** with its **Currency**, and **Engagement Letter Attached**. **Submit** the record when the engagement is complete; the system sets **Status** to **Completed**.

**Notes.** Follow up overdue document requests yourself, and enter Audit Findings by hand for the external findings you want to track; the counts are records only. The `get_active_coordinations` method lists records that are not Completed or Cancelled, ordered by Engagement Period End, for dashboards.

## How to verify

1. Open **Audit Committee Briefing** and confirm the quarterly draft exists after a quarter start, with the title `Q<n> <year> Audit Committee Briefing`, **Status** Draft and the period dates of the quarter.
2. Submit a briefing. **Status** shows **Issued**.
3. Create a meeting with one action item that has a **Linked Finding**, then submit it. **Status** shows **Approved** and the finding's comment list shows the `Audit Committee action: ...` entry.
4. In a quality assessment add the four Attribute rows and two Performance rows from the worked example and save. **Attribute Score** shows 87.5, **Performance Score** 50.0 and **Overall Conformance Rating** Partially Conforms.
5. Add a document request with a **Required By** date in the past and save the coordination record. The request's **Status** shows **Overdue**.

## Common errors

| Message | Cause and fix |
|---|---|
| `Period End cannot be before Period Start` | Correct the dates on the briefing. |
| `Engagement Period End cannot be before Period Start` | Correct the engagement dates on the external coordination record. |
| `Cannot approve reliance without first planning reliance` | Tick **Reliance Planned** before **Reliance Approved**. |
| `No attendees recorded for this meeting.` | Add attendee rows. The meeting still saves. |
| Required-field error on **Chairperson** | A meeting needs a chairperson before it saves. |
| Required-field error on **Fiscal Year** | The briefing requires a fiscal year. Create a Fiscal Year record first. |
| Required-field error on **Audit Scope** or **Internal Lead** | Both are required on the coordination record. |

## Related pages

- [Audit Committee Briefing](../reference/audit-committee-briefing.md), [Audit Committee Meeting](../reference/audit-committee-meeting.md), [Quality Assessment](../reference/quality-assessment.md), [External Auditor Coordination](../reference/external-auditor-coordination.md)
- [Audit reports and board reporting](audit-reports-and-board-reporting.md)
- [Findings and corrective actions](findings-and-corrective-actions.md)
- [Compliance management](compliance-management.md)
- [Whistleblower and stakeholder feedback](whistleblower-and-stakeholder-feedback.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
