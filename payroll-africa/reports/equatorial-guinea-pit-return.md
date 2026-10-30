---
title: Equatorial Guinea PIT Return
order: 310
---

The **Equatorial Guinea PIT Return** report lists the personal income tax withheld per employee for monthly remittance to the Dirección General de Impuestos.

![Equatorial Guinea PIT Return report — no employees in sandbox](../images/equatorial-guinea-pit-return-01-report.png)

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
| PIT | `pit` | Currency | Salary component `PIT` — income tax withheld. |
| CNSS Employee | `cnss_emp` | Currency | Salary component `CNSS Employee` — shown for tie-out. |

A totals row sums all currency columns.

## Calculation

```
taxable = gross_pay − CNSS Employee − WPF Employee

Annual income = taxable × 12
Annual PIT bands (XAF):
  0 − 1,000,000       : 0 %
  1,000,001 − 3,000,000: 10 %
  3,000,001 − 6,000,000: 15 %
  6,000,001 − 10,000,000: 20 %
  > 10,000,000        : 25 %

PIT = annual_PIT / 12
```

The `EquatorialGuineaCalculator` (source: `payroll_africa/calculators/equatorial_guinea.py`) annualises taxable income and divides by 12. Rates are configurable in **Equatorial Guinea Payroll Settings**.

## Export and scheduling

Export to Excel for income tax monthly declaration.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Equatorial Guinea country page](../countries/equatorial-guinea.md)
- [Equatorial Guinea CNSS Remittance](equatorial-guinea-cnss-remittance.md)
