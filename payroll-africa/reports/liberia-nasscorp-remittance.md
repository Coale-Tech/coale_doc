---
title: Liberia NASSCorp Remittance
order: 550
---

The **Liberia NASSCorp Remittance** report lists employee and employer National Social Security and Welfare Corporation (NASSCorp) contributions for the selected period. Used to prepare the monthly NASSCorp schedule submitted to the social security office.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/liberia_nasscorp_remittance/`. Script Report. Roles: **HR User**, **HR Manager**.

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
| NASSCorp Employee | `nasscorp_emp` | Currency | Employee NASSCorp contribution (`NASSCorp Employee`). |
| NASSCorp Employer | `nasscorp_empr` | Currency | Employer NASSCorp contribution (`NASSCorp Employer`). |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) then calls `fetch_component_amounts()` for:

```
NASSCorp Employee → nasscorp_emp
NASSCorp Employer → nasscorp_empr
```

## Screenshot

![Liberia NASSCorp Remittance report](../images/liberia-nasscorp-remittance-01-report.png)

> No Liberia employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** for CSV or Excel.

## Country page

See [Liberia](../countries/liberia.md) for NASSCorp rates and statutory references.
