---
title: AT IRPS Return
order: 40
---

The **AT IRPS Return** report produces Mozambique's personal income tax (IRPS — Imposto sobre o Rendimento das Pessoas Singulares) withholding schedule for submission to the Autoridade Tributária de Moçambique (AT). It shows each employee's gross pay, INSS employee deduction (3 %), taxable income, and IRPS withheld for the payroll period.

![AT IRPS Return for the sample Mozambique company, March 2026](../images/at-irps-return-01-report.png)

The report shows five employees of the sample Mozambique company. The NUIT column is blank because the custom field `mz_nuit` on Employee is not populated in the sandbox.

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Use the Mozambique entity to isolate AT obligations. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| NUIT | `mz_nuit` | Data | Mozambique tax identification number from `tabEmployee.mz_nuit`. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay`. |
| INSS (3%) | `inss_employee` | Currency | Employee INSS contribution (salary component `INSS Employee MZ`). |
| Taxable Income | `taxable_income` | Currency | `gross_pay − inss_employee`. |
| IRPS Withheld | `irps` | Currency | IRPS withheld (salary component `PAYE MZ`). |

A totals row sums all currency columns.

## Calculation

```
INSS Employee MZ = gross_pay × inss_employee_rate   (default 3 %)
taxable_income   = gross_pay − INSS Employee MZ
IRPS             = progressive IRPS slab applied to taxable_income
                   (HRMS income tax slab or MozambiqueCalculator)
```

The `MozambiqueCalculator` produces `INSS Employee MZ` (3 % employee share) and `INSS Employer MZ` (employer statistical component). IRPS is computed via the HRMS income tax slab and stored as `PAYE MZ`. The report batch-fetches both components from `tabSalary Detail`.

## Export and scheduling

Export to Excel for monthly AT filing. Mozambique's IRPS withholding declaration (`Modelo 1`) is due by the 20th of the following month.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Mozambique country page](../countries/mozambique.md)
- [INSS Mozambique Remittance](inss-mozambique-remittance.md) — INSS social security remittance for both employee and employer shares
