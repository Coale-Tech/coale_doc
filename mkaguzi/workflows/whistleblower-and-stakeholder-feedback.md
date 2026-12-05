---
title: Whistleblower and stakeholder feedback
order: 30
---

This page covers the three records through which people outside the audit team tell Internal Audit what they see: the [Whistleblower Report](../reference/whistleblower-report.md), submitted through the public **Report a Concern** web form and then triaged and investigated by the audit team; the [Stakeholder Survey](../reference/stakeholder-survey.md), submitted through the **Stakeholder Survey** web form to rate an audit engagement; and the [Environmental Audit](../reference/environmental-audit.md), a desk record for environmental and ESG reviews.

## Goal

By the end of this procedure you have:

- a published form at `/report-concern` that anyone can use, anonymously if they choose, and a controlled desk process to triage, investigate and close each report;
- an understanding of exactly what the system does to protect the reporter's identity and what it leaves to role permissions;
- a published form at `/stakeholder-survey` and a review routine for the survey results;
- an Environmental Audit record with its ESG score and status filled in.

## Prerequisites

| Task | Roles that can do it |
|---|---|
| Open, triage and investigate a Whistleblower Report | Chief Audit Executive and System Manager (full access, including delete, export and share); Audit Manager (create, read, edit, print, email, report; no delete, export or share); Compliance Officer (read and edit) |
| Read a Whistleblower Report | Quality Reviewer |
| Create, edit and delete a Stakeholder Survey | Chief Audit Executive, Audit Manager, System Manager |
| Edit a Stakeholder Survey | Quality Reviewer |
| Read a Stakeholder Survey | Auditor |
| Create and edit an Environmental Audit | Chief Audit Executive, System Manager (also delete); Audit Manager, Auditor |
| Edit an Environmental Audit | Quality Reviewer |
| Read an Environmental Audit | Audit Reviewer, Audit Committee Member |

- No other role has any permission on Whistleblower Report. That includes Auditor, Audit Reviewer and Audit Committee Member. Access to a report is controlled only by these role permissions. See [Roles and permissions](../getting-started/roles-and-permissions.md).
- The two web forms are published on installation and need no login. See [Web forms and print formats](../administration/web-forms-and-print-formats.md) to unpublish or change them.
- For the survey form, at least one [Audit Engagement](../reference/audit-engagement.md) exists.

None of these DocTypes has a Frappe workflow. **Triage Status**, **Outcome** and **Status** are plain selects that you change by hand; the system does not enforce an order between values.

## Where to find the records

Open the **Internal Audit** workspace. **Whistleblower Report** is in the sidebar group **Findings**, **Stakeholder Survey** is in **Plan**, and **Environmental Audit** is in **Execute**.

![Internal Audit sidebar, Findings group, with Whistleblower Report](../images/workspaces-and-navigation-04-findings-and-cap.png)

![Internal Audit sidebar, Plan group, with Stakeholder Survey](../images/workspaces-and-navigation-02-audit-planning.png)

## Part 1: Whistleblower reports

### 1. Receive a report through the web form

Share the address `https://<your site>/report-concern`. The form is titled **Report a Concern**. Visitors do not sign in. The introduction says reports go to Internal Audit and are handled confidentially, and that anonymous submission is allowed.

| Field on the form | Required | Notes |
|---|---|---|
| Report Title | Yes | |
| Concern Category | Yes | Fraud, Financial Misconduct, Theft / Asset Misappropriation, Bribery / Corruption, Conflict of Interest, Discrimination / Harassment, Safety / Health, Environmental, Regulatory Violation, Data Privacy Breach, IT Security, Accounting Irregularity, Policy Violation, Other Ethics Concern. |
| Submit Anonymously | No | Ticked by default. |
| Your Name, Your Email | No | Shown only when **Submit Anonymously** is cleared. |
| Your Role | No | Employee (default), Contractor, Customer, Vendor / Supplier, Former Employee, Third Party, Unknown. |
| Concern Description | Yes | Rich text. |
| Location of Concern | No | |
| Evidence Available | No | |
| Evidence Description | No | Shown when **Evidence Available** is ticked. |

The button reads **Submit Report**. The form accepts any number of submissions, does not let the visitor edit or delete a submission, has no comments and does not accept file attachments. After a successful submission the visitor sees `Your report has been received. The audit team will review confidentially. If you provided contact info, you may be contacted for follow-up.` and is sent to the home page `/`. The message gives no report number.

The web form is configured as anonymous, so the record is saved as the **Guest** user, not as a signed-in user. Fields that are not on the form take these values:

