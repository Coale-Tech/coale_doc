---
title: Time tracking and utilization
order: 70
---

Auditors record the hours they spend on each engagement in [Audit Time Log](../reference/audit-time-log.md) entries. The system adds those hours up on the [Audit Engagement](../reference/audit-engagement.md) and compares them with the budget. Each auditor's qualifications and training hours are kept in an [Auditor Competency Profile](../reference/auditor-competency-profile.md). Three reports use this data to show utilization and hours variance.

## Goal

- Record time against an engagement.
- See actual hours and variance against budget on the engagement.
- Keep competency profiles so expired certifications and training gaps are visible.
- Read the utilization and variance reports.

## Prerequisites

- An engagement with **Budgeted Hours** set on the **Execution** tab. See [Engagement lifecycle](engagement-lifecycle.md).
- Roles from [Roles and permissions](../getting-started/roles-and-permissions.md):

| Role | Audit Time Log | Auditor Competency Profile |
|---|---|---|
| System Manager, Chief Audit Executive | Read, write, create, delete | Read, write, create, delete |
| Audit Manager | Read, write, create, delete | Read, write, create |
| Auditor | Read, write, create | Read |
| Quality Reviewer | Read | No entry |

## Part 1: Log time

1. Type `Audit Time Log` in the search bar and open the list. Select **Add Audit Time Log**.

   ![Audit Time Log list](../images/audit-time-log-01-list.png)

2. Fill the fields:

| Field | Notes |
|---|---|
| **Engagement Reference** | Required. |
| **Auditor** | Required. Defaults to you. |
| **Log Date** | Required. Defaults to today. |
| **Phase** | Required: Planning, Fieldwork, Reporting, Review, Follow-up, Admin. |
| **Activity Description** | Required. |
| **Hours** | Required. Use decimals: 1.5 is 1 hour 30 minutes. Must be above 0 and no more than 24. |
| **Billable** | Ticked by default. Counts toward utilization. |
| **Working Paper Reference**, **Audit Finding Reference**, **Notes** | Optional links and comments. |

3. Save. The entry is named from the series `IIA-TL-.YYYY.-.######`.

![Audit Time Log form with 7.5 hours of Fieldwork on IIA-ENG-2026-00001](../images/audit-time-log-02-form.png)

| Message | Fix |
|---|---|
| `Hours must be greater than zero` | Enter a positive value. |
| `Hours cannot exceed 24 in a single log entry` | Split the time over several days. |
| `Engagement Reference is required` | Choose the engagement. |

### What the system does with a time log

After you insert a log, change its hours or engagement, or delete it, the engagement is updated:

- **Actual Hours** = the total of all logs for that engagement. It is written without changing the engagement's modified date.
- When **Budgeted Hours** is above 0, **Budget Variance** = total minus budget, and **Budget Variance %** = variance divided by budget times 100, both rounded to two decimals.
- If the update fails, the time log still saves. The failure is written to the Error Log as `audit_time_log rollup failed for engagement <name>`.

In the sandbox, 13.5 logged hours against 140 budgeted hours on IIA-ENG-2026-00001 give **Budget Variance** -126.50 and **Budget Variance %** -90.36.

**Notes**

- After you delete a log, the engagement total still includes the deleted hours until the next recalculation, which happens when another log of that engagement is added or changed.
- When you change **Engagement Reference** on an existing log, the new engagement is recalculated at once; the previous engagement is recalculated when another log on it changes.
- Enter **Budgeted Hours** above 0 to have the log update the variance fields.
- Time logs update the engagement-level **Actual Hours**; the **Actual Hours** column in the **Audit Team** rows is separate from the time logs.

The `get_engagement_time_summary` API method returns the time summary for one engagement. See [API reference](../developer/api-reference.md).

## Part 2: Keep Auditor Competency Profiles

1. Type `Auditor Competency Profile` in the search bar and select **Add Auditor Competency Profile**.

   ![Auditor Competency Profile list](../images/auditor-competency-profile-01-list.png)

2. On the **Details** tab set **Auditor** (required) and **Current Role** (required). **Full Name** is fetched. **Years of Experience** and **Audit Specialization** (Financial, Operational, IT, Compliance, Forensic, ESG, Integrated) are optional.

   ![Auditor Competency Profile for Brian Otieno, role Auditor, specialization Financial](../images/auditor-competency-profile-02-form.png)

3. On **Certifications & Skills**, add rows to **Certifications** and **Skills**.

| Table | Fields |
|---|---|
| Certifications | **Certification Name** (required), **Certification Code**, **Issuing Body**, **Issue Date** (required), **Expiry Date**, **Status** (Active, Expired, In Progress, Lapsed), **Notes** |
| Skills | **Skill Area**, **Proficiency Level** (a rating, required), **Years Using**, **Last Used Date**, **Evidence Notes** |

