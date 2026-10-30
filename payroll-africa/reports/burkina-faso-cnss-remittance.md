---
title: Burkina Faso CNSS Remittance
order: 110
---

The **Burkina Faso CNSS Remittance** report lists monthly social security contributions due to the Caisse Nationale de Sécurité Sociale (CNSS) of Burkina Faso for each employee. It covers both the employee pension share and the employer contribution.

![Burkina Faso CNSS Remittance report — no employees in sandbox](../images/burkina-faso-cnss-remittance-01-report.png)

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
| CNSS Employee | `cnss_emp` | Currency | Salary component `CNSS Pension Employee`. |
| CNSS Employer | `cnss_empr` | Currency | Salary component `CNSS Pension Employer` (statistical). |

A totals row sums all currency columns.

## Calculation

```
CNSS ceiling     = cnss_ceiling setting  (default XOF 800,000/month)
contribution_base = min(gross_pay, CNSS ceiling)

CNSS Pension Employee = contribution_base × cnss_employee_rate  (default 8 %)
CNSS Pension Employer = contribution_base × cnss_employer_rate  (default 17.5 %)
```

The `BurkinaFasoCalculator` (source: `payroll_africa/calculators/burkina_faso.py`) also computes AMO Health Employee (default 2.5 %) and AMO Health Employer (default 2.5 %) on the same capped base. AMO components are not shown in this report. All rates are configurable in **Burkina Faso Payroll Settings**.

## Export and scheduling

Export to Excel for the CNSS monthly declaration. Contributions are due by the end of the following month.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Burkina Faso country page](../countries/burkina-faso.md)
- [Burkina Faso PIT Return](burkina-faso-pit-return.md)