| Field | Value |
|---|---|
| Severity Classification | Medium |
| Received Via | Web Form |
| Received Date | Today |
| Triage Status | Unreviewed |
| Outcome | Pending |
| Confidentiality Level | Elevated |
| Anonymous Report | Ticked, unless the visitor cleared **Submit Anonymously** |
| Reporter Consents to Follow-up | Not ticked |

Reports can also be entered by an audit user from the desk: open **Findings** > **Whistleblower Report** > **Add Whistleblower Report** and choose **Received Via** (Web Form, Email, Hotline, In Person, Letter, Third Party) to record how the concern reached you. The **Intake** tab of the desk form also has fields the web form does not offer: **Reporter Consents to Follow-up**, **Persons Involved**, **Period of Concern Start**, **Period of Concern End** and **Estimated Financial Impact**.

**Notes.** Someone on the audit team opens the **Whistleblower Report** list regularly, filtered to **Triage Status** Unreviewed, to see new reports.

### 2. Understand confidentiality

What the system does:

- **Anonymous reports hold no reporter identity.** On every save, if **Anonymous Report** is ticked, **Reporter Name** and **Reporter Email** are cleared. A desk user cannot store them on an anonymous report. Both fields are hidden on the desk form while **Anonymous Report** is ticked.
- **The record name carries no information.** Names come from the series `WB-.YYYY.-.######`.
- **The submission is saved as Guest**, so the web form does not tie it to a login.
- **Changes are tracked.** Track Changes is on, so each edit is versioned.
- **Who can open a report** is decided by the role table above and nothing else.

What the system stores but does not enforce:

- **Confidentiality Level** (Standard, Elevated, Maximum (CAE Only); default Elevated), **Retention Until Date**, **Audit Committee Notified**, **External Authorities Notified** and **Legal Review Completed**, on the **Confidentiality** tab, are records you maintain. Choosing Maximum (CAE Only) does not hide the report from the Audit Manager or Compliance Officer roles. To restrict a report you must change the role permissions or user permissions for the DocType.
- Comments added by the system (step 5) are visible to everyone who can open the report.
- If a visitor clears **Submit Anonymously** and gives a name and email, the report stores them and everyone with access to the report can read them. The name and email are cleared only when you tick **Anonymous Report** and save.

### 3. Triage

Open the report. On the **Triage** tab choose **Triage Status**: Unreviewed (default), Under Triage, Investigation Required, No Action Required, Referred to External, Duplicate. Fill **Triaged By**, **Triage Date** and **Triage Notes** by hand; nothing sets them for you. Adjust **Severity Classification** (Critical, High, Medium, Low, Informational) on the header section.

### 4. Investigate

On the **Investigation** tab set **Investigation Assigned To** and **Investigation Start Date**. In **Investigation Log** add one row per activity:

| Column | Required | Notes |
|---|---|---|
| Log Date | Yes | Default today. |
| Logged By | No | Default you. |
| Activity Type | Yes | Interview, Document Review, Evidence Collection, Analysis, External Consultation, Legal Consultation, Decision, Communication, Other. |
| Activity Description | Yes | |
| Outcome or Observation | No | |
| Confidential | No | Ticked by default. |

**Linked Engagement** and **Linked Audit Finding** are links to an Audit Engagement and an [Audit Finding](../reference/audit-finding.md).

### 5. Record the outcome

On the **Outcome** tab choose **Outcome**: Pending (default), Substantiated, Partially Substantiated, Unsubstantiated, Unable to Determine, Referred Out. Record **Actions Taken**, and tick **Reporter Feedback Provided** with **Reporter Feedback Date** when you have answered the reporter.

Automatic behaviour on save:

- When **Outcome** is anything other than Pending and **Closure Date** is empty, **Closure Date** is set to today and **Closed By** to you.
- When **Linked Audit Finding** is set and **Outcome** is still Pending, **Outcome** becomes **Substantiated**.
- Each time **Triage Status** or **Outcome** changes (and on the first save) a comment is added to the report: `Status change: triage=<Triage Status>, outcome=<Outcome>`. The comment list therefore shows the status history.

### 6. Raise an audit finding

