---
title: Gambia SSHFC Remittance
order: 410
---

The **Gambia SSHFC Remittance** report lists submitted salary slips showing employee and employer Social Security and Housing Finance Corporation (SSHFC) contributions. Used to prepare the monthly SSHFC payment and reconciliation form.

## Registration

Registered under the **Payroll Africa** module at `payroll_africa/payroll_africa/payroll_africa/report/gambia_sshfc_remittance/`. Script Report. Roles: **HR User**, **HR Manager**.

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
| SSHFC Employee | `sshfc_emp` | Currency | Employee SSHFC contribution deducted on the slip. |
| SSHFC Employer | `sshfc_empr` | Currency | Employer SSHFC contribution on the slip. |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) with `standard_slip_conditions`, then calls `fetch_component_amounts()` for components looked up in `tabSalary Detail` (`parentfield IN ('deductions', 'employer_contributions')`):

```
SSHFC Employee → salary_component = 'SSHFC Employee'
SSHFC Employer → salary_component = 'SSHFC Employer'
```

No additional rounding is applied; values are stored as-is on the salary slip.

## Screenshot

![Gambia SSHFC Remittance report](../images/gambia-sshfc-remittance-01-report.png)

> No sample-site employees are assigned to Gambia SSHFC salary structures; all deduction columns show 0.00. Apply a company filter in production to see only the relevant country's slips.

## Export and scheduling

Use **Actions → Export** to download as CSV or Excel. Schedule monthly via **Report Subscription** for delivery to the relevant tax or social-security authority.

## Country page

See [Gambia SSHFC](../countries/gambia.md) for SSHFC contribution rates and thresholds.
