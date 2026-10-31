---
title: Benin PIT Return
order: 60
---

The **Benin PIT Return** report lists the income tax (ITS — Impôt sur les Traitements et Salaires) withheld per employee for monthly remittance to Benin's Direction Générale des Impôts (DGI). It shows gross pay, the ITS withheld, and the CNSS employee deduction used as the pre-tax offset.

![Benin PIT Return report — no employees in sandbox](../images/benin-pit-return-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the Benin entity. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay`. |
| PIT | `pit` | Currency | Salary component `PIT` — ITS withheld. |
| CNSS Employee | `cnss_emp` | Currency | Salary component `CNSS Pension Employee` — shown for tie-out. |

A totals row sums all currency columns.

## Calculation

```
CNSS Pension Employee  = contribution_base × 3.6 %  (deductible)
AMO Health Employee    = contribution_base × amo_employee_rate  (deductible)
taxable_monthly        = gross_pay − CNSS_emp − AMO_emp

ITS monthly bands (XOF):
  ≤ 60,000       : 0 %
  60,001 − 150,000 : 10 %
  150,001 − 250,000: 15 %
  250,001 − 500,000: 19 %
  500,001 − 1,000,000: 30 %
  > 1,000,000    : 40 %

PIT = ITS computed from monthly bands
```

The `BeninCalculator` applies monthly progressive bands (not annualised). Rates and the CNSS ceiling are configurable in **Benin Payroll Settings**.

## Export and scheduling

Export to Excel for the DGI monthly ITS declaration.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Benin country page](../countries/benin.md)
- [Benin CNSS Remittance](benin-cnss-remittance.md)