For a report whose Outcome is Substantiated or Partially Substantiated, the method `mkaguzi.audit.doctype.whistleblower_report.whistleblower_report.create_finding_from_report` creates an Audit Finding. It needs write permission on Whistleblower Report and create permission on Audit Finding, and takes `report_name` and optionally `engagement_reference` (default: the report's Linked Engagement). The finding has:

- title `Whistleblower Investigation — <report title>`;
- category **Fraud Indicator** when the concern category is Fraud, Theft / Asset Misappropriation or Bribery / Corruption, otherwise **Non-Compliance**;
- severity copied from the report (Informational becomes Low; an unrecognised value becomes Medium);
- status Open, **Condition** set to the concern description and **Financial Impact** set to the estimated financial impact.

The method does not copy the reporter's name, email or the persons involved, and it stores the new finding's name in **Linked Audit Finding**. If the report already has a linked finding, the method returns that finding and creates nothing. For any other outcome it fails with `Cannot create a finding for a report that is not substantiated.`

**Notes.** The method has no button on the form; see [API reference](../developer/api-reference.md). You can also create the finding yourself from the Audit Finding list and enter its name in **Linked Audit Finding**; that field then moves a Pending outcome to Substantiated as described above. See [Findings and corrective actions](findings-and-corrective-actions.md) for what happens to the finding.

## Part 2: Stakeholder surveys

### 7. Collect responses through the web form

Share `https://<your site>/stakeholder-survey`. The form is titled **Stakeholder Survey — Audit Quality Feedback**, needs no login and mentions IIA Standard 1300.

| Field on the form | Required | Notes |
|---|---|---|
| Survey Title | Yes | |
| Audit Engagement | Yes | Link. Every engagement can be chosen, including by guests. |
| Your Role | No | Process Owner, Department Head, C-Suite Executive, Audit Committee, External Auditor, Other. |
| Submission Date | Yes | Default today. |
| Submit Anonymously | No | Default off. |
| Overall Satisfaction | Yes | Five-star rating. |
| I would recommend this audit team to others | No | Strongly Agree, Agree, Neutral, Disagree, Strongly Disagree. |
| What Worked Well, Areas for Improvement, Other Comments | No | |

The button reads **Submit Survey**. After a submission the visitor sees `Thank you for your feedback. Your survey has been submitted successfully and will be reviewed by the Quality Assurance team.` and is sent to `/`. The form allows many submissions and no edits or deletions.

The web form has no field for **Respondent Name** and no question-level ratings. A web submission therefore has an empty **Responses** table and **Average Score** 0, and the Overall Satisfaction is the main figure.

### 8. Review the surveys on the desk

Open **Plan** > **Stakeholder Survey**. Each record has **Ratings**, **Feedback** and **Internal Use** tabs.

- A desk user can add rows to **Responses** on the **Ratings** tab: **Question Code**, **Question**, **Dimension** (Communication, Professionalism, Value, Timeliness, Clarity, Independence, Follow-up, Overall Quality), **Rating** (1 to 5 stars, required) and **Comment**. **Average Score** is the mean of the row ratings, rounded to two decimals.
- A desk user can also fill **Auditee Department** and **Respondent Name** (cleared on save when **Anonymous** is ticked).
- On the **Internal Use** tab set **Status** (New default, Under Review, Responded, Closed), **Reviewed By** and **Review Notes**. **Escalated** marks surveys for the Chief Audit Executive; the system ticks it automatically (see Notes) and never clears it.

The `get_survey_summary` method returns the number of surveys, the mean overall satisfaction, the mean average score and the number escalated, for one engagement or all engagements; see [API reference](../developer/api-reference.md).

**Notes.** Check the list for surveys with Status New, and tell the Chief Audit Executive yourself about escalated ones. The **Escalated** tick compares the stored rating with the number 2. Frappe stores a star rating as a fraction of the maximum (4 stars out of 5 is stored as 0.8), so **Escalated** is ticked whenever a rating is present; read the star values themselves to find unhappy respondents. The same fraction scale applies to **Average Score** and to the means returned by `get_survey_summary`.

> **Unverified:** the paragraph above was derived from the controller code and Frappe's rating field behaviour, not from a submission on a running site.

## Part 3: Environmental and ESG audits

### 9. Create the audit

Open **Execute** > **Environmental Audit** > **Add Environmental Audit**.

| Field | Required | Notes |
|---|---|---|
| Series | Yes | `IIA-ENV-.YYYY.-.####`. |
| Audit ID | No | Read-only. Filled as `ENV-<year>-<number>`: the year of **Start Date** (or today), and the number of audits already starting that year plus one. |
| Audit Title | Yes | |
| Audit Type | Yes | Environmental Compliance, ESG Assessment, Sustainability Review, Carbon Footprint Audit, Biodiversity Impact, Supply Chain Sustainability. |
| Status | Yes | Planned (default), In Progress, Completed, On Hold, Cancelled. |
| Priority | No | Low, Medium (default), High, Critical. |

On the **Audit Details** tab fill **Audit Engagement**, **Assigned To**, **Start Date**, **End Date**, **ESG Framework** (GRI, SASB, TCFD, CDP, UN SDGs, ISO 14001, Custom, None), **Carbon Footprint Scope** (Scope 1, Scope 2, Scope 3, Full Assessment), **Environmental Category** and **Sustainability Standards**. The **Scope & Compliance** tab holds **Environmental Scope**, **Compliance Requirements** and **Regulatory Framework**. The **Environmental Metrics** tab holds **Carbon Emissions (tCO2e)**, **Energy Consumption (kWh)**, **Water Usage (cubic meters)**, **Waste Generation (kg)** and **Biodiversity Impact Assessment**.

### 10. Rate and close

On the **Assessment Results** tab:

- **Sustainability Rating** sets **ESG Score** on save: Excellent 90, Good 75, Satisfactory 60, Needs Improvement 40, Poor 20. With no rating, the score you enter stays.
- **Compliance Status** is filled on save only when it is empty: 90 or more Fully Compliant, 70 to 89 Mostly Compliant, 50 to 69 Partially Compliant, 30 to 49 Non-Compliant, below 30 Not Assessed.
- **Improvement vs Baseline (%)** is **Actual Reduction (%)** divided by **Target Reduction (%)** times 100, or the actual reduction when no target is set.
- **Environmental Risk Level** (Low, Medium, High, Critical) is entered by hand.

On the **Findings & Recommendations** tab write **ESG Recommendations** and **Corrective Actions**. The **Follow-up** tab has **Target Completion Date**, **Actual Completion Date**, **Follow-up Required** (ticked by default), **Next Audit Date**, **Audit Report**, **Supporting Documents** and **Notes**.

Automatic status: on or after **Start Date**, a Planned audit moves to **In Progress** when you save it. Setting **Status** to **Completed** fills **Actual Completion Date** with today when it is empty.

Messages: `End Date cannot be before Start Date` blocks the save; `Audit completed after target date` appears when **Actual Completion Date** is later than **Target Completion Date**.

The `get_esg_summary` and `get_carbon_footprint_summary` methods return yearly totals for dashboards; see [API reference](../developer/api-reference.md).

## Background behaviour

- No scheduled job reads or writes any of these records. See [Scheduled jobs](../administration/scheduled-jobs.md).
- No notification or email is sent for a new whistleblower report, a new survey or an escalated survey. See [Notifications and emails](../administration/notifications-and-emails.md).
- The only comments the system writes on a whistleblower report are the status-change comments in step 5.

## How to verify

1. Open `/report-concern` in a private browser window, submit a report with **Submit Anonymously** ticked, and note the confirmation text.
2. Open **Whistleblower Report** as the Chief Audit Executive. The new report shows **Triage Status** Unreviewed, **Outcome** Pending, **Received Via** Web Form, **Confidentiality Level** Elevated and a name from the `WB-` series. **Reporter Name** and **Reporter Email** are hidden.
3. Set **Triage Status** to Under Triage and save. The comment list shows `Status change: triage=Under Triage, outcome=Pending`.
4. Set **Outcome** to Unsubstantiated and save. **Closure Date** and **Closed By** fill in.
5. Open `/stakeholder-survey`, submit a survey for an engagement, then find it under **Stakeholder Survey** with **Status** New and an empty **Responses** table.
6. Create an Environmental Audit with **Sustainability Rating** Good and save. **ESG Score** shows 75 and **Compliance Status** shows Mostly Compliant.

## Common errors

| Message or symptom | Cause and fix |
|---|---|
| `Cannot create a finding for a report that is not substantiated.` | The Outcome is not Substantiated or Partially Substantiated. Set the outcome first. |
| A user cannot see Whistleblower Report in the sidebar | The role has no permission on the DocType. Only the roles in the prerequisites table do. |
| `End Date cannot be before Start Date` | Correct the dates on the Environmental Audit. |
| Reporter name and email disappear after saving | **Anonymous Report** is ticked. Clear it before you enter contact details. |

## Related pages

- [Whistleblower Report](../reference/whistleblower-report.md), [Stakeholder Survey](../reference/stakeholder-survey.md), [Environmental Audit](../reference/environmental-audit.md)
- [Findings and corrective actions](findings-and-corrective-actions.md)
- [Committee, quality and external audit](committee-quality-and-external-audit.md)
- [Compliance management](compliance-management.md)
- [Web forms and print formats](../administration/web-forms-and-print-formats.md)
