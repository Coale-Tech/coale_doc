---
title: Ghana SSNIT Remittance
order: 430
---

The **Ghana SSNIT Remittance** report consolidates employee SSNIT (5.5%), employer SSNIT (13%), Tier 2 employer pension (5%), and their total for each employee. Used to prepare the monthly SSNIT contribution schedule for the Social Security and National Insurance Trust.

## Registration

Registered under the **Payroll Africa** module at `payroll_africa/payroll_africa/payroll_africa/report/ghana_ssnit_remittance/`. Script Report. Roles: **HR User**, **HR Manager**.

> **Note:** No JavaScript filter file is defined for this report. It runs across all companies and dates unless filters are supplied programmatically via the Frappe report API or the **Edit Filter** option.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | No | Restrict to one company. Appends `AND ss.company = %(company)s`. |
| From Date | `from_date` | Date | No | Earliest slip start date (`ss.start_date >= %(from_date)s`). |
| To Date | `to_date` | Date | No | Latest slip end date (`ss.end_date <= %(to_date)s`). |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| Basic Pay | `basic_pay` | Currency | `ss.basic_pay` from the salary slip header. |
| Total SSNIT | `total_ssnit` | Currency | Sum of SSNIT Employee + SSNIT Employer + Tier 2 Employer, calculated in Python. |
| SSNIT Employee | `ssnit_employee` | Currency | Employee SSNIT at 5.5% of basic pay. |
| SSNIT Employer | `ssnit_employer` | Currency | Employer SSNIT at 13% of basic pay. |
| Tier 2 Pension Employer | `tier2_employer` | Currency | Employer Tier 2 occupational pension at 5% of basic pay. |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) with `standard_slip_conditions`, then calls `fetch_component_amounts()` for components looked up in `tabSalary Detail` (`parentfield IN ('deductions', 'employer_contributions')`):

```
SSNIT Employee → salary_component = 'SSNIT Employee'
SSNIT Employer → salary_component = 'SSNIT Employer'
Tier 2 Pension Employer → salary_component = 'Tier 2 Pension Employer'
```

No additional rounding is applied; values are stored as-is on the salary slip.

## Screenshot

![Ghana SSNIT Remittance report](../images/ghana-ssnit-remittance-01-report.png)

> No sample-site employees are assigned to Ghana SSNIT salary structures; all deduction columns show 0.00. Apply a company filter in production to see only the relevant country's slips.

## Export and scheduling

Use **Actions → Export** to download as CSV or Excel. Schedule monthly via **Report Subscription** for delivery to the relevant tax or social-security authority.

## Country page

See [Ghana SSNIT](../countries/ghana.md) for SSNIT contribution rates (Tier 1 and Tier 2).
