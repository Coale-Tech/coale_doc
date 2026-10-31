---
title: Lesotho PAYE Return
order: 540
---

The **Lesotho PAYE Return** report lists each employee's gross pay and PAYE tax deducted for the selected period. Used to prepare the monthly PAYE remittance to the Lesotho Revenue Authority (LRA).

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/lesotho_paye_return/`. Script Report. Roles: **HR User**, **HR Manager**.

> **Note:** No JavaScript filter file is defined. The report runs across all companies and dates unless filters are supplied programmatically.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | No | Restrict to a Lesotho company. |
| From Date | `from_date` | Date | No | Earliest slip start date. |
| To Date | `to_date` | Date | No | Latest slip end date. |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` from the salary slip header. |
| PAYE | `paye` | Currency | PAYE tax deducted on the slip (`PAYE` component). |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) with `standard_slip_conditions`, then calls `fetch_component_amounts()` for:

```
PAYE → paye
```

## Screenshot

![Lesotho PAYE Return report](../images/lesotho-paye-return-01-report.png)

> No Lesotho employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** for CSV or Excel.

## Country page

See [Lesotho](../countries/lesotho.md) for PAYE tax bands and statutory references.
