---
title: Environmental Audit
order: 410
---

An Environmental Audit records an environmental, ESG or sustainability review: its type, framework, scope, measured environmental quantities, a sustainability rating that is turned into an ESG score, the resulting compliance status, findings, recommendations and follow-up. Auditors and audit managers use it for environmental compliance checks, carbon footprint audits and ESG assessments, optionally linked to an [Audit Engagement](audit-engagement.md).

**Module:** Audit. **Kind:** tracks changes.

![Environmental Audit list view with a sample record](../images/environmental-audit-01-list.png)

![Environmental Audit form, Details tab with sample data](../images/environmental-audit-02-form.png)

## Naming

Naming series (`naming_series` field), default `IIA-ENV-.YYYY.-.####`.

Title field: `audit_title`.

Search fields: `audit_title,status`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select | v | `IIA-ENV-.YYYY.-.####` | `IIA-ENV-.YYYY.-.####` | Series `IIA-ENV-.YYYY.-.####` (mandatory, defaulted). |
| **Audit ID** | `audit_id` | Data |  |  |  | Read-only; set to ENV-year-sequence when empty. Read-only. Not copied. Fetched from `name`. List view. |
| **Audit Title** | `audit_title` | Data | v |  |  | List view. |
| **Audit Type** | `audit_type` | Select | v |  | `Environmental Compliance`, `ESG Assessment`, `Sustainability Review`, `Carbon Footprint Audit`, `Biodiversity Impact`, `Supply Chain Sustainability` | Environmental Compliance, ESG Assessment, Sustainability Review, Carbon Footprint Audit, Biodiversity Impact or Supply Chain Sustainability. List view. List filter. |
| **Status** | `status` | Select | v | `Planned` | `Planned`, `In Progress`, `Completed`, `On Hold`, `Cancelled` | Planned, In Progress, Completed, On Hold or Cancelled; moves to In Progress automatically on or after Start Date. List view. List filter. |
| **Priority** | `priority` | Select |  | `Medium` | `Low`, `Medium`, `High`, `Critical` | List filter. |

### Audit Details - Audit Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Audit Engagement** | `engagement_reference` | Link |  |  | -> [Audit Engagement](audit-engagement.md) |  |
| **Assigned To** | `assigned_to` | Link |  |  | -> `User` | List filter. |
| **Start Date** | `start_date` | Date |  |  |  | List view. |
| **End Date** | `end_date` | Date |  |  |  |  |
| **ESG Framework** | `esg_framework` | Select |  |  | `GRI (Global Reporting Initiative)`, `SASB (Sustainability Accounting Standards Board)`, `TCFD (Task Force on Climate-related Financial Disclosures)`, `CDP (Carbon Disclosure Project)`, `UN SDGs (UN Sustainable Development Goals)`, `ISO 14001`, `Custom`, `None` | Select the ESG framework for this audit Reporting framework chosen for the audit (GRI, SASB, TCFD, CDP, UN SDGs, ISO 14001, Custom or None); informational. |
| **Carbon Footprint Scope** | `carbon_footprint_scope` | Select |  |  | `Scope 1 (Direct Emissions)`, `Scope 2 (Indirect Emissions)`, `Scope 3 (Value Chain)`, `Full Assessment` | Greenhouse-gas scope covered; informational. |
| **Environmental Category** | `environmental_category` | Select |  |  | `Air Quality`, `Water Management`, `Waste Management`, `Energy Consumption`, `Carbon Emissions`, `Biodiversity`, `Supply Chain`, `Community Impact`, `Other` |  |
| **Sustainability Standards** | `sustainability_standards` | Text |  |  |  | e.g., ISO 14001, ISO 50001, LEED certification |

### Scope & Compliance - Scope and Compliance

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Environmental Scope** | `environmental_scope` | Text Editor |  |  |  | Define the scope of environmental audit |
| **Compliance Requirements** | `compliance_requirements` | Text Editor |  |  |  | Environmental compliance requirements to verify |
| **Regulatory Framework** | `regulatory_framework` | Text Editor |  |  |  | Applicable environmental laws and regulations |

