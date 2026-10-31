---
title: Mali PIT Return
order: 630
---

The **Mali PIT Return** report lists each employee's gross pay, personal income tax (PIT), and INSS employee pension contribution for the selected period in Mali. Used to prepare the monthly PIT declaration for the Direction Nationale des Impôts.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/mali_pit_return/`. Script Report. Roles: **HR User**, **HR Manager**.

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
| PIT | `pit` | Currency | Personal income tax deducted on the slip. |
| INSS Employee | `inss_emp` | Currency | Employee pension contribution (`INSS Pension Employee`). |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) then calls `fetch_component_amounts()` for:

```
PIT                  → pit
INSS Pension Employee → inss_emp
```

## Screenshot

![Mali PIT Return report](../images/mali-pit-return-01-report.png)

> No Mali employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** for CSV or Excel.

## Country page

See [Mali](../countries/mali.md) for PIT tax brackets and INPS pension rates.
