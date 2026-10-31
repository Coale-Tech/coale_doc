---
title: Mauritania PIT Return
order: 650
---

The **Mauritania PIT Return** report lists each employee's gross pay, personal income tax (PIT), and CNSS employee contribution for the selected period. Used to prepare the monthly income tax declaration for the Direction Générale des Impôts.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/mauritania_pit_return/`. Script Report. Roles: **HR User**, **HR Manager**.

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
| PIT | `pit` | Currency | Personal income tax deducted on the slip. |
| CNSS Employee | `cnss_emp` | Currency | Employee CNSS contribution deducted on the slip. |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) then calls `fetch_component_amounts()` for:

```
PIT          → pit
CNSS Employee → cnss_emp
```

## Screenshot

![Mauritania PIT Return report](../images/mauritania-pit-return-01-report.png)

> No Mauritania employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** for CSV or Excel.

## Country page

See [Mauritania](../countries/mauritania.md) for PIT tax brackets and CNSS deduction rules.
