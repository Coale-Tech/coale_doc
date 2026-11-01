---
title: Eswatini PAYE Return
order: 350
---

The **Eswatini PAYE Return** report lists Pay As You Earn (PAYE) income tax withheld per employee for monthly remittance to the Eswatini Revenue Service (ERS). It also shows the ENPF employee deduction used to compute the PAYE taxable base.

## Registration

Registered under the **Payroll Africa** module at `payroll_africa/payroll_africa/payroll_africa/report/eswatini_paye_return/`. Script Report. Roles: **HR User**, **HR Manager**.

> **Note:** The JavaScript filter file queries the `Company` DocType using `country: "Swaziland"` (the country's pre-2018 ISO name, still used in ERPNext's `tabCountry` table). If your Eswatini Company record shows `country = "Eswatini"`, the company dropdown auto-select on report load will not fire. Verify the Company record's Country field value matches the entry in **tabCountry**.

![Eswatini PAYE Return report — no employees in sandbox](../images/eswatini-paye-return-01-report.png)

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | Yes | Restrict to the Eswatini entity. Dropdown is pre-filtered to companies with `country = "Swaziland"` via `get_query`; the first matching company auto-selects on load. |
| From Date | `from_date` | Date | Yes | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Yes | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay`. |
| PAYE | `paye` | Currency | Salary component `PAYE` — PAYE withheld. |
| ENPF Employee | `enpf_emp` | Currency | Salary component `ENPF Employee` — shown for tie-out. |

A totals row sums all currency columns.

## Calculation

```
taxable_monthly = gross_pay − ENPF Employee
taxable_annual  = taxable_monthly × 12

Annual PAYE bands (SZL, 2025/2026):
  0 − 100,000      : 20 %
  100,001 − 150,000: 25 % (on excess over 100,000; base SZL 20,000)
  150,001 − 200,000: 30 % (on excess; base SZL 32,500)
  > 200,000        : 33 % (on excess; base SZL 47,500)

Less annual tax rebate: SZL 8,200/year (configurable as tax_rebate_annual)
PAYE = max(annual_PAYE − rebate, 0) / 12
```

The `EswatiniCalculator` (source: `payroll_africa/calculators/eswatini.py`) applies annual graduated rates and the rebate. Rates, rebate, and ENPF cap are configurable in **Eswatini Payroll Settings**. Tax year: 1 July – 30 June.

## Export and scheduling

Export to Excel for the ERS monthly PAYE return.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Eswatini country page](../countries/eswatini.md)
- [Eswatini ENPF Remittance](eswatini-enpf-remittance.md)