### Environmental Metrics - Environmental Metrics

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Carbon Emissions (tCO2e)** | `carbon_emissions` | Currency |  |  |  | Total carbon emissions in metric tons CO2 equivalent Tonnes CO2e; summed by get_carbon_footprint_summary for audits where it is above 0. |
| **Energy Consumption (kWh)** | `energy_consumption` | Currency |  |  |  | Kilowatt-hours; summed by get_carbon_footprint_summary. Precision 0. |
| **Water Usage (cubic meters)** | `water_usage` | Currency |  |  |  | Cubic metres; summed by get_carbon_footprint_summary. Precision 0. |
| **Waste Generation (kg)** | `waste_generation` | Currency |  |  |  | Kilograms; summed by get_carbon_footprint_summary. Precision 0. |
| **Biodiversity Impact Assessment** | `biodiversity_impact` | Text Editor |  |  |  |  |

### Assessment Results - Assessment Results

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **ESG Score** | `esg_score` | Int |  |  |  | Overall ESG performance score (0-100) 0 to 100; overwritten from Sustainability Rating whenever a rating is chosen. |
| **Sustainability Rating** | `sustainability_rating` | Select |  |  | `Excellent`, `Good`, `Satisfactory`, `Needs Improvement`, `Poor` | Excellent 90, Good 75, Satisfactory 60, Needs Improvement 40, Poor 20. |
| **Compliance Status** | `compliance_status` | Select |  |  | `Fully Compliant`, `Mostly Compliant`, `Partially Compliant`, `Non-Compliant`, `Not Assessed` | Filled from ESG Score only when empty. |
| **Environmental Risk Level** | `risk_level` | Select |  |  | `Low`, `Medium`, `High`, `Critical` | Low, Medium, High or Critical; used for the risk distribution in get_esg_summary. |
| **Target Reduction (%)** | `target_reduction` | Percent |  |  |  | Target reduction in environmental impact Planned reduction percentage; the denominator of the improvement calculation. |
| **Actual Reduction (%)** | `actual_reduction` | Percent |  |  |  | Actual reduction achieved Achieved reduction percentage; the numerator of the improvement calculation. |
| **Improvement vs Baseline (%)** | `improvement_percentage` | Percent |  |  |  | Read-only result of the improvement calculation. Read-only. |

### Findings & Recommendations - Findings and Recommendations

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Compliance Findings** | `compliance_findings` | Table |  |  | -> `Compliance Checklist` (child table) | Table whose row type is the Compliance Checklist DocType. |
| **ESG Recommendations** | `esg_recommendations` | Text Editor |  |  |  |  |
| **Corrective Actions** | `corrective_actions` | Text Editor |  |  |  |  |

### Follow-up - Timeline and Follow-up

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Target Completion Date** | `target_completion_date` | Date |  |  |  | Compared with Actual Completion Date to raise the late-completion message. |
| **Actual Completion Date** | `actual_completion_date` | Date |  |  |  | Set to today when Status becomes Completed and the field is empty. |
| **Follow-up Required** | `follow_up_required` | Check |  | `1` |  | Ticked by default; informational. |
| **Next Audit Date** | `next_audit_date` | Date |  |  |  | Date of the next planned audit; informational. |

### Follow-up - Documentation

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Audit Report** | `audit_report` | Attach |  |  |  |  |
| **Supporting Documents** | `supporting_documents` | Attach |  |  |  |  |
| **Notes** | `notes` | Text Editor |  |  |  |  |

## Child tables

### Compliance Checklist

Child table in field `compliance_findings` (**Compliance Findings**).

