---
title: Algeria PIT Return
order: 30
---

The **Algeria PIT Return** report lists the personal income tax (IRG — Impôt sur le Revenu Global) withheld per employee for monthly remittance to Algeria's Direction Générale des Impôts (DGI). It shows gross pay, the IRG withheld, and the CNAS employee deduction that was used as a pre-tax offset.

![Algeria PIT Return report — no employees in sandbox](../images/algeria-pit-return-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the Algeria entity. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay`. |
| PIT | `pit` | Currency | Salary component `PIT` — IRG withheld for the period. |
| CNAS Employee | `cnas_employee` | Currency | Salary component `CNAS Employee` — shown for tie-out (deducted from gross before computing IRG taxable base). |

A totals row sums all currency columns.

## Calculation

```
CNAS Employee   = gross_pay × 9 %   (deductible from gross)
taxable_monthly = gross_pay − CNAS Employee
taxable_annual  = taxable_monthly × 12

IRG annual bands (DZD):
  0 − 240,000      : 0 %
  240,001 − 480,000: 23 %
  480,001 − 960,000: 27 %
  960,001 − 1,920,000: 30 %
  1,920,001 − 3,840,000: 33 %
  Over 3,840,000   : 35 %

PIT = IRG_annual / 12
```

The `AlgeriaCalculator` (source: `payroll_africa/calculators/algeria.py`) applies the bands to annual income; the monthly instalment is stored as salary component `PIT`. Rates and bands are configurable in **Algeria Payroll Settings**.

## Export and scheduling

Export to Excel for DGI G50 monthly filing. IRG withheld is due by the 20th of the following month.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Algeria country page](../countries/algeria.md)
- [Algeria CNAS Remittance](algeria-cnas-remittance.md)
