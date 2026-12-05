---
title: Compliance Status Summary
order: 40
---

The Compliance Status Summary lists every [Compliance Requirement](../reference/compliance-requirement.md) with its regulatory body, category, frequency, whether it is active, and an indicative review schedule: the date the requirement was last modified, a derived next review date and the number of days left until that date. Compliance officers and audit managers use it to see which obligations are active and which are due or past their review point. It reports on requirements only; it does not read [Compliance Check](../reference/compliance-check.md) results.

![Compliance Status Summary report listing compliance requirements with derived review dates and days to next review](../images/compliance-status-summary-01-report.png)

## Who can run it

- Roles on the report: Audit Manager, Chief Audit Executive and Internal Auditor.
- Reference DocType: [Compliance Requirement](../reference/compliance-requirement.md). Like every Frappe report it also requires the Report permission on the reference DocType. In the shipped permissions Chief Audit Executive, Compliance Officer, Audit Manager, Auditor, Audit Committee Member and System Manager have it. Internal Auditor has no permission on Compliance Requirement, so a user who holds only that role needs the permission added in **Role Permissions Manager**. Compliance Officer has the permission but is not one of the report roles.
- The `Internal Auditor` role is not one of the roles the installer creates. Create it on your site if you want it to apply (see [Roles and permissions](../getting-started/roles-and-permissions.md)).
- Report type: Script Report (Compliance module) with a filter script and a total row. Open it from the **Reports & Masters** section of the **Internal Audit** workspace, from the awesomebar, or at `/desk/query-report/Compliance Status Summary`.

## Filters

| Label | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| Regulatory Body | `regulatory_body` | Select (blank, ISO, SOX, GDPR, PCI-DSS, COSO, NIST, IIA Standards, Other) | blank | Shows only requirements whose Regulatory Body equals the choice. |
| Compliance Category | `compliance_category` | Select (blank, Tax, Social Security, Environmental, Licensing, Health & Safety, Industry-Specific, Employment, Data Protection) | blank | Shows only requirements in that category. |
| Status | `status` | Select (blank, Active, Inactive) | blank | `Active` keeps requirements with **Is Active** ticked; `Inactive` keeps those with it unticked. |

All three filters are optional and combine with AND. Regulatory Body and Compliance Category are applied in the database query. Status is applied afterwards, because it is derived from Is Active and is not a stored field.

## Columns

| Column | Fieldname | Source | Calculation |
|---|---|---|---|
| Requirement ID | `name` | Compliance Requirement name (link) | Link to the requirement. This is the document name, not the separate Requirement ID field. |
| Requirement Name | `requirement_name` | Compliance Requirement | Copied as is. |
| Regulatory Body | `regulatory_body` | Compliance Requirement | Copied as is. |
| Category | `compliance_category` | Compliance Requirement | Copied as is. |
| Frequency | `frequency` | Compliance Requirement | Copied as is. |
| Status | `status` | `is_active` | `Active` when Is Active is ticked, otherwise `Inactive`. Shown as a green label for Active and a grey label for Inactive. |
| Last Review Date | `last_review_date` | Last modified timestamp of the requirement | The date part of the modified timestamp. It changes whenever the requirement is saved for any reason. |
| Next Review Date | `next_review_date` | Creation date and Frequency | Creation date plus a number of months that depends on Frequency (see below); empty when the frequency has no month interval. |
| Days to Next Review | `days_to_next_review` | Next Review Date | Next Review Date minus today, in days; empty when there is no Next Review Date. |
| Responsible | `responsible_person` | Compliance Requirement (link to User) | The Responsible Person. |

## How the numbers are calculated

The report reads Compliance Requirement records sorted by Regulatory Body, then Compliance Category, then Requirement Name (all ascending). Inactive requirements are included unless you filter on Status.

Compliance Requirement does not store review dates, so the report derives them:

- **Last Review Date** is the date the requirement was last modified.
- **Next Review Date** is the creation date plus a fixed number of months chosen by Frequency: Monthly 1, Quarterly 3, Semi-Annual 6, Annual 12. Daily, Weekly, One-time and Event-Based requirements have no month interval, so Next Review Date and Days to Next Review stay empty for them.
- The next review date is measured from the creation date only. It does not move forward when a period passes or when the requirement is edited, so a requirement created more than one period ago shows a date in the past.
- **Days to Next Review** is the number of days from today to Next Review Date. It is negative once the date has passed.

How Days to Next Review is shown on screen:

| Value | Display |
|---|---|
| No value | `N/A` in grey |
| Negative | `Overdue (<n>d)` in bold red, where n is the number of days past the date |
| 0 to 30 | The number in bold orange |
| Above 30 | The plain number |

Because the report has a total row, Frappe appends a final **Total** row that adds up the numeric Days to Next Review column. That sum mixes overdue (negative) and upcoming days and is not a useful figure on its own.

**Empty state:** when no requirement matches the filters, or no Compliance Requirement exists, the table shows the standard Frappe empty-report view; the report adds no message of its own.

## Export, print and scheduling

- **Menu** > **Export** saves the rows as Excel or CSV. **Menu** > **Print** and **Menu** > **PDF** produce a printable copy of the table with the current filters.
- The report does not return a chart. The **Compliance Status** dashboard chart on the **Risk and Compliance** workspace shows [Compliance Check](../reference/compliance-check.md) records by status; see [Number cards and charts](../administration/number-cards-and-charts.md).
- To send the report on a schedule, create an **Auto Email Report** for it (a standard Frappe feature, not specific to Mkaguzi).

## Related pages

- [Compliance Requirement](../reference/compliance-requirement.md)
- [Compliance Check](../reference/compliance-check.md)
- [Compliance Checklist](../reference/compliance-checklist.md)
- [Compliance management](../workflows/compliance-management.md)
