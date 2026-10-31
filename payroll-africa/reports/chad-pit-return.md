---
title: Chad PIT Return
order: 180
---

The **Chad PIT Return** report lists the personal income tax withheld per employee in Chad for monthly remittance to the Direction Générale des Impôts.

![Chad PIT Return report — no employees in sandbox](../images/chad-pit-return-01-report.png)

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
| PIT | `pit` | Currency | Salary component `PIT` — income tax withheld. |
| CNPS Employee | `cnps_emp` | Currency | Salary component `CNPS Pension Employee` — shown for tie-out. |

A totals row sums all currency columns.

## Calculation

```
taxable = gross_pay − CNPS Pension Employee

Annual income = taxable × 12
Annual PIT bands (XAF):
  0 − 800,000        : 0 %
  800,001 − 6,000,000: 10.5 %
  6,000,001 − 7,500,000: 15 %
  7,500,001 − 9,000,000: 20 %
  9,000,001 − 12,000,000: 25 %
  > 12,000,000       : 30 %

PIT = annual_PIT / 12
```

The `ChadCalculator` (source: `payroll_africa/calculators/chad.py`) annualises taxable income and divides by 12. All rates are configurable in **Chad Payroll Settings**.

## Export and scheduling

Export to Excel for income tax monthly declaration.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Chad country page](../countries/chad.md)
- [Chad CNPS Remittance](chad-cnps-remittance.md)
