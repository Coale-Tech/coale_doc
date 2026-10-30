---
title: Guinea PIT Return
order: 100
---

The **Guinea PIT Return** report lists submitted salary slips showing gross pay, personal income tax (PIT), and each employee's INSS pension contribution. Used to complete the monthly income tax declaration for the Direction Nationale des Impôts.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/guinea_pit_return/`. Script Report. Roles: **HR User**, **HR Manager**.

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
| PIT | `pit` | Currency | Personal income tax deducted on the slip. |
| INSS Employee | `inss_emp` | Currency | Employee pension contribution (`INSS Pension Employee`). |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) then calls `fetch_component_amounts()` for:

```
PIT                  → pit
INSS Pension Employee → inss_emp
```

## Screenshot

![Guinea PIT Return report](../images/guinea-pit-return-01-report.png)

> No Guinea employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** to download CSV or Excel.

## Country page

See [Guinea](../countries/guinea.md) for PIT tax brackets and INSS rates.