4. On **CPE & Performance**, add **CPE Entries** (continuing professional education): **Activity Date**, **Activity Title**, **Activity Type**, **CPE Hours** (all required), plus **Provider**, **Certificate Attached**, **Topic Category** and **Notes**. Set **CPE Target Hours** (default 40). **Last Evaluation Date** and **Evaluation Rating** are entered by hand.
5. On **Development**, record **Development Goals**, **Next Target Certification** and **Mentor**.
6. Save. The record is named from `IIA-ACP-.YYYY.-.####`.

### Figures calculated on each save

| Field | Rule |
|---|---|
| **Active Certifications Count** | Number of certification rows with **Status** `Active`. The expiry date is not considered. |
| **Average Skill Level** | Mean of the skill proficiency ratings, two decimals. |
| **CPE Hours (Current Year)** | Sum of CPE hours dated on or after 1 January, one decimal. |
| **CPE Compliance Status** | Against the target (40 when blank): `Compliant` at 100% or more, `Approaching Deficit` from 60%, `Deficit` below 60%. |
| **Engagements Led** | Engagements where the auditor is the **Lead Auditor**. |
| **Findings Raised** | Audit Findings owned or created by the auditor. |

The `get_cpe_summary` API method returns the number of auditors, how many are compliant, approaching or in deficit, and the profiles.

### Expired certification warning

When a plan resource row or an engagement team row names an auditor, the system looks up the auditor's profile and shows `{0} has expired certifications: {1}` if any certification has an **Expiry Date** before today, or **Status** `Expired` or `Lapsed`. The warning does not block the save. See [Annual audit plan and calendar](annual-audit-plan-and-calendar.md).

## Part 3: Utilization and variance reports

Open each report by typing its name in the search bar. See [Workspaces and navigation](../getting-started/workspaces-and-navigation.md) for the reports workspace.

### Auditor Utilization

[Auditor Utilization](../reports/auditor-utilization.md) shows billable hours against a period target for each auditor.

- The annual target is 1,720 hours. The period target is 1,720 x days in the period / 365.
- **Utilization %** = billable hours / period target x 100, two decimals. Only logs with **Billable** ticked count.
- Colours: green at 80% or more, amber at 60% or more, red below 60%.
- Roles: Audit Manager, Chief Audit Executive.

![Auditor Utilization report](../images/auditor-utilization-01-report.png)

### Engagement Hours Variance

[Engagement Hours Variance](../reports/engagement-hours-variance.md) lists the stored variance values of each engagement.

- Filters: **Fiscal Year** (matched on the engagement's **Period Start** year), **Status** and **Lead Auditor**.
- Rows are ordered by variance % from highest to lowest.
- Roles: Audit Manager, Chief Audit Executive and Internal Auditor. The app does not create the Internal Auditor role. Create it on your site if you need it.

![Engagement Hours Variance report](../images/engagement-hours-variance-01-report.png)

### Time Tracking Summary

[Time Tracking Summary](../reports/time-tracking-summary.md) lists one row per time log.

- Filters: **Engagement**, **From Date** and **To Date** (default: the current month) and **Auditor**.
- Roles: Audit Manager, Chief Audit Executive, Auditor.

![Time Tracking Summary report](../images/time-tracking-summary-01-report.png)

### Number cards

**Total Audit Hours YTD**, **Avg Auditor Utilization**, **Billable Hours Rate** and **Budget Variance Average** show these figures on the dashboards. See [Number cards and charts](../administration/number-cards-and-charts.md).

> **Unverified:** the **Budget Variance Average** card is set up as an average over Audit Engagement records with status Issued, but its card definition does not name the field to average. Check the value against the Engagement Hours Variance report.

## How to verify

1. Save a time log. Open the engagement: **Actual Hours** on the **Execution** tab equals the sum of its logs.
2. With **Budgeted Hours** above 0, **Budget Variance %** equals variance / budget x 100.
3. Save a competency profile with a CPE entry. **CPE Hours (Current Year)** and **CPE Compliance Status** update.
4. Open **Time Tracking Summary** with the engagement filter. Each log appears once.

## Common errors

| Message | Cause and fix |
|---|---|
| `Hours must be greater than zero` | **Hours** is 0 or negative. Enter a positive number. |
| `Hours cannot exceed 24 in a single log entry` | Split the entry by day. |
| Time Tracking Summary shows no rows | The default range is the current month. Change **From Date** and **To Date**. |
| Auditor Utilization shows low utilization | Only **Billable** logs count. Untick Billable only for non-chargeable time. |
| `{0} has expired certifications: {1}` | A warning. Update the certification **Expiry Date** or **Status** in the auditor's profile. |

## Related pages

- [Engagement lifecycle](engagement-lifecycle.md)
- [Annual audit plan and calendar](annual-audit-plan-and-calendar.md)
- [Audit programs and working papers](audit-programs-and-working-papers.md)
- [Auditor Utilization](../reports/auditor-utilization.md)
- [Engagement Hours Variance](../reports/engagement-hours-variance.md)
- [Time Tracking Summary](../reports/time-tracking-summary.md)
