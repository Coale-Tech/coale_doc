---
title: Audit Coverage by Risk Area
order: 10
---

Audit Coverage by Risk Area lists every active entity in the [Audit Universe](../reference/audit-universe.md) with its inherent and residual risk rating, the number of audits issued for it, the date it was last audited and the months that have passed since. It shows the Chief Audit Executive, Audit Managers and internal auditors which high-risk areas have not been audited recently, or at all, so you can decide what belongs in the next [Annual Audit Plan](../reference/annual-audit-plan.md).

![Audit Coverage by Risk Area report listing audit universe entities with risk ratings, audits completed and gap in months](../images/audit-coverage-by-risk-area-01-report.png)

## Who can run it

- Roles on the report: Audit Manager, Chief Audit Executive and Internal Auditor.
- Reference DocType: [Audit Universe](../reference/audit-universe.md). Like every Frappe report it also requires the Report permission on the reference DocType. In the shipped permissions Audit Manager and Chief Audit Executive have it; Internal Auditor has no permission on Audit Universe, so a user who holds only that role needs the permission added in **Role Permissions Manager**.
- The `Internal Auditor` role is not one of the roles the installer creates. Create it on your site if you want it to apply (see [Roles and permissions](../getting-started/roles-and-permissions.md)).
- Report type: Script Report (Risk module). Open it from the **Reports & Masters** section of the **Internal Audit** workspace, from the awesomebar, or at `/desk/query-report/Audit Coverage by Risk Area`.

## Filters

| Label | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| Inherent Risk Rating | `inherent_risk_rating` | Select (blank, Critical, High, Medium, Low) | blank | Shows only entities whose inherent risk rating equals the selected value. Blank shows all active entities. |

## Columns

| Column | Fieldname | Source | Calculation |
|---|---|---|---|
| Universe ID | `name` | Name of the Audit Universe record (link) | None. |
| Auditable Entity | `auditable_entity` | Audit Universe | None. |
| Entity Type | `entity_type` | Audit Universe | None. |
| Inherent Risk | `inherent_risk_rating` | Audit Universe | None. Shown as a coloured label. |
| Residual Risk | `residual_risk_rating` | Audit Universe | None. Shown as a coloured label. |
| Audits Completed | `audits_completed` | [Audit Engagement](../reference/audit-engagement.md) | Number of engagements whose Audit Universe is this entity and whose Status is `Issued`. |
| Last Audit Date | `last_audit_date` | Audit Universe | None. |
| Audit Frequency | `audit_frequency` | Audit Universe | None. |
| Gap (Months) | `gap_in_months` | `last_audit_date` | Whole months since the last audit date: days since the date divided by 30, rounded down, never below 0. Empty when the entity has never been audited. |
| Next Scheduled | `next_scheduled_audit` | Audit Universe | None. |

## How the numbers are calculated

- The report reads Audit Universe records with **Is Active** ticked. If you choose a value in Inherent Risk Rating, only records with exactly that rating are read.
- Rows are sorted by inherent risk rating ascending and then by Auditable Entity. The rating is sorted as text, so the order is Critical, High, Low, Medium and not by severity.
- Audits Completed counts only engagements with Status `Issued`. Engagements in any other status, including Finalized, are not counted.
- Gap (Months) uses today's date and Last Audit Date. The 30-day month is an approximation. A Last Audit Date in the future gives 0.
- Colours on screen: ratings are coloured labels (Critical red, High orange, Medium yellow, Low green). An Audits Completed value of 0 is red and bold. An empty gap is shown as a red `Never Audited`. A gap above 24 months is red and bold; a gap above 12 months is orange.
- The report has no total row, chart or summary.
- **Empty state:** when no active entity matches, the report shows the standard Frappe empty-report view; the report adds no message of its own.

## Export, print and scheduling

- **Menu** > **Export** saves the rows as Excel or CSV. **Menu** > **Print** and **Menu** > **PDF** produce a printable copy of the table with the current filters.
- The report does not return a chart. The standard Frappe **Set Chart** option in the report **Menu** builds one from the columns you choose.
- To send the report on a schedule, create an **Auto Email Report** for it (a standard Frappe feature, not specific to Mkaguzi).

## Related pages

- [Audit Universe](../reference/audit-universe.md)
- [Audit Engagement](../reference/audit-engagement.md)
- [Audit universe and risk assessment](../workflows/audit-universe-and-risk-assessment.md)
- [Risk Based Audit Candidates](risk-based-audit-candidates.md)
