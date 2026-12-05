---
title: Open Findings by Severity
order: 70
---

The Open Findings by Severity report lists every [Audit Finding](../reference/audit-finding.md) that is still being worked on, with the most severe first, together with its owner, target date and overdue days. Audit Managers, the Chief Audit Executive and internal auditors use it as the working list of unresolved findings.

## Who can run it

- Roles on the report: Audit Manager, Chief Audit Executive and Internal Auditor.
- Reference DocType: [Audit Finding](../reference/audit-finding.md). Like every Frappe report it also requires the Report permission on the reference DocType. In the shipped permissions Audit Manager and Chief Audit Executive have it (as do Auditor, Audit Reviewer, Audit Committee Member, Management and System Manager, who are not on the report roles). Internal Auditor has no permission on Audit Finding, so a user who holds only that role needs the permission added in **Role Permissions Manager**.
- The `Internal Auditor` role is not one of the roles the installer creates. Create it on your site if you want it to apply (see [Roles and permissions](../getting-started/roles-and-permissions.md)).
- Report type: Script Report (Findings module). Open it from the **Reports & Masters** section of the **Internal Audit** workspace, from the awesomebar, or at `/desk/query-report/Open Findings by Severity`.

## Filters

| Label | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| Severity | `severity` | Select (blank, Critical, High, Medium, Low) | blank | Shows only findings whose Severity field has that value. |
| Engagement | `engagement_reference` | Link to [Audit Engagement](../reference/audit-engagement.md) | blank | Shows only findings of that engagement. |
| Finding Category | `finding_category` | Select (blank, Control Deficiency, Non-Compliance, Inefficiency, Error, Fraud Indicator, Best Practice Opportunity) | blank | Shows only findings of that category. |

The filters are optional and combine with each other. The Severity filter tests the Severity field, not Risk Rating.

## Columns

| Column | Fieldname | Source | Calculation |
|---|---|---|---|
| Finding ID | `name` | Audit Finding name (link) | None. |
| Title | `finding_title` | Audit Finding | None. |
| Category | `finding_category` | Audit Finding | None. |
| Severity | `severity` | Audit Finding | None. Shown as a coloured label. |
| Risk Rating | `risk_rating` | Audit Finding | None. Shown as a coloured label. |
| Status | `finding_status` | Audit Finding | None. |
| Engagement | `engagement_reference` | Audit Finding (link to the engagement) | None. |
| Responsible | `responsible_person` | Audit Finding (link to User) | None. |
| Target Date | `target_completion_date` | Audit Finding | None. |
| Overdue Days | `overdue_days` | Audit Finding | None. The stored value, which the finding refreshes only when it is saved. |

## How the numbers are calculated

- A finding is included when its status is not `Closed` and not `Accepted as Risk`. Findings in Open, Action in Progress, Pending Verification and Management Override are therefore listed.
- Rows are sorted by Severity in the order Critical, High, Medium, Low, and within each severity by Target Completion Date, earliest first. Findings with no Severity value sort before Critical.
- The report does not calculate anything itself. Severity is entered on the finding; it is not derived from likelihood and impact, which set Risk Rating, so the Severity and Risk Rating columns can differ.
- Because Overdue Days is a stored value, a finding that has become overdue since it was last saved can still show 0. Open and save the finding to refresh it.
- Colours on screen: Critical is red, High orange, Medium yellow and Low blue in both the Severity and Risk Rating columns. Overdue Days above 0 is shown in bold red.
- The report has no total row, chart or summary.
- **Empty state:** when no finding matches the filters, the report shows the standard Frappe empty-report view; the report adds no message of its own.

## Export, print and scheduling

- **Menu** > **Export** saves the rows as Excel or CSV. **Menu** > **Print** and **Menu** > **PDF** produce a printable copy of the table with the current filters.
- The report does not return a chart. The **Findings by Severity** and **Findings by Status** dashboard charts on the **Findings and CAP** workspace show the same findings as counts; see [Number cards and charts](../administration/number-cards-and-charts.md).
- To send the report on a schedule, create an **Auto Email Report** for it (a standard Frappe feature, not specific to Mkaguzi).

## Related pages

- [Audit Finding](../reference/audit-finding.md)
- [Corrective Action Plan](../reference/corrective-action-plan.md)
- [Audit Engagement](../reference/audit-engagement.md)
- [Findings and corrective actions](../workflows/findings-and-corrective-actions.md)
- [CAP Aging Report](cap-aging-report.md)
