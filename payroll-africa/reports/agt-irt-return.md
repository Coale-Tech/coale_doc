---
title: AGT IRT Return
order: 10
---

The **AGT IRT Return** report produces the per-employee income tax (IRT — Imposto sobre o Rendimento do Trabalho) withholding schedule required by Angola's Administração Geral Tributária (AGT). It shows gross pay, the INSS employee deduction (3 %), the resulting taxable income, and the IRT withheld. Submit this data to AGT via the monthly withholding declaration.

![AGT IRT Return report for the sample Angola company, March 2026](../images/agt-irt-return-01-report.png)

The report contains data for the five employees of the sample Angola company for the March 2026 payroll period. The NIF column is blank because the custom field `ao_nif` on Employee is not yet populated in the sandbox.

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to a specific company. Use the Angola entity to isolate AGT obligations. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| NIF | `ao_nif` | Data | Angola tax identification number from `tabEmployee.ao_nif`. Blank if not set. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` — total gross remuneration for the period. |
| INSS (3%) | `inss_employee` | Currency | Employee INSS contribution (salary component `INSS Employee AO`). |
| Taxable Income | `taxable_income` | Currency | `gross_pay − inss_employee`. Angola's IRT taxable base is gross pay less the INSS employee share. |
| IRT Withheld | `irt` | Currency | IRT withheld (salary component `PAYE AO`). Computed by the Angola income tax slab or the `AngolaCalculator` in the engine. |

A totals row sums all currency columns.

## Calculation

```
INSS Employee AO = gross_pay × inss_employee_rate   (default 3 %)
taxable_income   = gross_pay − INSS Employee AO
IRT              = progressive slab applied to taxable_income
                   (handled by HRMS income tax slab or AngolaCalculator)
```

The calculator (`payroll_africa/calculators/angola.py`) produces `INSS Employee AO` (3 % of gross) and `INSS Employer AO` (employer statistical component, not shown here). IRT is computed via the HRMS income tax slab mechanism and stored as salary component `PAYE AO`.

The report fetches these amounts from `tabSalary Detail` using a single batch query (`fetch_component_amounts`), joining by salary slip name.

## Export and scheduling

Export to Excel for monthly AGT filing. Use **Auto Email Report** to deliver to the payroll accountant by the 10th of the following month.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Angola country page](../countries/angola.md)
- [INSS Angola Remittance](inss-angola-remittance.md) — employer and employee INSS social security remittance
