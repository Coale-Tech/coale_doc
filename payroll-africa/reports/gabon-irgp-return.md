---
title: Gabon IRGP Return
order: 390
---

The **Gabon IRGP Return** report lists submitted salary slips for a period, showing each employee's gross pay, personal income tax (IRGP — Impôt sur le Revenu des Personnes Physiques), and their employee CNSS contribution. Payroll administrators use it to complete the monthly IRGP remittance to the Direction Générale des Impôts.

## Registration

Registered under the **Payroll Africa** module at `payroll_africa/payroll_africa/payroll_africa/report/gabon_irgp_return/`. Script Report. Roles: **HR User**, **HR Manager**.

> **Note:** No JavaScript filter file is defined for this report. It runs across all companies and dates unless filters are supplied programmatically.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | No | Restrict to a Gabon company. Appends `AND ss.company = %(company)s`. |
| From Date | `from_date` | Date | No | Earliest slip start date (`ss.start_date >= %(from_date)s`). |
| To Date | `to_date` | Date | No | Latest slip end date (`ss.end_date <= %(to_date)s`). |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` from the salary slip header. |
| PIT | `pit` | Currency | Personal income tax (IRGP) deducted on the slip. |
| CNSS Employee | `cnss_emp` | Currency | Employee share of CNSS on the slip. |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) with `standard_slip_conditions`, then calls `fetch_component_amounts()` for:

```
PIT          → salary_component = 'PIT'
CNSS Employee → salary_component = 'CNSS Employee'
```

Both are looked up in `tabSalary Detail` with `parentfield IN ('deductions', 'employer_contributions')`.

## Screenshot

![Gabon IRGP Return showing all submitted slips](../images/gabon-irgp-return-01-report.png)

> No Gabon employees exist in the sample site; PIT and CNSS columns show 0.00. Apply a Gabon company filter in production.

## Export and scheduling

Use **Actions → Export** to download as CSV or Excel. Schedule via **Report Subscription** for end-of-month delivery to the tax department.

## Country page

See [Gabon](../countries/gabon.md) for IRGP tax brackets and statutory rates.
