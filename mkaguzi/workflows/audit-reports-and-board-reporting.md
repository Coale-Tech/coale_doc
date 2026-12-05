---
title: Audit reports and board reporting
order: 110
---

This page covers how audit results are packaged for readers: the [Audit Report](../reference/audit-report.md) for an engagement and its approval workflow, the [Board Report](../reference/board-report.md) for the Audit Committee, the [Report Template](../reference/report-template.md) library, the [Management Dashboard](../reference/management-dashboard.md) and the [Advanced Reporting Engine](../reference/advanced-reporting-engine.md). It also describes the two print formats, **Audit Report Standard** and **Board Report Standard**. The findings that feed these documents are covered on [Findings and corrective actions](findings-and-corrective-actions.md).

## Goal

By the end of this procedure you have:

- an Audit Report for an engagement, with the finding tables filled from the engagement's findings, written content and an opinion, moved to Issued through the Audit Report Approval workflow;
- a Board Report for a quarter with the quarterly figures calculated;
- a Management Dashboard whose KPI fields are refreshed;
- the PDF output from the standard print formats.

## Prerequisites

- An [Audit Engagement](../reference/audit-engagement.md) with findings recorded against it (the **Audit Engagement** field on each finding is what links them).
- Your role. The matrix is in [Roles and permissions](../getting-started/roles-and-permissions.md).

| Document | Create and edit | Submit, cancel, amend | Read only |
|---|---|---|---|
| Audit Report | Chief Audit Executive, Audit Manager, System Manager (full); Auditor (create and edit, cannot submit); Quality Reviewer (edit, cannot create) | Chief Audit Executive, Audit Manager, System Manager | Audit Reviewer, Audit Committee Member |
| Board Report | System Manager, Internal Auditor (including delete) | not submittable | Audit Manager |
| Report Template | System Manager, Internal Auditor (including delete) | not submittable | Audit Manager |
| Management Dashboard | System Manager, Internal Auditor (including delete) | not submittable | Audit Manager |
| Advanced Reporting Engine | System Manager (full); Compliance Manager (create, edit, read) | not submittable | Auditor (read, email, export, print) |

- The Audit Report Approval workflow has self approval off: the user who created the report cannot apply a workflow action to it (the Administrator user is exempt).

## Part 1: Prepare an Audit Report

### 1. Create the report

Open the **Internal Audit** workspace, then **Reports** > **Audit Report** > **Add Audit Report**. The record name comes from `IIA-RPT-.YYYY.-.#####`; the read-only **Report ID** is `AR-<year>-<NNNN>`.

![Audit Report form](../images/audit-report-02-form.png)

| Field | Required | Notes |
|---|---|---|
| Audit Engagement | Yes | The engagement whose findings the report pulls. |
| Report Title | Yes | |
| Report Type | Yes | Full Audit Report, Executive Summary, Management Letter, Board Report, Follow-up Report, Special Report. |
| Report Date | Yes | |
| Report Period | No | Free text. |
| Report Status | Yes | Draft, Under Review, Finalized, Issued. Under the workflow it moves through the actions below. |
| Presented At (Committee Meeting) | No | Link to an [Audit Committee Meeting](../reference/audit-committee-meeting.md). |

### 2. Let the system fill the finding tables

On the first save, when both the **Key Findings Summary** and **Detailed Findings** tables are empty and an engagement is set, the system reads every Audit Finding whose Audit Engagement is that engagement and fills:

- **Key Findings Summary**: one row for each finding whose **Risk Rating** is Critical or High (Finding Reference, Finding Title, Risk Rating and a Summary of the form `Critical finding related to <finding title>`);
- **Detailed Findings**: one row for each finding rated Critical, High or Medium, with Condition, Criteria, Cause, Effect (from the finding's Consequence), Recommendation, Management Response (from Management Comments), Action Plan and Target Date. Rows are numbered `Finding 1`, `Finding 2` and so on. Each row has an **Include in Report** box, ticked by default.

Low-rated findings are not added. The text of the Summary says "Critical" for High findings as well.

### 3. Refresh the tables when findings change

Open the saved report and choose **Actions** > **Refresh Findings**. Confirm `Rebuild the finding tables from the current Audit Findings? This replaces existing rows.` The two tables are cleared and rebuilt; the page shows `Findings refreshed from engagement <name>` and the alert `Refreshed: <n> key, <n> detailed`. Anything you typed in those rows is lost. The button appears only on saved reports that have an engagement.

If the report has no engagement, the action stops with `Report has no linked engagement to pull findings from`.

### 4. Write the report

| Tab | Content |
|---|---|
| Report Content | Executive Summary, Background, Audit Scope, Audit Objectives, Methodology. |
| Findings & Opinion | Key Findings Summary and Detailed Findings tables; Overall Audit Opinion (Satisfactory, Satisfactory with Minor Improvements, Needs Improvement, Unsatisfactory); Opinion Basis, Positive Observations, Areas for Improvement, Conclusion, Acknowledgements. |
| Appendices & Distribution | Appendices table; Distribution List table (Recipient Name required; Recipient Title, Recipient Email; Distribution Method required: Email, Hard Copy or Portal; Sent Date; Read Receipt). |
| Approval & Version | Prepared By and Preparation Date; Reviewed By, Review Date, Review Comments; Approved By and Approval Date; Management Acknowledgement with its date and user; Report File; Report Template; Version Number (default 1.0); Revision History; Notes. |

The save checks the three sign-off dates against the Report Date: `Preparation Date cannot be after Report Date`, `Review Date cannot be after Report Date`, `Approval Date cannot be after Report Date`.

### 5. Move the report through the Audit Report Approval workflow

The workflow **Audit Report Approval** (state field `report_status`, active) governs the report. Use the **Actions** menu.

```mermaid
flowchart LR
    D[Draft] -->|Submit for Review: Auditor| U[Under Review]
    U -->|Finalize: Audit Manager| F[Finalized]
    U -->|Reject: Audit Manager| D
    F -->|Issue: Audit Manager| I[Issued]
```

| State | Document status | Who can edit in this state |
|---|---|---|
| Draft | Draft | Auditor |
| Under Review | Draft | Audit Manager |
| Finalized | Draft | Audit Manager |
| Issued | Submitted | Audit Manager |

**Issue** submits the report. After it, the report is not editable.

### 6. Know what the system does on status changes

- Each change of **Report Status** to Under Review, Finalized or Issued adds a row to **Revision History** (the text is `Status changed from <old> to <new>`) and raises **Version Number** by 0.1, so a report that goes through the three states ends at 1.3. A return to Draft adds no row. The status change is also logged as a timeline comment.
- When the status is **Issued** and the engagement is not already Issued or Cancelled, the engagement's **Status** is set to Issued.
- When a **Presented At (Committee Meeting)** is linked and the status is Finalized or Issued, that meeting's **CAE Report Received** box is ticked.
- On submit with Report Status Issued, the notification **Mkaguzi - Audit Report Issued** emails Prepared By, Reviewed By and Approved By with the subject `Audit Report Issued: <report title>`.
- Deleting a report archives a copy to the [Audit Archive](../reference/audit-archive.md).

**Notes.** Send the report to the people in the **Distribution List** with the standard **Email** action, and record the date in **Sent Date**; **Read Receipt** is a field you complete yourself. **Report File** is an attachment you add yourself. The **Report Template** link is reference information only. The method `generate_report_pdf` marks the report Finalized and shows `Report PDF generation initiated. Please check the report file attachment.`; attach the PDF to **Report File** yourself. The method has no button.

### 7. Print

Open the report, **Menu** > **Print**, and choose **Audit Report Standard**. It prints:

- a cover page (title, period, date, type, overall opinion) and the distribution list;
- Executive Summary, Background, Objectives, Scope, Methodology;
- the key findings summary table;
- each Detailed Findings row with **Include in Report** ticked: Condition, Criteria, Cause, Effect, Recommendation, Management Response and target date;
- Opinion Basis, Positive Observations, Areas for Improvement, Conclusion;
- a signature table for prepared, reviewed, approved and management acknowledgement.

To leave a finding out of the printout, untick **Include in Report** on its row.

## Part 2: Maintain Report Templates

Open **Internal Audit** > **Templates** > **Report Template**. A template describes layout, styling and content structure for a type of report.

| Field | Required | Notes |
|---|---|---|
| Template ID | Yes | Filled with `RT-<year>-<NNNN>` when empty. |
| Template Name | Yes | |
| Template Type | Yes | Full Audit Report, Executive Summary, Management Report, Board Report, Compliance Report. |
| Is Default Template, Is Active | No | Only one default is allowed per type. |
| Header, Body, Content, Styling and Audit Info settings | No | Logo, company name, colours, fonts, margins, page size and orientation, include flags, table styling, highlight colours for Critical, High and Medium, footer text (default `Confidential - Internal Audit Report`), page numbering. |

Ticking **Is Default Template** clears the flag on the other templates of the same type. If another default already exists when you save, the message is `A default template already exists for <type>. Please uncheck 'Is Default Template' for the existing template first.`

The app installs a set of starting templates that includes Executive Summary (1-Page Board), Detailed Audit Report (IIA 2400 Standard), Management Letter and Follow-up Report, Quality Assurance Review Report and Annual Audit Activity Report; none is marked default.

**Notes.** The template settings are reference information that you record for your own use; no printout depends on them. Three helper methods exist without buttons: `get_default_template` (the active default for a type, else the first active template of that type), `get_template_config` (the settings grouped as header, body, content, styling and footer) and `create_default_templates` (adds a `Default <type>` template for each type without a default and shows `Created default template: <name>`).

## Part 3: Prepare a Board Report

### 1. Create the report

Open **Internal Audit** > **Reports** > **Board Report** > **Add Board Report**. The record name is a hash; the list shows **Report Title**.

![Board Report form](../images/board-report-02-form.png)

| Field | Required | Notes |
|---|---|---|
| Report ID | Yes | Can be left empty. It is then set to `BR-<year>-Q<quarter>-<NN>`. |
| Report Title | Yes | |
| Reporting Period | Yes | Q1, Q2, Q3, Q4, Annual, Custom. |
| Report Type | Yes | Board Report (default), Executive Summary, Annual Report, Special Report. |
| Report Status | Yes | Draft (default), Under Review, Approved, Presented, Archived. |
| Executive Summary | Yes | |

The Board Report has no workflow; change **Report Status** yourself.

### 2. Fill the tabs

| Tab | Content |
|---|---|
| Summary | Key Highlights, Key Risks Identified, Key Recommendations; Overall Assurance Opinion (High Assurance, Moderate Assurance, Limited Assurance, Qualified Opinion, Adverse Opinion); Confidence Level (%); Next Period Focus Areas. |
| Performance | Audit Coverage Summary; read-only totals; Significant Improvements Noted; Budget vs Actual Performance; **Include Quarterly Metrics** and the Q1 to Q4 figures. |
| Findings & Impact | Key Findings Summary, Critical Findings Details, High Priority Issues, Emerging Risks, Progress on Prior Recommendations, New Initiatives & Projects, Resource Requirements; **Include Financial Impact**; Potential Savings Identified, Actual Savings Achieved, Cost of Non-Compliance (read-only); ROI on Audit Investments; Budget Variance Explanation; Forecast for Next Period. |
| Actions | **Include Board Action Items**; Immediate Actions Required, Strategic Decisions Needed, Follow-up Required; Board Meeting Date; Presentation Required; Additional Information. |
| Metadata & Attachments | Prepared, Reviewed and Approved By with their dates (read-only text), Distribution List, Attachments, Presentation Slides and related fields. |

### 3. Understand the calculated figures

On every save:

- When **Include Quarterly Metrics** is ticked, the Q1 to Q4 fields are recalculated for the current calendar year: engagements in the quarter (created in the quarter and Finalized or Issued), findings created in the quarter, the compliance score (Compliant Compliance Checks divided by all Compliance Checks created in the quarter, cancelled ones excluded, times 100; 0 when there are none), and budget utilisation.
- When **Include Financial Impact** is ticked: **Potential Savings Identified** is the sum of the Financial Impact of findings that have a Corrective Action Plan in Draft, Approved, In Progress or On Hold; **Actual Savings Achieved** is the same sum for plans that are Completed; **Cost of Non-Compliance** is the sum for findings in the category Non-Compliance.
- **Prepared By** and its date are set when empty. When the status changes to **Approved**, the approval date and approver are filled.

Date checks: `Prepared Date cannot be after Review Date`, `Review Date cannot be after Approval Date`, `Approval Date cannot be after Board Meeting Date`.

**Notes.** The budget utilisation figure for each quarter is a fixed 85.0. The totals under the Performance tab (total engagements completed, total high-risk findings, total critical findings, total open recommendations, compliance score, material weaknesses identified) are read-only; they print and are returned by `get_board_report_summary` as stored, and an integration can fill them. When you set the status to **Presented** with a Board Meeting Date and a Distribution List, the system shows `Board report has been marked as presented. Notifications sent to distribution list.` as an information message; send the report to the distribution list with the standard **Email** action. `generate_board_presentation` shows `Board presentation generation initiated. Please check the presentation slides attachment.`; attach the slides to **Presentation Slides** yourself. Neither has a button. The method `create_quarterly_board_report(quarter, year)` returns an unsaved draft titled `Board Report - Q<n> <year>`, or stops with `Board report for Q<n> <year> already exists`; `get_quarterly_trends` returns the Q1 to Q4 series.

### 4. Print

Open the report, **Menu** > **Print**, and choose **Board Report Standard**. It prints the header "INTERNAL AUDIT BOARD REPORT" with title, period, status, board meeting date, assurance opinion and confidence level; the Executive Summary, Key Highlights and Key Risks Identified; the Audit Activity Summary table; Quarterly Performance Metrics (only quarters with data); Key Findings and Issues; Corrective Action Plan Status; Financial Impact and ROI; Forward Look; Board Action Items; Report Signatories; and the footer `<report id> - Audit Committee Confidential`.

## Part 4: Use the Management Dashboard

Open **Internal Audit** > **Reports** > **Management Dashboard** > **Add Management Dashboard**. The record name is a hash and the title is **Dashboard Title**.

![Management Dashboard form](../images/management-dashboard-02-form.png)

| Field | Required | Notes |
|---|---|---|
| Dashboard ID | Yes | Filled with `MD-<year>-<NNNN>` when empty. |
| Dashboard Title | Yes | |
| Dashboard Type | Yes | Management Overview, Compliance Dashboard, Risk Dashboard, Operational Dashboard, Executive Summary. |
| Time Period | Yes | Current Month (default), Last Month, Current Quarter, Last Quarter, Current Year, Last Year, Custom Range, All Time. With Custom Range fill **Start Date** and **End Date**. |
| Enable KPI Section, Enable Compliance Section | No | Both default on. |

On every save with **Enable KPI Section** ticked, the system fills the read-only KPI fields for the period and sets **Last Updated**:

- engagements: Total Engagements, Completed Engagements (Finalized or Issued), In Progress Engagements (Fieldwork, Reporting, Management Review or Quality Review) and Overdue Engagements;
- findings (of the engagements in the period, by **Risk Rating**): Total Findings, Critical Findings, High Findings, Medium Findings, Low Findings;
- compliance, when **Enable Compliance Section** is also ticked: Overall Compliance Score, Compliant Items, Non-Compliant Items, Pending Reviews (draft Compliance Checks);
- actions (Corrective Action Plans created in the period): Overdue Actions, Completed Actions, In Progress Actions.

Only one default dashboard is allowed per type: `A default dashboard already exists for <type>. Please uncheck 'Is Default Dashboard' for the existing dashboard first.`

**Notes.** KPIs refresh when the dashboard is saved, or through the method `mkaguzi.reporting.doctype.management_dashboard.management_dashboard.refresh_dashboard` (returns `Dashboard refreshed successfully`). The dashboard form has no button and shows no charts. **Auto Refresh**, **Refresh Interval**, the filter checkboxes and **Custom Filters**, **Allowed Roles**, **Allowed Users**, **Public Access**, **Password Protected** and **Enable Audit Trail** are reference settings that no process depends on; access is controlled by the DocType permissions in the Prerequisites table. The chart settings are returned by `get_dashboard_data` for an integration: charts 1 to 4 map to the data sources Engagement Status, Findings by Risk, Compliance Status and Actions Status in that order, and a source in another slot returns no chart. The method `create_default_dashboards` creates a `Default <type>` dashboard for each type that has none and shows `Created default dashboard: <title>`; it has no button.

## Part 5: Define reports in the Advanced Reporting Engine

The Advanced Reporting Engine stores a report definition (data sources, filters, aggregation, output and delivery) that runs without a screen. It is not in the Internal Audit sidebar; search for **Advanced Reporting Engine** in the search bar.

### 1. Create a definition

| Field | Required | Notes |
|---|---|---|
| Report ID | Yes | Type a unique ID; it becomes the record name. Saving a new record without it stops with `Report ID is required`. The `ARE-<type>-<random>` ID that the validation step would generate is not reached on a new record. |
| Report Name | Yes | |
| Report Type | Yes | Compliance Report, Audit Report, Risk Report, Performance Report, Executive Summary, Custom Report, Dashboard Export. |
| Status | No | Draft (default), Active, Inactive, Archived. |
| Is Scheduled | No | See below. |
| Data Sources | No | JSON object keyed by a name you choose. |
| Filters, Aggregation, Export Configuration, Schedule Configuration | No | JSON. |
| Recipients | No | Table: Recipient (User), Recipient Name, Email, Send Report. |
| Delivery Method | No | Email (default), File System, FTP, API, Print. |

Every JSON field is checked on save. A field that is not valid JSON stops the save with `<Field Name> must be valid JSON`, for example `Data Sources must be valid JSON`.

Data source format:

- `{"type": "doctype", "doctype": "<DocType>", "fields": [...], "conditions": {...}}` reads rows with `frappe.get_all`, newest first (`doctype` is the default type);
- `{"type": "sql", "query": "...", "params": {...}}` runs a query in which `{start_date}` and `{end_date}` are replaced;
- any other `type` returns an empty list.

Filters: the configured Filters are merged with filters passed at run time. When no `date_range` is given, the last 30 days of `creation` is used. The keys `status`, `priority`, `severity` and `category` are applied; other keys are ignored. Aggregation is keyed by source name with `group_by` and `aggregations`.

### 2. Run it

There is no Run button. Use the method `mkaguzi.reporting.doctype.advanced_reporting_engine.advanced_reporting_engine.execute_report_on_demand` with `report_id`, optional `filters` and `output_format`:

- `json` (default), `csv` (one block per source headed `Source: <name>`) or `excel` (one sheet per source, sheet names cut to 31 characters);
- the response is the data, or `{"error": ...}` on failure; errors are returned, not raised.

Each run updates **Execution Count**, **Last Run**, **Average Runtime** and **Performance Metrics**, and keeps the latest 100 entries in **Execution History**.

Saving a definition with **Status** Active and **Is Scheduled** ticked queues one run immediately (the `default` queue when `schedule_config` has `"frequency": "hourly"`, the `long` queue for `daily` or `weekly`, and `daily` when no frequency is set). The app registers no recurring job for these reports, and **Next Run** is not set.

### 3. Delivery

| Delivery Method | What a run does |
|---|---|
| Email | Sends the output as an attachment (`<name>.json`, `.csv` or `.txt`), subject `Report: <report name>`, to every email in the Recipients table; **Send Report** is not read. |
| File System | Writes a file under `/tmp` only; any other location is refused with `Invalid export file path: outside permitted directory`, which is logged and not shown. |
| API | Posts the JSON to the address in the Export Configuration key `api_url`. |
| FTP | Uploads `<name>.json`. |
| Print | Delivers nothing. |

> **Unverified:** the delivery step compares the Delivery Method with lower-case words (`email`, `file_system`, `ftp`, `api`) while the field's options are capitalised (`Email`, `File System`, `FTP`, `API`). Test a scheduled run on your site to confirm that anything is delivered.

**Notes.** The fields Query Configuration, Visualization Configuration, Permissions Configuration, Alerts Configuration, Performance Configuration, Template Configuration, Custom Logic (Python), Report Columns, Report Category, Is Template and Attachments are reference information; they do not change a run, and the Custom Logic text is kept for your own records. The method `create_standard_reports` creates the definitions Compliance Overview Report, Risk Assessment Report and Audit Findings Report; it has no button.

## How to verify it worked

1. Create an Audit Report for an engagement that has at least one Critical or High finding, and save. **Key Findings Summary** contains a row per Critical or High finding and **Detailed Findings** a row per Critical, High or Medium finding.
2. Change the rating of one finding, then use **Actions** > **Refresh Findings**. The table reflects the change.
3. Apply **Submit for Review**, **Finalize** and **Issue** (using users who did not create the report, with the Auditor, Audit Manager and Audit Manager roles). **Version Number** reads 1.3, **Revision History** has three rows, the engagement status is Issued, and the people in Prepared By, Reviewed By and Approved By have an email in the Email Queue.
4. Print the report with **Audit Report Standard**: the findings with **Include in Report** ticked appear.
5. Save a Board Report with **Include Quarterly Metrics** ticked: the Q1 to Q4 fields are filled for the current year, and the budget utilisation of each quarter is 85.
6. Save a Management Dashboard: **Last Updated** shows the time of the save and **Total Engagements** matches the engagements in the period.

## Common errors

| Message | Where | Cause and fix |
|---|---|---|
| `Preparation Date cannot be after Report Date` / `Review Date cannot be after Report Date` / `Approval Date cannot be after Report Date` | Audit Report | A sign-off date is later than the Report Date. Correct the dates. |
| `Report has no linked engagement to pull findings from` | Audit Report, Refresh Findings | The report has no Audit Engagement. Set one and save. |
| `Audit report already exists for this engagement` | Audit Report | Returned by the helper method `create_audit_report` when a report exists for the engagement. |
| `Prepared Date cannot be after Review Date` / `Review Date cannot be after Approval Date` / `Approval Date cannot be after Board Meeting Date` | Board Report | Correct the dates. |
| `Board report for Q<n> <year> already exists` | Board Report | Returned by the helper method `create_quarterly_board_report`. |
| `A default template already exists for <type>. Please uncheck 'Is Default Template' for the existing template first.` | Report Template | Untick the flag on the other template, or save without ticking it. |
| `A default dashboard already exists for <type>. Please uncheck 'Is Default Dashboard' for the existing dashboard first.` | Management Dashboard | Untick the flag on the other dashboard. |
| `<Field Name> must be valid JSON` | Advanced Reporting Engine | Fix the JSON in that field. |
| No workflow action is shown on an Audit Report | Audit Report | Your role does not hold the transition for the current state, or you created the report (self approval is off). |

## Related pages

- [Findings and corrective actions](findings-and-corrective-actions.md)
- [Follow-up and closure](follow-up-and-closure.md)
- [Engagement lifecycle](engagement-lifecycle.md)
- [Committee, quality and external audit](committee-quality-and-external-audit.md)
- [Web forms and print formats](../administration/web-forms-and-print-formats.md)
- [Notifications and emails](../administration/notifications-and-emails.md)
- [Audit Report](../reference/audit-report.md), [Board Report](../reference/board-report.md), [Report Template](../reference/report-template.md), [Management Dashboard](../reference/management-dashboard.md), [Advanced Reporting Engine](../reference/advanced-reporting-engine.md)
