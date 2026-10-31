---
title: Cabo Verde IRPC Return
order: 120
---

The **Cabo Verde IRPC Return** report lists the personal income tax (IRPC — Imposto sobre o Rendimento das Pessoas Colectivas; for employment, the withholding is commonly called IRPS/IRPC category A) withheld per employee for remittance to Cabo Verde's Direcção Nacional de Receitas do Estado.

![Cabo Verde IRPC Return report — no employees in sandbox](../images/cabo-verde-irpc-return-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the Cabo Verde entity. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay`. |
| PIT | `pit` | Currency | Salary component `PIT` — income tax withheld. |
| INPS Employee | `inps_emp` | Currency | Salary component `INPS Employee` — shown for tie-out. |

A totals row sums all currency columns.

## Calculation

```
taxable = gross_pay − INPS Employee

Annual income = taxable × 12
Annual PIT bands (CVE):
  0 − 220,000        : 0 %
  220,001 − 960,000  : 16.5 %
  960,001 − 1,800,000: 23.1 %
  > 1,800,000        : 27.5 %

PIT = annual_PIT / 12
```

The `CaboVerdeCalculator` (source: `payroll_africa/calculators/cabo_verde.py`) annualises the taxable monthly income, applies progressive bands, and divides by 12. Rates are configurable in **Cabo Verde Payroll Settings**.

## Export and scheduling

Export to Excel for income tax withholding declaration.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Cabo Verde country page](../countries/cabo-verde.md)
- [Cabo Verde INPS Remittance](cabo-verde-inps-remittance.md)
