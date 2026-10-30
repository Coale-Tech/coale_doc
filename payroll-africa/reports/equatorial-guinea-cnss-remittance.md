---
title: Equatorial Guinea CNSS Remittance
order: 300
---

The **Equatorial Guinea CNSS Remittance** report lists monthly social security contributions due to the Caja de Seguridad Social (CNSS) of Equatorial Guinea for each employee, capped at eight times the minimum wage.

![Equatorial Guinea CNSS Remittance report — no employees in sandbox](../images/equatorial-guinea-cnss-remittance-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the Equatorial Guinea entity. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay`. |
| CNSS Employee | `cnss_emp` | Currency | Salary component `CNSS Employee`. |
| CNSS Employer | `cnss_empr` | Currency | Salary component `CNSS Employer` (statistical). |

A totals row sums all currency columns.

## Calculation

```
ceiling = minimum_wage × 8  (minimum_wage default XAF 150,000/month)
contribution_base = min(gross_pay, ceiling)

CNSS Employee = contribution_base × cnss_employee_rate  (default 4.5 %)
CNSS Employer = contribution_base × cnss_employer_rate  (default 21.5 %)
```

The `EquatorialGuineaCalculator` (source: `payroll_africa/calculators/equatorial_guinea.py`) also computes Work Protection Fund (WPF) contributions (employee 0.5 %, employer 1 %) on the same capped base; those are not shown here. All rates and the minimum wage are configurable in **Equatorial Guinea Payroll Settings**.

## Export and scheduling

Export to Excel for the CNSS monthly declaration.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Equatorial Guinea country page](../countries/equatorial-guinea.md)
- [Equatorial Guinea PIT Return](equatorial-guinea-pit-return.md)
