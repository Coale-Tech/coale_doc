---
title: Liberia PAYE Return
order: 190
---

The **Liberia PAYE Return** report lists each employee's gross pay, PAYE income tax, and NASSCorp employee contribution for the selected period. Used to prepare the monthly PAYE return for the Liberia Revenue Authority (LRA).

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/liberia_paye_return/`. Script Report. Roles: **HR User**, **HR Manager**.

> **Note:** No JavaScript filter file is defined.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | No | Restrict to a Liberia company. |
| From Date | `from_date` | Date | No | Earliest slip start date. |
| To Date | `to_date` | Date | No | Latest slip end date. |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` from the salary slip header. |
| PAYE | `paye` | Currency | PAYE income tax deducted on the slip. |
| NASSCorp Employee | `nasscorp_emp` | Currency | Employee NASSCorp contribution deducted on the slip. |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) then calls `fetch_component_amounts()` for:

```
PAYE              → paye
NASSCorp Employee → nasscorp_emp
```

## Screenshot

![Liberia PAYE Return report](../images/liberia-paye-return-01-report.png)

> No Liberia employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** for CSV or Excel.

## Country page

See [Liberia](../countries/liberia.md) for PAYE tax bands and NASSCorp rates.
