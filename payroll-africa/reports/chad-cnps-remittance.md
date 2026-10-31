---
title: Chad CNPS Remittance
order: 170
---

The **Chad CNPS Remittance** report lists monthly contributions due to the Caisse Nationale de Prévoyance Sociale (CNPS) of Chad for each employee. It covers pension contributions for both employee and employer, and the employer-only family allowances.

![Chad CNPS Remittance report — no employees in sandbox](../images/chad-cnps-remittance-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the Chad entity. |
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
ceiling = minimum_wage × 8  (minimum_wage default XAF 75,000/month)
contribution_base = min(gross_pay, ceiling)

CNPS Pension Employee  = contribution_base × cnps_pension_employee_rate  (default 3.5 %)
CNPS Pension Employer  = contribution_base × cnps_pension_employer_rate  (default 7 %)
CNPS Family Allowances = contribution_base × cnps_family_rate             (default 7.5 %)
```

The `ChadCalculator` (source: `payroll_africa/calculators/chad.py`) also computes Work Injury Insurance (2–5 % employer-only, uncapped by risk class). All rates and the minimum wage are configurable in **Chad Payroll Settings**.

## Export and scheduling

Export to Excel for the CNPS monthly declaration.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Chad country page](../countries/chad.md)
- [Chad PIT Return](chad-pit-return.md)
