---
title: Guinea INSS Remittance
order: 440
---

The **Guinea INSS Remittance** report lists submitted salary slips showing employee pension contributions, employer pension contributions, and employer-paid family allowances for Guinea (Conakry). Used to prepare the monthly INSS return for the Caisse Nationale de Sécurité Sociale.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/guinea_inss_remittance/`. Script Report. Roles: **HR User**, **HR Manager**.

> **Note:** No JavaScript filter file is defined.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | No | Restrict to a Guinea company. |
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
| Family Allowances | `family_allow` | Currency | Employer-paid family allowances (`INSS Family Allowances`). |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) then calls `fetch_component_amounts()` for:

```
INSS Pension Employee   → inss_emp
INSS Pension Employer   → inss_empr
INSS Family Allowances  → family_allow
```

Note the Guinea report uses component names `INSS Pension Employee` and `INSS Pension Employer` (not just `INSS Employee/Employer`), which are distinct from the Guinea-Bissau components.

## Screenshot

![Guinea INSS Remittance report](../images/guinea-inss-remittance-01-report.png)

> No Guinea employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** to download CSV or Excel.

## Country page

See [Guinea](../countries/guinea.md) for INSS pension rates and family allowance rules.
