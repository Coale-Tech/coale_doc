---
title: Risk Based Audit Candidates
order: 90
---

Risk Based Audit Candidates ranks active [Audit Universe](../reference/audit-universe.md) entities by a composite score that combines inherent risk, residual risk adjusted for control strength, recent anomaly alerts and the time since the last audit. The Chief Audit Executive, Audit Managers, Risk Managers and Auditors use it to decide which entities to put in the next [Annual Audit Plan](../reference/annual-audit-plan.md). A button on the report suggests entities that are not yet in the plan for a chosen fiscal year.

![Risk Based Audit Candidates report ranking audit universe entities by composite score and audit priority](../images/risk-based-audit-candidates-01-report.png)

## Who can run it

- Roles on the report: Chief Audit Executive, Audit Manager, Risk Manager and Auditor.
- Reference DocType: [Audit Universe](../reference/audit-universe.md). Like every Frappe report it also requires the Report permission on the reference DocType. In the shipped permissions Chief Audit Executive, Audit Manager and Auditor have it; Risk Manager has no permission on Audit Universe, so that role needs the permission added in **Role Permissions Manager** before it can run the report.
- Report type: Script Report (Risk module) with a filter script. The calculation is the whitelisted method `mkaguzi.api.risk.get_audit_candidates`. Open the report from the **Reports & Masters** section of the **Internal Audit** workspace, from the awesomebar, or at `/desk/query-report/Risk Based Audit Candidates`.
- The **Suggest Annual Plan Items** button is shown only to users with the Audit Manager or Chief Audit Executive role.

## Filters

| Label | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| Minimum Composite Score | `min_score` | Float | 2.0 | Hides entities whose composite score is lower. A blank or 0 value is treated as 0 and shows every entity. |
| Fiscal Year | `fiscal_year` | Link to Fiscal Year | blank | Used only by the **Suggest Annual Plan Items** button. It is passed to the calculation but does not change which candidates the report lists. |
| Max Records | `limit` | Int | 50 | Maximum rows returned after sorting. A blank or 0 value falls back to 50. |

## Columns

| Column | Fieldname | Source | Calculation |
|---|---|---|---|
| Auditable Entity | `auditable_entity` | Audit Universe | None. |
| Entity Type | `entity_type` | Audit Universe | None. |
| Inherent Risk | `inherent_risk_rating` | Audit Universe | None. Shown as a coloured label. |
| Residual Risk | `residual_risk_rating` | Audit Universe | None. Shown as a coloured label. |
| Control Environment | `control_environment_rating` | Audit Universe | None. |
| Last Audit Date | `last_audit_date` | Audit Universe | None. |
| Months Since Audit | `months_since_last_audit` | `last_audit_date` | Days since the last audit divided by 30, rounded down; 999 when the entity has never been audited. |
| Frequency | `audit_frequency` | Audit Universe | None. |
| Anomaly Count (12m) | `anomaly_count` | [Anomaly Alert](../reference/anomaly-alert.md) | Number of High or Critical alerts not marked false positive whose Detected Date is on or after the first day of the month twelve months ago. The same organisation-wide count appears on every row. |
| Composite Score | `composite_score` | Calculated | Weighted score described below, to two decimals. |
| Audit Priority | `audit_priority` | Calculated | Band from the composite score. |

## How the numbers are calculated

Only Audit Universe records with **Is Active** ticked are scored. Four component scores each run from 1 to 4 and are combined with fixed weights.

1. **Inherent score.** Low 1, Medium 2, High 3, Critical 4 from the inherent rating; 2 when the rating is blank.
2. **Adjusted residual score.** The same mapping applied to the residual rating (or to the inherent rating when the residual is blank), multiplied by 1 plus a control penalty and capped at 4. The penalty comes from Control Environment: Strong 0, Adequate 0.1, Weak 0.3, Not Assessed 0.2. A blank value, or any other value, uses 0.2.
3. **Anomaly score.** The organisation-wide alert count divided by 5, capped at 1, multiplied by 4.
4. **Audit gap score.** Months since the last audit divided by the target interval for the audit frequency: Quarterly 3, Semi-Annual 6, Annual 12, Bi-Annual 24, Tri-Annual 36, As Needed 24. A blank frequency is treated as Annual (12) and a value not in this list uses 24. A ratio below 0.5 scores 1, below 1.0 scores 2, below 2.0 scores 3, otherwise 4. Never-audited entities (999 months) score 4.

Composite score = inherent x 0.40 + adjusted residual x 0.20 + anomaly x 0.15 + audit gap x 0.25.

| Composite score | Audit Priority |
|---|---|
| 3.5 or more | Immediate |
| 2.75 or more | High |
| 2.0 or more | Medium |
| 1.25 or more | Low |
| Below 1.25 | Watch |

Rows with a composite score below the minimum are dropped, the rest are sorted from highest score to lowest, and the first Max Records rows are returned.

Colours on screen: Audit Priority and Composite Score use the same thresholds: Immediate red and bold, High orange, Medium dark yellow, Low blue and Watch grey. Inherent and Residual Risk are coloured text (Critical red, High orange, Medium dark yellow, Low green). The report has no total row, chart or summary.

**Empty state:** if no active Audit Universe record reaches the minimum score, the report shows the standard Frappe empty-report view; the report adds no message of its own. Set Minimum Composite Score to 0 to list every active entity.

### Suggest Annual Plan Items button

1. Set the **Fiscal Year** filter. Without it, clicking the button shows `Please select a Fiscal Year filter first.`
2. Click **Suggest Annual Plan Items**. The server scores the top 200 candidates, removes entities that already appear as audit items on an Annual Audit Plan whose name contains the fiscal year text, and returns the first 20 that remain.
3. If nothing remains, the message `No additional candidates found for this fiscal year.` is shown.
4. Otherwise a dialog titled `Suggested Annual Plan Items` lists each entity with its priority and score, for example `Payroll Process (High — 3.10)`.

**Notes.** The button displays the suggestions; add the entities to the Annual Audit Plan yourself (see [Annual audit plan and calendar](../workflows/annual-audit-plan-and-calendar.md)).

## Export, print and scheduling

- **Menu** > **Export** saves the rows as Excel or CSV. **Menu** > **Print** and **Menu** > **PDF** produce a printable copy of the table with the current filters.
- The report does not return a chart. The standard Frappe **Set Chart** option in the report **Menu** builds one from the columns you choose.
- To send the report on a schedule, create an **Auto Email Report** for it (a standard Frappe feature, not specific to Mkaguzi).

## Related pages

- [Audit Universe](../reference/audit-universe.md)
- [Anomaly Alert](../reference/anomaly-alert.md)
- [Annual Audit Plan](../reference/annual-audit-plan.md)
- [Audit universe and risk assessment](../workflows/audit-universe-and-risk-assessment.md)
- [Audit Coverage by Risk Area](audit-coverage-by-risk-area.md)
