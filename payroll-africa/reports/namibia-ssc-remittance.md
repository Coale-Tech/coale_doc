---
title: Namibia SSC Remittance
order: 740
---

The **Namibia SSC Remittance** report lists each employee's Social Security Commission (SSC) contributions, Vocational Education and Training (VET) levy, and Employees Compensation Fund (ECF) amounts for the selected period. Used to prepare the monthly SSC remittance schedule.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/namibia_ssc_remittance/`. Also present in the legacy directory (`payroll_africa/payroll_africa/report/namibia_ssc_remittance/`); the module-level copy is the registered version. Script Report. Roles: **HR User**, **HR Manager**.

> **Note:** No JavaScript filter file is defined.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | No | Restrict to a Namibia company. |
| From Date | `from_date` | Date | No | Earliest slip start date. |
| To Date | `to_date` | Date | No | Latest slip end date. |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| SSC Employee (0.9%) | `ssc_employee` | Currency | Employee Social Security contribution (`Social Security Employee`). |
| SSC Employer (0.9%) | `ssc_employer` | Currency | Employer Social Security contribution (`Social Security Employer`). |
| VET Levy (1%) | `vet_levy` | Currency | Vocational Education and Training levy (`VET Levy`). |
| ECF | `ecf` | Currency | Employees Compensation Fund contribution (`Employees Compensation`). |
| Total SSC | `total_ssc` | Currency | `ssc_employee + ssc_employer + vet_levy + ecf`, computed in Python. |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) with `standard_slip_conditions`, then calls `fetch_component_amounts()` for:

```
Social Security Employee → ssc_employee
Social Security Employer → ssc_employer
VET Levy                 → vet_levy
Employees Compensation   → ecf
```

`total_ssc = ssc_employee + ssc_employer + vet_levy + ecf` is computed in Python per row. The column labels include the statutory rates (0.9% each for employee and employer; 1% for VET Levy) but the actual computed amounts come from the salary slip components set by the Namibia calculator. The ECF contribution rate depends on the employee's occupational risk classification.

## Screenshot

![Namibia SSC Remittance report](../images/namibia-ssc-remittance-01-report.png)

> No Namibia employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** for CSV or Excel. Remit SSC contributions by the 20th of the following month.

## Country page

See [Namibia](../countries/namibia.md) for SSC contribution rates, VET levy details, ECF risk classes, and NamRA submission rules.
