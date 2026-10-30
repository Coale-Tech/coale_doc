---
title: DRC Unified Declaration
order: 270
---

The **DRC Unified Declaration** report consolidates all statutory employer obligations in the Democratic Republic of Congo (DRC) into one row per employee. It covers the full INSS social security suite (pension employee/employer, occupational risks, family benefits), the INPP professional training levy, the ONEM employment fund, and the IPR personal income tax. Employers use this output to complete the monthly DIJE (Déclaration Individuelle des Jours et Éléments de Rémunération) submitted to the Institut National de Sécurité Sociale (INSS).

![DRC Unified Declaration for the sample DRC company, March 2026](../images/drc-unified-declaration-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the DRC entity. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| National ID | `cd_national_id` | Data | DRC national identity number from `tabEmployee.cd_national_id`. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay`. |
| INSS Employee (5%) | `inss_employee` | Currency | Salary component `INSS Pension Employee CD` — employee pension share. |
| Prof. Expenses (20%) | `prof_expenses` | Currency | Calculated: `(gross_pay − inss_employee) × 20 %`. Professional expense deduction. |
| Taxable Remuneration | `taxable_remuneration` | Currency | `(gross_pay − inss_employee) − prof_expenses`. |
| IPR Tax | `ipr_tax` | Currency | Salary component `PAYE CD` — Impôt Professionnel sur les Revenus (IPR). |
| INSS Employer (5%) | `inss_employer` | Currency | Salary component `INSS Pension Employer CD` (statistical). |
| Occ. Risks (1.5%) | `inss_occ_risks` | Currency | Salary component `INSS Occupational Risks CD` (statistical). |
| Family Benefits (6.5%) | `inss_family` | Currency | Salary component `INSS Family Benefits CD` (statistical). |
| INPP (1%) | `inpp` | Currency | Salary component `INPP CD` (statistical). |
| ONEM (0.2%) | `onem` | Currency | Salary component `ONEM CD` (statistical). |

A totals row sums all currency columns.

## Calculation

```
INSS Pension Employee CD  = gross_pay × inss_pension_employee_rate  (configurable)
INSS Pension Employer CD  = gross_pay × inss_pension_employer_rate  (configurable)
INSS Occupational Risks CD= gross_pay × inss_occupational_risks_rate (configurable)
INSS Family Benefits CD   = gross_pay × inss_family_benefits_rate    (configurable)
INPP CD                   = gross_pay × inpp_rate                    (configurable)
ONEM CD                   = gross_pay × onem_rate                    (configurable)

prof_expenses        = (gross_pay − INSS Pension Employee CD) × 0.20
taxable_remuneration = (gross_pay − INSS Pension Employee CD) − prof_expenses

IPR (PAYE CD) is computed via the HRMS Income Tax Slab mechanism on taxable_remuneration.
```

All statutory rates are configurable in **DRC Payroll Settings** (`drc_payroll_settings`). The 20 % professional expense deduction is hardcoded in the report source; it is not overridable from settings.

## Export and scheduling

Export to Excel for the monthly DIJE filing with INSS. The DRC INSS declaration is due by the 15th of the following month.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [DR Congo country page](../countries/drc.md)
