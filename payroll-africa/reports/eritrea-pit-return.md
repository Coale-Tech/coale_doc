---
title: Eritrea PIT Return
order: 330
---

The **Eritrea PIT Return** report lists the personal income tax withheld per employee in Eritrea for monthly remittance to the Inland Revenue Division.

![Eritrea PIT Return report — no employees in sandbox](../images/eritrea-pit-return-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the Eritrea entity. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay`. |
| PIT | `pit` | Currency | Salary component `PIT` — income tax withheld. |
| NICE Employee | `nice_emp` | Currency | Salary component `NICE Employee` — shown for tie-out. |

A totals row sums all currency columns.

## Calculation

```
taxable = gross_pay − NICE Employee

Monthly PIT bands (ERN — estimated):
  0 − 800      : 0 %
  801 − 1,000  : 5 %
  1,001 − 1,500: 10 %
  1,501 − 2,000: 15 %
  2,001 − 3,000: 20 %
  > 3,000      : 30 %

PIT computed directly from monthly taxable income (not annualised)
```

> **Unverified:** Eritrea PIT rates are estimates based on limited publicly available sources. The economy is largely closed to independent data. Verify before filing.

## Export and scheduling

Export to Excel for income tax monthly declaration.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Eritrea country page](../countries/eritrea.md)
- [Eritrea NICE Remittance](eritrea-nice-remittance.md)
