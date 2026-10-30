---
title: Comoros CNSS Remittance
order: 210
---

The **Comoros CNSS Remittance** report lists monthly social security contributions due to the Caisse Nationale de Sécurité Sociale (CNSS) of the Comoros for each employee, capped at eight times the minimum wage.

![Comoros CNSS Remittance report — no employees in sandbox](../images/comoros-cnss-remittance-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the Comoros entity. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay`. |
| CNSS Employee | `cnss_emp` | Currency | Salary component `CNSS Employee`. |
| CNSS Employer | `cnss_empr` | Currency | Salary component `CNSS Employer` (statistical). |

A totals row sums all currency columns.

## Calculation

```
ceiling = minimum_wage × 8  (minimum_wage default KMF 75,000/month)
contribution_base = min(gross_pay, ceiling)

CNSS Employee = contribution_base × cnss_employee_rate  (default 3.5 %)
CNSS Employer = contribution_base × cnss_employer_rate  (default 10.5 %)
```

Rates and the minimum wage are configurable in **Comoros Payroll Settings**.

> **Unverified:** Comoros CNSS rates have limited publicly available documentation. Verify with local counsel before filing.

## Export and scheduling

Export to Excel for the CNSS monthly declaration.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Comoros country page](../countries/comoros.md)
- [Comoros PIT Return](comoros-pit-return.md)
