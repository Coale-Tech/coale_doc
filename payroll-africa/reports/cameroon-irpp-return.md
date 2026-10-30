---
title: Cameroon IRPP Return
order: 160
---

The **Cameroon IRPP Return** report lists the personal income tax (IRPP — Impôt sur le Revenu des Personnes Physiques) withheld per employee for monthly remittance to Cameroon's Direction Générale des Impôts (DGI). It shows gross pay, the IRPP withheld, and the CNPS employee deduction used to compute the taxable base.

![Cameroon IRPP Return report — no employees in sandbox](../images/cameroon-irpp-return-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the Cameroon entity. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay`. |
| PIT | `pit` | Currency | Salary component `PIT` — IRPP withheld. |
| CNPS Employee | `cnps_emp` | Currency | Salary component `CNPS Pension Employee` — shown for tie-out. |

A totals row sums all currency columns.

## Calculation

```
1. Annual gross = gross_pay × 12
2. Annual CNPS employee = CNPS Pension Employee × 12
3. net_of_cnps = annual_gross − annual_cnps
4. professional_abatement = net_of_cnps × professional_abatement_rate  (default 30 %)
5. standard_deduction = standard_deduction setting  (default XAF 500,000)
6. taxable_annual = net_of_cnps − professional_abatement − standard_deduction
   (rounded down to nearest XAF 1,000)

IRPP annual bands (XAF) + 10 % CAC surcharge (effective rates):
  0 − 2,000,000      : 10 % (11 % effective)
  2,000,001 − 3,000,000: 15 % (16.5 % effective)
  3,000,001 − 5,000,000: 25 % (27.5 % effective)
  > 5,000,000        : 35 % (38.5 % effective)

PIT = IRPP_annual / 12   (only if gross_pay ≥ pit_exemption_monthly, default XAF 62,000)
```

The `CameroonCalculator` (source: `payroll_africa/calculators/cameroon.py`) applies the CAC surcharge to each band. The exemption threshold, abatement rate, standard deduction, and CAC rate are all configurable in **Cameroon Payroll Settings**.

## Export and scheduling

Export to Excel for DGI monthly IRPP declaration (Form DSF).

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Cameroon country page](../countries/cameroon.md)
- [Cameroon CNPS Remittance](cameroon-cnps-remittance.md)
