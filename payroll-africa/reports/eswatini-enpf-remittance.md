---
title: Eswatini ENPF Remittance
order: 340
---

The **Eswatini ENPF Remittance** report lists monthly contributions due to the Eswatini National Provident Fund (ENPF) for each employee, together with the employer Skills Development Levy (SDL). It is used to complete the monthly ENPF contribution schedule submitted to the ENPF.

## Registration

Registered under the **Payroll Africa** module at `payroll_africa/payroll_africa/payroll_africa/report/eswatini_enpf_remittance/`. Script Report. Roles: **HR User**, **HR Manager**.

> **Note:** The JavaScript filter file queries the `Company` DocType using `country: "Swaziland"` (the country's pre-2018 ISO name, still used in ERPNext's `tabCountry` table). If your Eswatini Company record shows `country = "Eswatini"`, the company dropdown auto-select on report load will not fire. Verify the Company record's Country field value and update it to match the entry in **tabCountry** if needed.

![Eswatini ENPF Remittance report — no employees in sandbox](../images/eswatini-enpf-remittance-01-report.png)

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
| ENPF Employee | `enpf_emp` | Currency | Salary component `ENPF Employee`. |
| ENPF Employer | `enpf_empr` | Currency | Salary component `ENPF Employer` (statistical). |
| Skills Development Levy | `sdl` | Currency | Salary component `Skills Development Levy` (statistical — employer-only). |

A totals row sums all currency columns.

## Calculation

```
ENPF monthly cap = enpf_cap_total / 2   (cap_total default SZL 400 → SZL 200 per side, 2025)
contribution     = gross_pay × enpf_rate  (default 5 %)

ENPF Employee = min(contribution, SZL 200)
ENPF Employer = min(contribution, SZL 200)

Skills Development Levy = gross_pay × sdl_rate  (default 1 %)
```

The `EswatiniCalculator` (source: `payroll_africa/calculators/eswatini.py`) applies the per-side cap. The cap increases annually: SZL 200/side in 2025, SZL 215/side in 2026, SZL 230/side in 2027 as per ENPF schedule. The cap total is configurable in **Eswatini Payroll Settings** (`enpf_cap_total`).

## Export and scheduling

Export to Excel for the ENPF monthly contribution schedule. Tax year: 1 July – 30 June.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Eswatini country page](../countries/eswatini.md)
- [Eswatini PAYE Return](eswatini-paye-return.md)
