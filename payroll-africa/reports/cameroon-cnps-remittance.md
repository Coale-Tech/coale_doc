---
title: Cameroon CNPS Remittance
order: 130
---

The **Cameroon CNPS Remittance** report lists monthly contributions due to the Caisse Nationale de Prévoyance Sociale (CNPS) of Cameroon for each employee. It covers the pension contributions for both employee and employer, plus the employer-only family allowances.

![Cameroon CNPS Remittance report — no employees in sandbox](../images/cameroon-cnps-remittance-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the Cameroon entity. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay`. |
| CNPS Employee | `cnps_emp` | Currency | Salary component `CNPS Pension Employee` — employee pension share. |
| CNPS Employer | `cnps_empr` | Currency | Salary component `CNPS Pension Employer` — employer pension share (statistical). |
| Family Allowances | `family_allow` | Currency | Salary component `CNPS Family Allowances` — employer-only (statistical). |

A totals row sums all currency columns.

## Calculation

```
CNPS ceiling      = cnps_ceiling setting  (default XAF 750,000/month)
contribution_base = min(gross_pay, CNPS ceiling)

CNPS Pension Employee   = contribution_base × cnps_pension_employee_rate  (default 4.2 %)
CNPS Pension Employer   = contribution_base × cnps_pension_employer_rate  (default 4.2 %)
CNPS Family Allowances  = contribution_base × family_allowances_rate       (default 7 %)
```

The `CameroonCalculator` (source: `payroll_africa/calculators/cameroon.py`) also computes Work Injury Insurance (1.75–5 % by risk class, uncapped), CFC Housing Fund employee/employer, FNE Employment Fund, PIT (IRPP), CRTV Royalty and Taxe Communale — none of which appear in this report.

All rates and the CNPS ceiling are configurable in **Cameroon Payroll Settings**.

## Export and scheduling

Export to Excel for the CNPS quarterly or monthly declaration. CNPS contributions are due by the 15th of the following month.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Cameroon country page](../countries/cameroon.md)
- [Cameroon IRPP Return](cameroon-irpp-return.md)
