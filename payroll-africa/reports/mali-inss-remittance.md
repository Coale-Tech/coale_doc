---
title: Mali INSS Remittance
order: 250
---

The **Mali INSS Remittance** report lists employee and employer pension contributions to the Institut National de Prévoyance Sociale (INPS, also referred to as INSS) for the selected period in Mali. Used to prepare the monthly INPS declaration.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/mali_inss_remittance/`. Script Report. Roles: **HR User**, **HR Manager**.

> **Note:** No JavaScript filter file is defined.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | No | Restrict to a Mali company. |
| From Date | `from_date` | Date | No | Earliest slip start date. |
| To Date | `to_date` | Date | No | Latest slip end date. |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` from the salary slip header. |
| INSS Employee | `inss_emp` | Currency | Employee pension contribution (`INSS Pension Employee`). |
| INSS Employer | `inss_empr` | Currency | Employer pension contribution (`INSS Pension Employer`). |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) then calls `fetch_component_amounts()` for:

```
INSS Pension Employee → inss_emp
INSS Pension Employer → inss_empr
```

Note the component names include `Pension` (distinct from generic `INSS Employee/Employer` used in other countries).

## Screenshot

![Mali INSS Remittance report](../images/mali-inss-remittance-01-report.png)

> No Mali employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** for CSV or Excel.

## Country page

See [Mali](../countries/mali.md) for INPS pension rates, income ceiling, and statutory references.
