---
title: Guinea-Bissau IRPS Return
order: 470
---

The **Guinea-Bissau IRPS Return** report lists submitted salary slips showing gross pay, personal income tax (IRPS — Imposto sobre o Rendimento das Pessoas Singulares), and each employee's INSS contribution. Used to prepare the monthly IRPS remittance to the Autoridade Tributária.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/guinea_bissau_irps_return/`. Script Report. Roles: **HR User**, **HR Manager**.

> **Note:** No JavaScript filter file is defined.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | No | Restrict to a Guinea-Bissau company. |
| From Date | `from_date` | Date | No | Earliest slip start date. |
| To Date | `to_date` | Date | No | Latest slip end date. |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` from the salary slip header. |
| PIT | `pit` | Currency | IRPS personal income tax deducted on the slip. |
| INSS Employee | `inss_emp` | Currency | Employee INSS contribution deducted on the slip. |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) with `standard_slip_conditions`, then calls `fetch_component_amounts()` for:

```
PIT           → salary_component = 'PIT'
INSS Employee → salary_component = 'INSS Employee'
```

## Screenshot

![Guinea-Bissau IRPS Return report](../images/guinea-bissau-irps-return-01-report.png)

> No Guinea-Bissau employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** to download CSV or Excel.

## Country page

See [Guinea-Bissau](../countries/guinea-bissau.md) for IRPS tax bands and INSS rates.