A Compliance Checklist is one filing period's to-do list of statutory and regulatory obligations. When you save a new checklist with no rows it copies every active [Compliance Requirement](compliance-requirement.md) into the item table, works out each due date, and from then on keeps a completion summary and a list of overdue and due-soon alerts. Compliance officers use it for recurring monthly returns, with review and approval recorded at the bottom.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select |  |  | `IIA-CC-.YYYY.-.####` | Set once. |
| **Checklist ID** | `checklist_id` | Data |  |  |  | Read-only identifier generated as CC-year-month-sequence when empty. Read-only. Not copied. List view. |
| **Compliance Period** | `compliance_period` | Link |  |  | -> [Data Period](data-period.md) | Link to a Data Period record; Reference information; no automatic action depends on it. List view. |
| **Period Type** | `period_type` | Select | v |  | `Monthly`, `Quarterly`, `Annual` | Monthly, Quarterly or Annual; only Monthly checklists get calculated due dates. List view. List filter. |
| **Period Month** | `period_month` | Data |  |  |  | Text in YYYY-MM format; the due date calculation depends on this exact format. |
| **Fiscal Year** | `fiscal_year` | Link |  |  | -> `Fiscal Year` | Optional link to a Fiscal Year; stored for reference. List filter. |
| **Checklist Items** | `checklist_items` | Table | v |  | -> `Checklist Item` (child table) |  |

#### Summary - Summary

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Total Requirements** | `total_requirements` | Int |  |  |  | Row count of Checklist Items, recalculated on save. Read-only. List view. |
| **Completed Requirements** | `completed_requirements` | Int |  |  |  | Rows with status Completed or Filed. Read-only. List view. |
| **Overdue Requirements** | `overdue_requirements` | Int |  |  |  | Rows whose status is literally Overdue; the status is not set automatically. Read-only. |
| **Completion Percent** | `completion_percent` | Percent |  |  |  | completed_requirements / total_requirements x 100. Read-only. List view. |

#### Alerts - Alerts

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Alerts** | `alerts` | Table |  |  | -> `Compliance Alert` (child table) | Fully regenerated on every save; do not edit by hand. |

#### Approval - Approval

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Prepared By** | `prepared_by` | Link |  |  | -> `User` | Set to the creating user when empty. Read-only. |
| **Reviewed By** | `reviewed_by` | Link |  |  | -> `User` | Manual field; no controller acts on it. |
| **Approved By** | `approved_by` | Link |  |  | -> `User` | Manual field; no controller acts on it. |

- Naming: the controller `autoname` method builds the read-only Checklist ID as `CC-<year>-<month>-<4-digit sequence>` using today's date (for example `CC-2026-03-0001`), taking the highest existing number for the same year and month plus one. The document name itself follows the DocType's naming series `IIA-CC-.YYYY.-.####`.
- On save, if Checklist Items is empty it is filled with one row per Compliance Requirement where Is Active is ticked. Each row gets the requirement, its Regulatory Body, the requirement name as Description, status `Not Started` and a calculated due date. Because this happens before mandatory checks run, you can leave the table empty on a new checklist.
- Due date calculation: a due date is produced only when the requirement's Due Date Calculation is `Fixed Date` with a Fixed Due Day, the checklist's Period Type is `Monthly` and Period Month is in `YYYY-MM` form. The due date is then the Fixed Due Day of the month after Period Month (December rolls to January of the next year). In every other case the due date is left empty, including a Period Month that cannot be parsed.
- Summary fields are recalculated on every save: Total Requirements is the row count, Completed Requirements counts rows with status Completed or Filed, Overdue Requirements counts rows whose status is Overdue, and Completion Percent is completed divided by total times 100. Status Overdue is not set automatically; you or an integration set it on the row.
- Alerts are rebuilt from scratch on every save (existing alert rows are discarded). For each item with a Due Date: if the due date is before today and status is not Completed or Filed, an alert of type `Overdue`, severity `Critical` and message `Requirement '<description>' is overdue by <n> days` is added; if the item is Not Started and due within 0 to 7 days, an alert of type `Due Soon`, severity `High` and message `Requirement '<description>' is due in <n> days` is added.
- Prepared By is set to the saving user when empty.
- After each save, any row with status Completed or Filed and no Completion Date gets today's date and the saving user as Completed By.
- Whitelisted methods in `mkaguzi.compliance.doctype.compliance_checklist.compliance_checklist`: `create_monthly_checklist(period_month, fiscal_year=None)`, `get_checklist_summary(checklist_name)` and `update_item_status(checklist_name, item_name, status, notes=None)`. See the API reference.
- The DocType has no form script, workflow or notification; alerts are rows on the document and nobody is emailed.
- Permissions: Chief Audit Executive and System Manager (full including delete), Compliance Officer and Audit Manager (create and write, no delete), Auditor (read, export, print, email), Audit Committee Member (read and print).

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| Chief Audit Executive | v | v | v | v | v | v | v |
| Audit Manager | v | v | v |  | v | v | v |
| Auditor | v | v | v |  | v | v | v |
| Quality Reviewer | v | v |  |  | v | v | v |
| Audit Reviewer | v |  |  |  | v | v | v |
| Audit Committee Member | v |  |  |  | v |  | v |
| System Manager | v | v | v | v | v | v | v |

