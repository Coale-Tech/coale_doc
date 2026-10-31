---
title: CAR PIT Return
order: 160
---

The **CAR PIT Return** report lists the personal income tax withheld per employee in the Central African Republic for monthly remittance to the tax authority.

![CAR PIT Return report — no employees in sandbox](../images/car-pit-return-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the CAR entity. |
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
Annual PIT bands (XAF):
  0 − 600,000       : 0 %
  600,001 − 1,800,000: 10 %
  1,800,001 − 3,600,000: 20 %
  > 3,600,000       : 30 %

PIT = annual_PIT / 12
```

The `CentralAfricanRepublicCalculator` (source: `payroll_africa/calculators/central_african_republic.py`) annualises taxable income and divides by 12. Rates are configurable in **Central African Republic Payroll Settings**.

> **Unverified:** CAR income tax rates are derived from best-available statutory references. Verify against the current CGI (Code Général des Impôts) before filing.

## Export and scheduling

Export to Excel for income tax monthly declaration.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Central African Republic country page](../countries/central-african-republic.md)
- [CAR CNSS Remittance](car-cnss-remittance.md)
