---
title: Comoros PIT Return
order: 200
---

The **Comoros PIT Return** report lists the personal income tax withheld per employee in the Comoros for monthly remittance to the Direction Générale des Finances.

![Comoros PIT Return report — no employees in sandbox](../images/comoros-pit-return-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the Comoros entity. |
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
taxable = gross_pay − CNSS Employee

Annual income = taxable × 12
Annual PIT bands (KMF):
  0 − 360,000       : 0 %
  360,001 − 720,000 : 10 %
  720,001 − 1,440,000: 15 %
  1,440,001 − 2,880,000: 20 %
  > 2,880,000       : 30 %

PIT = annual_PIT / 12
```

The `ComorosCalculator` (source: `payroll_africa/calculators/comoros.py`) annualises taxable income and divides by 12. Rates are configurable in **Comoros Payroll Settings**.

## Export and scheduling

Export to Excel for income tax monthly declaration.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Comoros country page](../countries/comoros.md)
- [Comoros CNSS Remittance](comoros-cnss-remittance.md)
