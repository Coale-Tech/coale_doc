---
title: Madagascar IRSA Remittance
order: 240
---

The **Madagascar IRSA Remittance** report lists each employee's gross pay, CNaPS employee contribution, and IRSA (Impôt sur les Revenus Salariaux et Assimilés) income tax for the selected period. Used to prepare the monthly IRSA remittance to the Direction Générale des Impôts.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/madagascar_irsa_remittance/`. Also in the legacy directory; module-level copy is registered. Script Report. Roles: **HR User**, **HR Manager**.

> **Note:** No JavaScript filter file is defined.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | No | Restrict to a Madagascar company. |
| From Date | `from_date` | Date | No | Earliest slip start date. |
| To Date | `to_date` | Date | No | Latest slip end date. |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` from the salary slip header. |
| CNaPS Employee (1%) | `cnaps_employee` | Currency | Employee CNaPS retirement contribution deducted on the slip. |
| IRSA | `irsa` | Currency | IRSA income tax deducted on the slip (`IRSA` component). |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) then calls `fetch_component_amounts()` for:

```
CNaPS Employee → cnaps_employee
IRSA           → irsa
```

## Screenshot

![Madagascar IRSA Remittance report](../images/madagascar-irsa-remittance-01-report.png)

> No Madagascar employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** for CSV or Excel.

## Country page

See [Madagascar](../countries/madagascar.md) for IRSA tax bands and CNaPS deduction rules.
