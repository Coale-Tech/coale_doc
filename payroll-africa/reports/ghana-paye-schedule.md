---
title: Ghana PAYE Schedule
order: 420
---

The **Ghana PAYE Schedule** report provides the monthly PAYE schedule for each employee, showing gross pay, SSNIT employee contribution (5.5%), chargeable income, and PAYE tax due. Used to complete Form 9 submitted to the Ghana Revenue Authority (GRA).

## Registration

Registered under the **Payroll Africa** module at `payroll_africa/payroll_africa/payroll_africa/report/ghana_paye_schedule/`. Script Report. Roles: **HR User**, **HR Manager**.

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
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` from the salary slip header. |
| SSNIT Employee (5.5%) | `ssnit_employee` | Currency | SSNIT employee contribution. |
| Chargeable Income | `chargeable_income` | Currency | Computed as `gross_pay − ssnit_employee`. Not stored on the slip; calculated in Python. |
| SSNIT Employee | `ssnit_employee` | Currency | SSNIT employee contribution (5.5% of gross pay). |
| PAYE | `paye` | Currency | Pay As You Earn tax on chargeable income. |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) with `standard_slip_conditions`, then calls `fetch_component_amounts()` for components looked up in `tabSalary Detail` (`parentfield IN ('deductions', 'employer_contributions')`):

```
SSNIT Employee → salary_component = 'SSNIT Employee'
PAYE → salary_component = 'PAYE'
```

Chargeable income is calculated in the report Python as `flt(row.gross_pay) - ssnit`.
No additional rounding is applied; values are stored as-is on the salary slip.

## Screenshot

![Ghana PAYE Schedule report](../images/ghana-paye-schedule-01-report.png)

> No sample-site employees are assigned to Ghana PAYE salary structures; all deduction columns show 0.00. Apply a company filter in production to see only the relevant country's slips.

## Export and scheduling

Use **Actions → Export** to download as CSV or Excel. Schedule monthly via **Report Subscription** for delivery to the relevant tax or social-security authority.

## Country page

See [Ghana PAYE](../countries/ghana.md) for PAYE tax bands, SSNIT rates, and Form 9.
