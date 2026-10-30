---
title: Ivory Coast ITS Remittance
order: 160
---

The **Ivory Coast ITS Remittance** report lists each employee's gross pay, computed standard deduction (20% of gross), and ITS (Impôt sur les Traitements et Salaires) income tax for the selected period in Côte d'Ivoire. Used to prepare the monthly ITS payment to the Direction Générale des Impôts.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/ivory_coast_its_remittance/`. Also present in the legacy directory; module-level copy is registered. Script Report. Roles: **HR User**, **HR Manager**.

> **Note:** No JavaScript filter file is defined.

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
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` from the salary slip header. |
| Standard Deduction (20%) | `standard_deduction` | Currency | Computed in Python as `gross_pay × 0.20`. Not stored on the salary slip. |
| ITS | `its` | Currency | ITS income tax deducted on the slip (`ITS` component). |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) then calls `fetch_component_amounts()` for:

```
ITS → its
```

The **Standard Deduction** is not a salary component; it is calculated in the report Python as `flt(row.gross_pay * 0.20, 2)`. It represents the statutory 20% income deduction allowed before ITS is computed.

## Screenshot

![Ivory Coast ITS Remittance report](../images/ivory-coast-its-remittance-01-report.png)

> No Ivory Coast employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** for CSV or Excel.

## Country page

See [Ivory Coast](../countries/ivory-coast.md) for ITS tax brackets and the 20% standard deduction rule.