## Linked DocTypes

- [Audit Engagement](audit-engagement.md): via `engagement_reference`
- `User` (stock Frappe/ERPNext DocType): via `assigned_to`, `Compliance Checklist.prepared_by`, `Compliance Checklist.reviewed_by`, `Compliance Checklist.approved_by`
- [Data Period](data-period.md): via `Compliance Checklist.compliance_period`
- `Fiscal Year` (stock Frappe/ERPNext DocType): via `Compliance Checklist.fiscal_year`

## Behaviour

- Audit ID is generated when empty as `ENV-<start year>-<3-digit sequence>`, for example `ENV-2026-004`. The year comes from Start Date (today when blank) and the sequence is the number of Environmental Audits that start in that year plus one. The document name follows the naming series `IIA-ENV-.YYYY.-.####`.
- Validation: `End Date cannot be before Start Date` blocks the save. If Actual Completion Date is later than Target Completion Date the message `Audit completed after target date` is shown and the save continues.
- ESG Score is set from Sustainability Rating on every save: Excellent 90, Good 75, Satisfactory 60, Needs Improvement 40, Poor 20. If the rating is empty the score you typed is kept. The score is not calculated from the metric fields, carbon figures or findings.
- Improvement vs Baseline (%) is Actual Reduction divided by Target Reduction times 100 when both are present and Target Reduction is not zero; when only Actual Reduction is present it equals Actual Reduction.
- Compliance Status is filled only when it is empty, from ESG Score: 90 or above Fully Compliant, 70 to 89 Mostly Compliant, 50 to 69 Partially Compliant, 30 to 49 Non-Compliant, below 30 (including no score) Not Assessed. A value you set manually is never overwritten, so it does not follow later score changes.
- Before save, if Start Date is today or earlier and Status is `Planned`, Status becomes `In Progress`.
- After save, if Status is `Completed` and Actual Completion Date is empty, Actual Completion Date is set to today.
- Whitelisted methods in `mkaguzi.audit.doctype.environmental_audit.environmental_audit`: `get_esg_summary(year=None)` (counts by audit type, status and compliance status, average ESG score, risk distribution) and `get_carbon_footprint_summary(year=None)` (totals of carbon emissions, energy, water and waste for audits with carbon emissions above 0). Both group audits by the year of Start Date. See the API reference.
- The Compliance Findings table is defined with the DocType Compliance Checklist as its row type.
- There is no workflow, notification or scheduled job on this DocType.
- Permissions: Chief Audit Executive and System Manager (create, write, delete), Audit Manager and Auditor (create and write), Quality Reviewer (write), Audit Reviewer and Audit Committee Member (read-only with report and print).

## Related pages

- [Reference index](README.md)
