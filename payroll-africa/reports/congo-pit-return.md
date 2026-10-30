---
title: Congo PIT Return
order: 240
---

The **Congo PIT Return** report lists personal income tax withheld per employee in the Republic of Congo (Congo-Brazzaville) for monthly remittance to the Direction Générale des Impôts et des Domaines.

![Congo PIT Return report — no employees in sandbox](../images/congo-pit-return-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the Congo entity. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay`. |
| PIT | `pit` | Currency | Salary component `PIT` — income tax withheld. |

A totals row sums all currency columns.

## Calculation

```
Annual income = gross_pay × 12
Annual PIT bands (XAF):
  0 − 900,000        : 0 %
  900,001 − 2,400,000: 5 %
  2,400,001 − 6,000,000: 10 %
  6,000,001 − 12,000,000: 15 %
  12,000,001 − 24,000,000: 25 %
  > 24,000,000       : 35 %

PIT = annual_PIT / 12
```

The `CongoCalculator` (source: `payroll_africa/calculators/congo.py`) applies annual bands to gross pay (before social security deductions, as per Congo's tax code). Rates are configurable in **Congo Payroll Settings**.

## Export and scheduling

Export to Excel for income tax monthly declaration.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Congo country page](../countries/congo.md)
- [Congo CNSS Remittance](congo-cnss-remittance.md)
