---
title: Benin CNSS Remittance
order: 50
---

The **Benin CNSS Remittance** report lists monthly pension contributions due to the Caisse Nationale de Sécurité Sociale (CNSS) of Benin for each employee. It covers the pension contribution component only (employee and employer pension shares); the AMO health insurance components are tracked separately in the PIT Return context.

![Benin CNSS Remittance report — no employees in sandbox](../images/benin-cnss-remittance-01-report.png)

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
| CNSS Employee | `cnss_emp` | Currency | Salary component `CNSS Pension Employee` — employee pension share. |
| CNSS Employer | `cnss_empr` | Currency | Salary component `CNSS Pension Employer` — employer pension share (statistical component). |

A totals row sums all currency columns.

## Calculation

```
CNSS ceiling     = cnss_ceiling setting (configurable; default varies)
contribution_base = min(gross_pay, CNSS ceiling)

CNSS Pension Employee = contribution_base × cnss_employee_rate  (default 3.6 %)
CNSS Pension Employer = contribution_base × cnss_employer_rate  (default 15.4 %)
```

The `BeninCalculator` (source: `payroll_africa/calculators/benin.py`) also computes AMO Health Employee/Employer components (AMO rates default to 0 and are configurable in **Benin Payroll Settings**). Those components are not included in this report.

## Export and scheduling

Export to Excel for the CNSS monthly declaration. CNSS contributions in Benin are due by the 15th of the following month.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Benin country page](../countries/benin.md)
- [Benin PIT Return](benin-pit-return.md)
