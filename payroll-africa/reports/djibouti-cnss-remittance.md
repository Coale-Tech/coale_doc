---
title: Djibouti CNSS Remittance
order: 240
---

The **Djibouti CNSS Remittance** report lists monthly social security contributions due to the Caisse Nationale de Sécurité Sociale (CNSS) of Djibouti for each employee, capped at the CNSS ceiling.

![Djibouti CNSS Remittance report — no employees in sandbox](../images/djibouti-cnss-remittance-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the Djibouti entity. |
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
CNSS ceiling      = cnss_ceiling setting  (default DJF 400,000/month)
contribution_base = min(gross_pay, CNSS ceiling)

CNSS Employee = contribution_base × cnss_employee_rate  (default 2 %)
CNSS Employer = contribution_base × cnss_employer_rate  (default 5 %)
```

Rates and the ceiling are configurable in **Djibouti Payroll Settings**.

> **Unverified:** Djibouti CNSS rates are based on best available sources. Verify with the CNSS Djibouti before going live.

## Export and scheduling

Export to Excel for the CNSS monthly declaration.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Djibouti country page](../countries/djibouti.md)
- [Djibouti IRPP Return](djibouti-irpp-return.md)
