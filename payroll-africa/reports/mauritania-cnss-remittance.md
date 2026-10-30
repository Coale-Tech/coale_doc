---
title: Mauritania CNSS Remittance
order: 270
---

The **Mauritania CNSS Remittance** report lists employee and employer Caisse Nationale de Sécurité Sociale (CNSS) contributions and employee CNAM health insurance for the selected period. Used to prepare the monthly CNSS remittance.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/mauritania_cnss_remittance/`. Script Report. Roles: **HR User**, **HR Manager**.

> **Note:** No JavaScript filter file is defined.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | No | Restrict to a Mauritania company. |
| From Date | `from_date` | Date | No | Earliest slip start date. |
| To Date | `to_date` | Date | No | Latest slip end date. |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` from the salary slip header. |
| CNSS Employee | `cnss_emp` | Currency | Employee CNSS pension contribution (`CNSS Employee`). |
| CNSS Employer | `cnss_empr` | Currency | Employer CNSS pension contribution (`CNSS Employer`). |
| CNAM Health Employee | `cnam_emp` | Currency | Employee Caisse Nationale d'Assurance Maladie health contribution (`CNAM Health Employee`). |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) then calls `fetch_component_amounts()` for:

```
CNSS Employee      → cnss_emp
CNSS Employer      → cnss_empr
CNAM Health Employee → cnam_emp
```

## Screenshot

![Mauritania CNSS Remittance report](../images/mauritania-cnss-remittance-01-report.png)

> No Mauritania employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** for CSV or Excel.

## Country page

See [Mauritania](../countries/mauritania.md) for CNSS and CNAM contribution rates and statutory references.
