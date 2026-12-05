---
title: CAP Aging Report
order: 30
---

The CAP Aging Report lists [Corrective Action Plan](../reference/corrective-action-plan.md) records with the number of days each one is past its target completion date and the aging bucket that number falls in. Audit Managers, the Chief Audit Executive and internal auditors use it to see which corrective actions are late and how late, with the most overdue plans first.

![CAP Aging Report listing corrective action plans with days overdue and aging bucket](../images/cap-aging-report-01-report.png)

## Who can run it

- Roles on the report: Audit Manager, Chief Audit Executive and Internal Auditor.
- Reference DocType: [Corrective Action Plan](../reference/corrective-action-plan.md). Like every Frappe report it also requires the Report permission on the reference DocType. In the shipped permissions Audit Manager and Chief Audit Executive have it (as do Auditor, Audit Reviewer, Audit Committee Member, Management and System Manager, who are not on the report roles). Internal Auditor has no permission on Corrective Action Plan, so a user who holds only that role needs the permission added in **Role Permissions Manager**.
- The `Internal Auditor` role is not one of the roles the installer creates. Create it on your site if you want it to apply (see [Roles and permissions](../getting-started/roles-and-permissions.md)).
- Report type: Script Report (Findings module). Open it from the **Reports & Masters** section of the **Internal Audit** workspace, from the awesomebar, or at `/desk/query-report/CAP Aging Report`.

## Filters

| Label | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| Status | `status` | Select (blank, Draft, Approved, In Progress, On Hold, Completed, Cancelled) | blank | Shows only plans with that Status. Blank lists every status. |
| Target Date From | `from_date` | Date | blank | Shows plans whose Target Completion Date is on or after this date. |
| Target Date To | `to_date` | Date | blank | Shows plans whose Target Completion Date is on or before this date. |

When both dates are given the report uses the range between them. With only one date the range is open on the other side. With no filters every plan is listed.

## Columns

| Column | Fieldname | Source | Calculation |
|---|---|---|---|
| CAP ID | `name` | Corrective Action Plan name (link) | None. |
| Title | `title` | Corrective Action Plan | None. |
| Audit Finding | `audit_finding` | Corrective Action Plan (link to the [Audit Finding](../reference/audit-finding.md)) | None. |
| Status | `status` | Corrective Action Plan | None. Shown as a coloured label. |
| Priority | `priority` | Corrective Action Plan | None. |
| Completion % | `completion_percentage` | Corrective Action Plan | None; the stored percentage. |
| Target Date | `target_completion_date` | Corrective Action Plan | None. |
| Days Overdue | `days_overdue` | Calculated | Today minus Target Completion Date, never less than 0. It is 0 when the plan has no target date or its Status is Completed. |
| Aging Bucket | `aging_bucket` | Calculated | Derived from Days Overdue (see below). |
| Responsible | `responsible_person` | Corrective Action Plan (link to User) | None. |

## How the numbers are calculated

- Plans are read from Corrective Action Plan with the filters above. Document status is not filtered, so draft, submitted and cancelled documents all appear.
- Days Overdue is calculated each time the report runs, from today's date. It is counted for every Status except Completed, so a Cancelled or On Hold plan past its target date still shows days overdue.
- Aging Bucket: 0 days is `Current`; 1 to 30 days is `1-30 Days`; 31 to 60 is `31-60 Days`; 61 to 90 is `61-90 Days`; more than 90 is `90+ Days`.
- Rows are sorted by Days Overdue from highest to lowest. Rows with the same value keep their order by Target Completion Date (earliest first).
- Colours on screen: Days Overdue above 90 is dark red, above 30 orange and above 0 yellow. Aging Bucket labels are green for Current, yellow for 1-30, orange for 31-60 and red for 61-90 and 90+. Status labels are green for Completed, blue for In Progress and Approved, grey for Draft, orange for On Hold and red for Cancelled.
- The report has no total row, chart or summary.
- **Empty state:** when no plan matches the filters the report shows the standard Frappe empty-report view; the report adds no message of its own.

## Export, print and scheduling

- **Menu** > **Export** saves the rows as Excel or CSV. **Menu** > **Print** and **Menu** > **PDF** produce a printable copy of the table with the current filters.
- The report does not return a chart. The standard Frappe **Set Chart** option in the report **Menu** builds one from the columns you choose. The **CAP Status** dashboard chart on the **Findings and CAP** workspace shows plans by status; see [Number cards and charts](../administration/number-cards-and-charts.md).
- To send the report on a schedule, create an **Auto Email Report** for it (a standard Frappe feature, not specific to Mkaguzi).

## Related pages

- [Corrective Action Plan](../reference/corrective-action-plan.md)
- [Audit Finding](../reference/audit-finding.md)
- [Follow-up Tracker](../reference/follow-up-tracker.md)
- [Findings and corrective actions](../workflows/findings-and-corrective-actions.md)
- [Follow-up and closure](../workflows/follow-up-and-closure.md)
- [Open Findings by Severity](open-findings-by-severity.md)
