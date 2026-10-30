---
title: Burkina Faso PIT Return
order: 120
---

The **Burkina Faso PIT Return** report lists the Income Tax on Wages and Salaries (IUTS — Impôt Unique sur les Traitements et Salaires) withheld per employee for remittance to Burkina Faso's DGI.

![Burkina Faso PIT Return report — no employees in sandbox](../images/burkina-faso-pit-return-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the Burkina Faso entity. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay`. |
| PIT | `pit` | Currency | Salary component `PIT` — IUTS withheld. |
| CNSS Employee | `cnss_emp` | Currency | Salary component `CNSS Pension Employee` — shown for tie-out. |

A totals row sums all currency columns.

## Calculation

```
taxable = gross_pay − CNSS Pension Employee − AMO Health Employee

Monthly IUTS bands (XOF):
  ≤ 30,000         : 0 %
  30,001 − 50,000  : 12.1 %
  50,001 − 80,000  : 13.9 %
  80,001 − 120,000 : 15.7 %
  120,001 − 170,000: 18.4 %
  170,001 − 250,000: 21.7 %
  > 250,000        : 25 %

PIT = IUTS applied to taxable income using monthly progressive bands
```

The `BurkinaFasoCalculator` (source: `payroll_africa/calculators/burkina_faso.py`) applies monthly bands directly (not annualised). The threshold (default XOF 30,000/month) is configurable in **Burkina Faso Payroll Settings**.

## Export and scheduling

Export to Excel for DGI monthly IUTS declaration.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Burkina Faso country page](../countries/burkina-faso.md)
- [Burkina Faso CNSS Remittance](burkina-faso-cnss-remittance.md)
