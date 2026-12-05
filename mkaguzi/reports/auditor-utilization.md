---
title: Auditor Utilization
order: 20
---

Auditor Utilization compares the hours each auditor logged in a period with a pro-rated annual target of 1,720 hours. It splits the hours into billable and non-billable and into the Planning, Fieldwork and Reporting phases. Audit Managers and the Chief Audit Executive use it to see who is over or under used and to balance assignments across engagements.

![Auditor Utilization report showing billable, non-billable and phase hours per auditor with utilization percentage](../images/auditor-utilization-01-report.png)

## Who can run it

- Roles on the report: Audit Manager and Chief Audit Executive. The Auditor role is not listed.
- Reference DocType: [Audit Time Log](../reference/audit-time-log.md). Like every Frappe report it also requires the Report permission on the reference DocType; System Manager, Chief Audit Executive and Audit Manager have it.
- Report type: Script Report (Audit module) with a filter script and a total row. Open it from the **Reports & Masters** section of the **Internal Audit** workspace, from the awesomebar, or at `/desk/query-report/Auditor Utilization`.
- The calculation is the whitelisted method `mkaguzi.api.auditor_utilization.get_utilization`. The method itself does not check roles; access to the report is controlled by the report roles above.

## Filters

| Label | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| From Date | `from_date` | Date (required) | 1 January of the current year | Start of the period. Time logs dated on or after it are counted. |
| To Date | `to_date` | Date (required) | Today | End of the period. Time logs dated on or before it are counted. |
| Auditor | `auditor` | Link to User | blank | Shows one auditor only. |
| Phase | `phase` | Select (blank, Planning, Fieldwork, Reporting, Review, Follow-up, Admin) | blank | Keeps only auditors who have more than 0 hours in the matching phase column. Planning, Fieldwork and Reporting filter on their own columns. |

**Notes.** The report has no column for Review, Follow-up or Admin, so choosing one of them leaves the rows unchanged.

## Columns

| Column | Fieldname | Source | Calculation |
|---|---|---|---|
| Auditor | `auditor` | [Audit Time Log](../reference/audit-time-log.md) Auditor (link to User) | One row per auditor with at least one log in the period. |
| Billable Hours | `billable_hours` | Hours | Sum of Hours of the auditor's logs in the period with **Billable** ticked. |
| Non-Billable Hours | `non_billable_hours` | Hours | Sum of Hours of logs with Billable not ticked. |
| Total Hours | `total_hours` | Hours | Billable plus non-billable hours. |
| Target Hours | `target_hours` | Fixed annual target | 1,720 x days in the period / 365, rounded to one decimal. |
| Utilization % | `utilization_percent` | Calculated | Billable Hours / period target x 100, rounded to two decimals. |
| Planning Hours | `planning_hours` | Phase = Planning | Sum of Hours logged in the Planning phase. |
| Fieldwork Hours | `fieldwork_hours` | Phase = Fieldwork | Sum of Hours logged in the Fieldwork phase. |
| Reporting Hours | `reporting_hours` | Phase = Reporting | Sum of Hours logged in the Reporting phase. |
| Engagements Worked | `engagements_worked` | Engagement Reference | Count of distinct engagements the auditor logged time against. Logs without an engagement are not counted. |

## How the numbers are calculated

- The report reads Audit Time Log entries whose Log Date is between From Date and To Date (inclusive) and groups them by auditor. The time logs are read without a document-status filter, so cancelled documents are included.
- The annual target is a fixed 1,720 hours. Days in the period is the number of calendar days from From Date to To Date, counting both days (at least 1).
- Utilization % uses billable hours only. Non-billable hours raise Total Hours but not Utilization %. It can exceed 100.
- Hours logged in the Review, Follow-up and Admin phases count in Total Hours (and in Billable or Non-Billable) but have no phase column of their own, so the three phase columns do not necessarily add up to Total Hours.
- Rows are sorted by Utilization % from highest to lowest. The Phase filter is applied after the rows are built.
- Colours on screen: Utilization % is green at 80 or above, amber at 60 or above and red below 60.
- The **Total** row is added by the Frappe report viewer. It adds up Billable, Non-Billable, Total, Target and phase hours and Engagements Worked, and shows the simple average of the Utilization % column. An engagement worked by two auditors counts once for each in that total.
- **Empty state:** when no time log falls in the period, or the filters match nothing, the report shows an empty table with no message.

### Number cards that use the same calculation

Three workspace number cards call the same function for the year to date (1 January to today):

| Card | Calculation |
|---|---|
| Avg Auditor Utilization | Average of Utilization % over all auditors, one decimal. |
| Total Audit Hours YTD | Sum of Total Hours over all auditors. |
| Billable Hours Rate | Billable hours divided by total hours as a percentage, one decimal. |

See [Number cards and charts](../administration/number-cards-and-charts.md).

## Export, print and scheduling

- **Menu** > **Export** saves the rows as Excel or CSV. **Menu** > **Print** and **Menu** > **PDF** produce a printable copy of the table with the current filters.
- The report does not return a chart. The standard Frappe **Set Chart** option in the report **Menu** builds one from the columns you choose.
- To send the report on a schedule, create an **Auto Email Report** for it (a standard Frappe feature, not specific to Mkaguzi).

## Related pages

- [Audit Time Log](../reference/audit-time-log.md)
- [Time tracking and utilization](../workflows/time-tracking-and-utilization.md)
- [Time Tracking Summary](time-tracking-summary.md)
- [Engagement Hours Variance](engagement-hours-variance.md)
