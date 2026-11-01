---
title: Madagascar CNaPS Remittance
order: 600
---

The **Madagascar CNaPS Remittance** report lists social contribution components payable to the Caisse Nationale de Prévoyance Sociale (CNaPS) for the selected period in Madagascar. It covers retirement (employee 1% and employer 13%), health insurance (employee 1% and employer 5%), and the FMFP training fund (1%). Used to prepare the monthly CNaPS bulletin de cotisation.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/madagascar_cnaps_remittance/` (single `p` — CNaPS). A legacy directory `madagascar_cnapps_remittance/` (double `p`) also exists but is not the live registered module. Script Report. Roles: **HR User**, **HR Manager**.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | No | Restrict to a Madagascar company. |
| From Date | `from_date` | Date | No | Earliest slip start date. |
| To Date | `to_date` | Date | No | Latest slip end date. |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| CNaPS Employee (1%) | `cnaps_employee` | Currency | Employee retirement contribution (`CNaPS Employee`). |
| CNaPS Employer (13%) | `cnaps_employer` | Currency | Employer retirement contribution (`CNaPS Employer`). |
| Health Employee (1%) | `health_employee` | Currency | Employee health insurance (`Health Insurance Employee`). |
| Health Employer (5%) | `health_employer` | Currency | Employer health insurance (`Health Insurance Employer`). |
| FMFP Training Fund (1%) | `fmfp` | Currency | Employer vocational training fund (`FMFP Training Fund`). |
| Total CNaPS | `total_cnaps` | Currency | Sum of all above, computed in Python. |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) then calls `fetch_component_amounts()` for:

```
CNaPS Employee          → cnaps_employee
CNaPS Employer          → cnaps_employer
Health Insurance Employee → health_employee
Health Insurance Employer → health_employer
FMFP Training Fund      → fmfp
```

`total_cnaps = cnaps_employee + cnaps_employer + health_employee + health_employer + fmfp` computed per row. The query does not select `gross_pay`.

## Screenshot

![Madagascar CNaPS Remittance report](../images/madagascar-cnapps-remittance-01-report.png)

> No Madagascar employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** for CSV or Excel.

## Country page

See [Madagascar](../countries/madagascar.md) for CNaPS rates, health insurance contribution rates, and FMFP details.
