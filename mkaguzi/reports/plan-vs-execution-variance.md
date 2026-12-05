---
title: Plan vs Execution Variance
order: 80
---

Plan vs Execution Variance compares the audits listed in the [Annual Audit Plan](../reference/annual-audit-plan.md) with the engagements that were actually carried out. Each row is a planned audit with its matched engagement, a planned audit with no engagement yet, or an engagement that was never planned, together with schedule delay and hours variance. The Chief Audit Executive, Audit Managers and auditors use it to report plan delivery to the Audit Committee.

![Plan vs Execution Variance report comparing planned audits with engagements, showing status, day delay and hours variance](../images/plan-vs-execution-variance-01-report.png)

## Who can run it

- Roles on the report: Audit Manager, Chief Audit Executive and Auditor.
- Reference DocType: [Audit Engagement](../reference/audit-engagement.md). Like every Frappe report it also requires the Report permission on the reference DocType; all three report roles have it.
- Report type: Script Report (Audit module) with a filter script. The data comes from the whitelisted method `mkaguzi.api.plan_variance.get_variance_report`. Open the report from the **Reports & Masters** section of the **Internal Audit** workspace, from the awesomebar, or at `/desk/query-report/Plan vs Execution Variance`.

## Filters

| Label | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| Plan Year | `plan_year` | Int | Current year (set when the report opens) | Limits the planned audits to Annual Audit Plans whose Plan Year equals this value. If you clear it, planned audits of all years are used. |
| Status | `status` | Select (blank, Planned, In Progress, Executed, Unplanned, Cancelled, Delayed) | blank | Keeps only rows with that Status after the report is built. |

Plan Year narrows the planned audits only. Unplanned engagements are listed whatever the Plan Year.

## Columns

| Column | Fieldname | Source | Calculation |
|---|---|---|---|
| Status | `status` | Calculated | See the status rules below. Shown as a coloured label. |
| Audit Universe | `audit_universe` | Plan row, or the engagement when unplanned | Link to the [Audit Universe](../reference/audit-universe.md) entity. |
| Audit Type | `audit_type` | Plan row, or the engagement | The plan row's Audit Type; the engagement's when the plan row has none. |
| Priority | `priority` | Planned audit row of the Annual Audit Plan | Priority of the plan row; empty for unplanned engagements. |
| Planned Start | `planned_start_date` | Plan row | Planned Start Date. |
| Planned End | `planned_end_date` | Plan row | Planned End Date. |
| Planned Days | `planned_days` | Plan row | Planned Days. |
| Actual Start | `actual_start_date` | Engagement | The engagement's Period Start. |
| Actual Completion | `actual_completion_date` | Engagement | Actual Completion Date. |
| Budgeted Hours | `budgeted_hours` | Engagement | As stored. |
| Actual Hours | `actual_hours` | Engagement | As stored. |
| Hours Variance | `hours_variance` | Calculated | Actual Hours minus Budgeted Hours, for matched rows. Empty for planned-only and unplanned rows. |
| Day Delay | `day_delay` | Calculated | Actual Completion Date minus Planned End Date, in days. Calculated only when both dates exist. |
| Engagement | `engagement` | Engagement | Link to the matched [Audit Engagement](../reference/audit-engagement.md). |
| Engagement Status | `engagement_status` | Engagement | Status of the engagement. |
| Lead Auditor | `lead_auditor` | Engagement (plan row when planned-only) | Lead Auditor. |
| Annual Audit Plan | `annual_audit_plan` | Plan | The [Annual Audit Plan](../reference/annual-audit-plan.md) the planned audit belongs to. |

## How the numbers are calculated

- Planned audits are the rows of the **Planned Audits** table of the Annual Audit Plans for the chosen Plan Year (at most 500 rows). Engagements are all [Audit Engagement](../reference/audit-engagement.md) records (at most 1,000) regardless of year or document status.
- Each planned audit is matched to an engagement. The first choice is an engagement whose Planned Audit Reference equals the plan row; the second is the first engagement with the same Audit Universe. **Create Engagements** on an approved plan stores the plan name in Planned Audit Reference, so those engagements are matched through the Audit Universe. One engagement can be matched by more than one planned row that has the same Audit Universe.
- Status of a matched row comes from the engagement status:

  | Engagement status | Row Status |
  |---|---|
  | Issued, Finalized | Executed |
  | Planning, Fieldwork, Reporting, Management Review, Quality Review | In Progress |
  | Cancelled | Cancelled |
  | On Hold | Delayed |

- A planned audit with no matching engagement has Status Planned. An engagement that matches no planned audit appears as Unplanned.
- Rows are sorted by Status (alphabetically) and then by planned start date (actual start date for unplanned rows).
- Colours on screen: Status labels are green for Executed, blue for In Progress, grey for Planned, orange for Unplanned, red for Delayed and dark grey for Cancelled. Day Delay above 30 is bold red. Hours Variance above 0 is red and below 0 is green.
- The report has no total row.
- **Errors:** a Plan Year that is not a whole number is rejected with `plan_year must be a valid integer year, e.g. 2025`. If building the report fails for any other reason, the report shows `Failed to generate variance report: <reason>`.
- **Empty state:** when there are no plan rows and no engagements, the report shows an empty table with no message.

### Number cards that use the same data

| Card | Calculation |
|---|---|
| Plan Executed Rate | Rows with Status Executed divided by rows with Status Executed, Planned, In Progress, Cancelled or Delayed, as a percentage with one decimal (0 when there are none). |
| Unplanned Audits | Count of rows with Status Unplanned. |

See [Number cards and charts](../administration/number-cards-and-charts.md).

## Export, print and scheduling

- **Menu** > **Export** saves the rows as Excel or CSV. **Menu** > **Print** and **Menu** > **PDF** produce a printable copy of the table with the current filters.
- The report does not return a chart. The standard Frappe **Set Chart** option in the report **Menu** builds one from the columns you choose.
- To send the report on a schedule, create an **Auto Email Report** for it. Plan Year is set by the report when it opens in the browser, so set it explicitly in the Auto Email Report filters (a standard Frappe feature, not specific to Mkaguzi).

## Related pages

- [Annual Audit Plan](../reference/annual-audit-plan.md)
- [Audit Engagement](../reference/audit-engagement.md)
- [Audit Calendar](../reference/audit-calendar.md)
- [Annual audit plan and calendar](../workflows/annual-audit-plan-and-calendar.md)
- [Engagement lifecycle](../workflows/engagement-lifecycle.md)
- [Engagement Hours Variance](engagement-hours-variance.md)
