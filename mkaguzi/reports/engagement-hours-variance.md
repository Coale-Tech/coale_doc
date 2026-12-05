---
title: Engagement Hours Variance
order: 50
---

Engagement Hours Variance lists audit engagements with their budgeted hours, actual hours and the variance between them, worst overruns first. Audit Managers and the Chief Audit Executive use it to find engagements that are running over budget and to review estimating accuracy after engagements close.

![Engagement Hours Variance report showing budgeted hours, actual hours and variance per engagement](../images/engagement-hours-variance-01-report.png)

## Who can run it

- Roles on the report: Audit Manager, Chief Audit Executive and Internal Auditor.
- Reference DocType: [Audit Engagement](../reference/audit-engagement.md). Like every Frappe report it also requires the Report permission on the reference DocType. In the shipped permissions Audit Manager and Chief Audit Executive have it (as do Auditor, Quality Reviewer, Audit Reviewer, Audit Committee Member and System Manager, who are not on the report roles). Internal Auditor has no permission on Audit Engagement, so a user who holds only that role needs the permission added in **Role Permissions Manager**.
- The `Internal Auditor` role is not one of the roles the installer creates. Create it on your site if you want it to apply (see [Roles and permissions](../getting-started/roles-and-permissions.md)).
- Report type: Script Report (Audit module) with a filter script and a total row. Open it from the **Reports & Masters** section of the **Internal Audit** workspace, from the awesomebar, or at `/desk/query-report/Engagement Hours Variance`.

## Filters

| Label | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| Fiscal Year | `fiscal_year` | Data | Current calendar year (for example `2026`) | Keeps engagements whose Period Start begins with this text. Enter a four-digit year. Clear the field to list every year. |
| Status | `status` | Select (blank, Planning, Fieldwork, Reporting, Management Review, Quality Review, Finalized, Issued, On Hold, Cancelled) | blank | Keeps engagements with exactly that Status. |
| Lead Auditor | `lead_auditor` | Link to User | blank | Keeps engagements led by that user. |

**Notes.** Fiscal Year is matched against the calendar year of Period Start, not against a Fiscal Year record, so enter a single calendar year such as `2025`.

## Columns

| Column | Fieldname | Source | Calculation |
|---|---|---|---|
| Engagement ID | `name` | [Audit Engagement](../reference/audit-engagement.md) name | Link to the engagement. |
| Engagement Title | `engagement_title` | Audit Engagement | As stored. |
| Audit Type | `audit_type` | Audit Engagement | As stored. |
| Lead Auditor | `lead_auditor` | Audit Engagement | As stored. |
| Status | `status` | Audit Engagement | As stored. Shown as a coloured label. |
| Budgeted Hours | `budgeted_hours` | Audit Engagement | As stored. |
| Actual Hours | `actual_hours` | Audit Engagement | As stored. Maintained from [Audit Time Log](../reference/audit-time-log.md) entries. |
| Budget Variance | `budget_variance` | Audit Engagement | As stored: Actual Hours minus Budgeted Hours. |
| Variance % | `budget_variance_percent` | Audit Engagement (field **Budget Variance %**) | As stored: variance divided by Budgeted Hours x 100. |
| Period Start | `period_start` | Audit Engagement | As stored. |
| Period End | `period_end` | Audit Engagement | As stored. |

## How the numbers are calculated

- The report reads the engagement records directly with the filters above. It does not recalculate anything: Budget Variance and Variance % are the values saved on each engagement.
- The saved values are written in two places:
  - Whenever an Audit Time Log is added, or its hours or engagement change, the engagement's Actual Hours is set to the total of its time logs that are not cancelled. When Budgeted Hours is above zero, Budget Variance and Budget Variance % are updated at the same time.
  - When you save the engagement itself, the variance is recalculated only if both Budgeted Hours and Actual Hours have a value; otherwise Budget Variance and Budget Variance % are set to 0.
- Document status is not filtered, so draft, submitted and cancelled engagement documents are all listed.
- Rows are sorted by Variance % from highest to lowest.
- Colours on screen: Budget Variance above 0 is red and bold, below 0 is green. Variance % above 20 is red and bold, above 10 is orange, below 0 is green. Status labels: Issued and Finalized green; Fieldwork and Reporting blue; Planning grey; Management Review, Quality Review and On Hold orange; Cancelled red.
- The **Total** row is added by the Frappe report viewer. It adds up Budgeted Hours, Actual Hours and Budget Variance and shows the simple average of the Variance % column, not the variance of the summed hours.
- **Empty state:** when no engagement matches the filters, the report shows an empty table with no message.

## Export, print and scheduling

- **Menu** > **Export** saves the rows as Excel or CSV. **Menu** > **Print** and **Menu** > **PDF** produce a printable copy of the table with the current filters.
- The report does not return a chart. The **Engagement Completion** dashboard chart counts engagements by status (it is not placed on a workspace); see [Number cards and charts](../administration/number-cards-and-charts.md).
- To send the report on a schedule, create an **Auto Email Report** for it (a standard Frappe feature, not specific to Mkaguzi).

## Related pages

- [Audit Engagement](../reference/audit-engagement.md)
- [Audit Time Log](../reference/audit-time-log.md)
- [Engagement lifecycle](../workflows/engagement-lifecycle.md)
- [Time tracking and utilization](../workflows/time-tracking-and-utilization.md)
- [Auditor Utilization](auditor-utilization.md)
- [Plan vs Execution Variance](plan-vs-execution-variance.md)
