---
title: Libya PIT Return
order: 200
---

The **Libya PIT Return** report lists each employee's gross pay, personal income tax (PIT), and Social Security Fund (SSF) employee contribution for the selected period. Used to prepare the monthly PIT declaration for the Libyan Tax Authority.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/libya_pit_return/`. Script Report. Roles: **HR User**, **HR Manager**.

> **Note:** No JavaScript filter file is defined.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | No | Restrict to a Libya company. |
| From Date | `from_date` | Date | No | Earliest slip start date. |
| To Date | `to_date` | Date | No | Latest slip end date. |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` from the salary slip header. |
| PIT | `pit` | Currency | Personal income tax deducted on the slip. |
| SSF Employee | `ssf_emp` | Currency | Employee Social Security Fund contribution. |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) then calls `fetch_component_amounts()` for:

```
PIT          → pit
SSF Employee → ssf_emp
```

## Screenshot

![Libya PIT Return report](../images/libya-pit-return-01-report.png)

> No Libya employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** for CSV or Excel.

## Country page

See [Libya](../countries/libya.md) for PIT tax brackets and SSF rates.
