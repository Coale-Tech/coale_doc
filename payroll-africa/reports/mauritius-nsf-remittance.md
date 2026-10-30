---
title: Mauritius NSF Remittance
order: 290
---

The **Mauritius NSF Remittance** report lists employee and employer National Savings Fund (NSF) contributions and the Human Resource Development Council (HRDC) training levy for the selected period in Mauritius. Used to prepare the monthly NSF and HRDC remittance to the Mauritius Revenue Authority (MRA).

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/mauritius_nsf_remittance/`. Script Report. Roles: **HR User**, **HR Manager**.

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
| NSF Employee | `nsf_emp` | Currency | Employee NSF contribution (`NSF Employee`). |
| NSF Employer | `nsf_empr` | Currency | Employer NSF contribution (`NSF Employer`). |
| HRDC Levy | `hrdc` | Currency | HRDC training levy (`HRDC Levy`). |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) then calls `fetch_component_amounts()` for:

```
NSF Employee → nsf_emp
NSF Employer → nsf_empr
HRDC Levy    → hrdc
```

## Screenshot

![Mauritius NSF Remittance report](../images/mauritius-nsf-remittance-01-report.png)

> No Mauritius employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** for CSV or Excel. Remit NSF and HRDC by the end of each month.

## Country page

See [Mauritius](../countries/mauritius.md) for NSF contribution rates, HRDC levy thresholds, and MRA submission deadlines.
