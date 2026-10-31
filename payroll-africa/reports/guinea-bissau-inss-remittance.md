---
title: Guinea-Bissau INSS Remittance
order: 460
---

The **Guinea-Bissau INSS Remittance** report lists submitted salary slips showing employee and employer Instituto Nacional de Seguridade Social (INSS) contributions. Payroll administrators use it to prepare the monthly INSS payment schedule for the Ministry of Finance.

## Registration

Registered under the **Payroll Africa** module at `payroll_africa/payroll_africa/payroll_africa/report/guinea_bissau_inss_remittance/`. Script Report. Roles: **HR User**, **HR Manager**.

> **Note:** No JavaScript filter file is defined. The report runs across all companies and dates unless filters are supplied programmatically.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | No | Restrict to a Guinea-Bissau company. |
| From Date | `from_date` | Date | No | Earliest slip start date. |
| To Date | `to_date` | Date | No | Latest slip end date. |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` from the salary slip header. |
| INSS Employee | `inss_emp` | Currency | Employee INSS contribution deducted on the slip. |
| INSS Employer | `inss_empr` | Currency | Employer INSS contribution on the slip. |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) with `standard_slip_conditions`, then calls `fetch_component_amounts()` for:

```
INSS Employee → salary_component = 'INSS Employee'
INSS Employer → salary_component = 'INSS Employer'
```

Both looked up in `tabSalary Detail` with `parentfield IN ('deductions', 'employer_contributions')`.

## Screenshot

![Guinea-Bissau INSS Remittance report](../images/guinea-bissau-inss-remittance-01-report.png)

> The sample site has no Guinea-Bissau employees; INSS columns show 0.00. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** to download CSV or Excel. Schedule via **Report Subscription** for monthly delivery.

## Country page

See [Guinea-Bissau](../countries/guinea-bissau.md) for INSS rates and thresholds.
