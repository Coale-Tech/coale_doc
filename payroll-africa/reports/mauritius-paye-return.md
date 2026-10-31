---
title: Mauritius PAYE Return
order: 670
---

The **Mauritius PAYE Return** report lists each employee's gross pay, PAYE tax, CSG (Contribution Sociale Généralisée), and NSF employee contribution for the selected period. Used to complete the monthly PAYE return (form MRA/IT3A) for the Mauritius Revenue Authority.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/mauritius_paye_return/`. Script Report. Roles: **HR User**, **HR Manager**.

> **Note:** No JavaScript filter file is defined.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | No | Restrict to a Mauritius company. |
| From Date | `from_date` | Date | No | Earliest slip start date. |
| To Date | `to_date` | Date | No | Latest slip end date. |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` from the salary slip header. |
| PAYE | `paye` | Currency | PAYE income tax deducted on the slip. |
| CSG | `csg` | Currency | Contribution Sociale Généralisée deducted on the slip. |
| NSF Employee | `nsf_emp` | Currency | Employee NSF contribution deducted on the slip. |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) then calls `fetch_component_amounts()` for:

```
PAYE        → paye
CSG         → csg
NSF Employee → nsf_emp
```

## Screenshot

![Mauritius PAYE Return report](../images/mauritius-paye-return-01-report.png)

> No Mauritius employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** for CSV or Excel. File monthly with MRA.

## Country page

See [Mauritius](../countries/mauritius.md) for PAYE tax bands, CSG rates, and NSF contribution rules.
