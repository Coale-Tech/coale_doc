---
title: Time Tracking Summary
order: 100
---

Time Tracking Summary lists the time entries auditors recorded, one row per [Audit Time Log](../reference/audit-time-log.md), for a date range, an engagement or an auditor, with a total of hours. Audit Managers use it to check timesheets before billing or review, and auditors use it to check their own entries.

![Time Tracking Summary report listing audit time log entries with phase, hours and billable flag and a total row](../images/time-tracking-summary-01-report.png)

## Who can run it

- Roles on the report: Audit Manager, Chief Audit Executive and Auditor.
- Reference DocType: [Audit Time Log](../reference/audit-time-log.md). Like every Frappe report it also requires the Report permission on the reference DocType. In the shipped permissions System Manager, Chief Audit Executive and Audit Manager have it. Auditor has Read on Audit Time Log (own entries only) but not Report, so an Auditor can run the report only after the Report permission on Audit Time Log is added for that role in **Role Permissions Manager**.

  > **Unverified:** the Auditor limit above comes from the DocType permissions and the standard Frappe report check; it was not tried with an Auditor login.

- Report type: Script Report (Audit module) with a filter script and a total row. Open it from the **Reports & Masters** section of the **Internal Audit** workspace, from the awesomebar, or at `/desk/query-report/Time Tracking Summary`.

## Filters

| Label | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| Engagement Reference | `engagement_reference` | Link to [Audit Engagement](../reference/audit-engagement.md) | blank | Shows only entries for that engagement. |
| From Date | `from_date` | Date | First day of the current month | Entries with a Log Date on or after this date. |
| To Date | `to_date` | Date | Last day of the current month | Entries with a Log Date on or before this date. |
| Auditor | `auditor` | Link to User | blank | Shows only that auditor's entries. |

With both dates the range between them (inclusive) is used. With only one date the range is open on the other side. With neither, all dates are listed.

## Columns

| Column | Fieldname | Source | Calculation |
|---|---|---|---|
| Log Date | `log_date` | Audit Time Log | As stored. |
| Auditor | `auditor` | Audit Time Log | Link to the User. |
| Engagement Reference | `engagement_reference` | Audit Time Log | Link to the [Audit Engagement](../reference/audit-engagement.md). |
| Phase | `phase` | Audit Time Log | As stored (Planning, Fieldwork, Reporting, Review, Follow-up or Admin). |
| Activity Description | `activity_description` | Audit Time Log | As stored. |
| Hours | `hours` | Audit Time Log | As stored, rounded to two decimals. The Total row sums them. |
| Billable | `billable` | Audit Time Log | Check box as stored. |

## How the numbers are calculated

- The report reads Audit Time Log records with the filters above. Cancelled documents (document status Cancelled) are excluded; draft and submitted documents are listed.
- Rows are sorted by Log Date from oldest to newest, then by Auditor.
- Nothing is calculated except rounding Hours to two decimals. The **Total** row is added by the Frappe report viewer and sums the Hours column.
- Because the default range is the current month, the first view shows this month only. Widen From Date to see earlier entries.
- **Empty state:** when no entry matches, the report shows an empty table with no message.

## Export, print and scheduling

- **Menu** > **Export** saves the rows as Excel or CSV. **Menu** > **Print** and **Menu** > **PDF** produce a printable copy of the table with the current filters, including the Total row.
- The report does not return a chart. The standard Frappe **Set Chart** option in the report **Menu** builds one from the columns you choose.
- To send the report on a schedule, create an **Auto Email Report** for it (a standard Frappe feature, not specific to Mkaguzi).

## Related pages

- [Audit Time Log](../reference/audit-time-log.md)
- [Audit Engagement](../reference/audit-engagement.md)
- [Time tracking and utilization](../workflows/time-tracking-and-utilization.md)
- [Auditor Utilization](auditor-utilization.md)
- [Engagement Hours Variance](engagement-hours-variance.md)
