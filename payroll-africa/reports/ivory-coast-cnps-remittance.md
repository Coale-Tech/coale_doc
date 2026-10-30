---
title: Ivory Coast CNPS Remittance
order: 150
---

The **Ivory Coast CNPS Remittance** report lists all social contribution components due to the Caisse Nationale de Prévoyance Sociale (CNPS) of Côte d'Ivoire for the chosen payroll period. It covers retirement (employee and employer), family allowances, work-injury insurance, vocational training tax, and housing construction fund contributions. Used to complete the CNPS monthly Declaration of Contributions.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/ivory_coast_cnps_remittance/`. Also present in the legacy `payroll_africa/payroll_africa/report/` directory; the module-level copy is the registered version. Script Report. Roles: **HR User**, **HR Manager**.

> **Note:** No JavaScript filter file is defined. The report runs across all companies and dates unless filters are supplied programmatically.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | No | Restrict to an Ivory Coast company. |
| From Date | `from_date` | Date | No | Earliest slip start date. |
| To Date | `to_date` | Date | No | Latest slip end date. |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| CNPS Employee (6.3%) | `cnps_employee` | Currency | Employee retirement contribution (`CNPS Retirement Employee`). |
| CNPS Employer (7.7%) | `cnps_employer` | Currency | Employer retirement contribution (`CNPS Retirement Employer`). |
| Family Allowances (5.75%) | `family_allowances` | Currency | Employer family allowance contribution (`CNPS Family Allowances`). |
| Work Injury | `work_injury` | Currency | Employer work-injury insurance (`Work Injury Insurance`). |
| Training Tax (1.2%) | `training_tax` | Currency | Vocational training tax (`Vocational Training Tax`). |
| Housing Fund (1.5%) | `housing_fund` | Currency | Housing construction fund contribution (`Housing Construction Fund`). |
| Total CNPS | `total_cnps` | Currency | Sum of all above, computed in Python. |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) then calls `fetch_component_amounts()` for:

```
CNPS Retirement Employee → cnps_employee
CNPS Retirement Employer → cnps_employer
CNPS Family Allowances   → family_allowances
Work Injury Insurance    → work_injury
Vocational Training Tax  → training_tax
Housing Construction Fund → housing_fund
```

`total_cnps = cnps_employee + cnps_employer + family_allowances + work_injury + training_tax + housing_fund` computed per row. This report does not fetch `gross_pay` explicitly; the query selects only `ss.employee`, `ss.employee_name`, and `ss.name`.

## Screenshot

![Ivory Coast CNPS Remittance report](../images/ivory-coast-cnps-remittance-01-report.png)

> No Ivory Coast employees in the sample site; all columns show 0.00. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** for CSV or Excel. Schedule for the last working day of each month.

## Country page

See [Ivory Coast](../countries/ivory-coast.md) for CNPS contribution rates, rate ceilings, and statutory references.
