---
title: Libya SSF Remittance
order: 580
---

The **Libya SSF Remittance** report lists employee and employer Social Security Fund (SSF) contributions for the selected period in Libya. Used to prepare the monthly SSF payment schedule.

**Note:** The Jehad Tax column was removed effective July 2025 following the abolishment of the Jehad Tax on 14 July 2025 (EY Tax News Update 2025-1651). The column no longer appears and the component is no longer fetched. Historical submitted slips that contain a Jehad Tax component are unaffected.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/libya_ssf_remittance/`. Script Report. Roles: **HR User**, **HR Manager**.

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
| SSF Employee | `ssf_emp` | Currency | Employee SSF contribution (`SSF Employee`). |
| SSF Employer | `ssf_empr` | Currency | Employer SSF contribution (`SSF Employer`). |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) then calls `fetch_component_amounts()` for:

```
SSF Employee → ssf_emp
SSF Employer → ssf_empr
```

## Screenshot

![Libya SSF Remittance report](../images/libya-ssf-remittance-01-report.png)

> No Libya employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** for CSV or Excel.

## Country page

See [Libya](../countries/libya.md) for SSF contribution rates and statutory references.
