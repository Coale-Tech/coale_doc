---
title: Djibouti IRPP Return
order: 250
---

The **Djibouti IRPP Return** report lists the personal income tax (IRPP — Impôt sur le Revenu des Personnes Physiques) withheld per employee in Djibouti for monthly remittance to the Direction des Impôts.

![Djibouti IRPP Return report — no employees in sandbox](../images/djibouti-irpp-return-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the Djibouti entity. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay`. |
| PIT | `pit` | Currency | Salary component `PIT` — IRPP withheld. |
| CNSS Employee | `cnss_emp` | Currency | Salary component `CNSS Employee` — shown for tie-out. |

A totals row sums all currency columns.

## Calculation

```
taxable = gross_pay − CNSS Employee

Annual income = taxable × 12
Annual PIT bands (DJF):
  0 − 240,000       : 0 %
  240,001 − 600,000 : 10 %
  600,001 − 1,200,000: 20 %
  > 1,200,000       : 30 %

PIT = annual_PIT / 12
```

The `DjiboutiCalculator` (source: `payroll_africa/calculators/djibouti.py`) annualises taxable income and divides by 12. Rates are configurable in **Djibouti Payroll Settings**.

## Export and scheduling

Export to Excel for income tax monthly declaration.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Djibouti country page](../countries/djibouti.md)
- [Djibouti CNSS Remittance](djibouti-cnss-remittance.md)
