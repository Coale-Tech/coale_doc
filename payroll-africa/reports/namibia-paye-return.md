---
title: Namibia PAYE Return
order: 360
---

The **Namibia PAYE Return** report lists each employee's gross pay and PAYE income tax deducted for the selected period in Namibia. Used to prepare the monthly PAYE remittance to the Namibia Revenue Agency (NamRA).

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/namibia_paye_return/`. Also present in the legacy directory (`payroll_africa/payroll_africa/report/namibia_paye_return/`); the module-level copy is the registered version. Script Report. Roles: **HR User**, **HR Manager**.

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
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` from the salary slip header. |
| PAYE | `paye` | Currency | PAYE income tax deducted on the slip (`PAYE` salary component). |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) with `standard_slip_conditions`, then calls `fetch_component_amounts()` for:

```
PAYE → paye
```

Namibia uses a progressive PAYE schedule applied to annual taxable income. The Namibia calculator annualises the monthly gross, applies the slab, and divides by 12 to get the monthly PAYE deduction stored on the slip.

## Screenshot

![Namibia PAYE Return report](../images/namibia-paye-return-01-report.png)

> No Namibia employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** for CSV or Excel. File with NamRA by the 20th of the following month.

## Country page

See [Namibia](../countries/namibia.md) for PAYE tax bands, thresholds, and NamRA submission rules.
