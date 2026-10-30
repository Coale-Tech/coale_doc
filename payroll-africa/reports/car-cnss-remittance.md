---
title: CAR CNSS Remittance
order: 170
---

The **CAR CNSS Remittance** report lists monthly social security contributions due to the Caisse Nationale de Sécurité Sociale (CNSS) of the Central African Republic (CAR) for each employee. It shows both the employee and employer CNSS shares, capped at eight times the minimum wage.

![CAR CNSS Remittance report — no employees in sandbox](../images/car-cnss-remittance-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the CAR entity. |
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
ceiling = minimum_wage × 8  (minimum_wage default XAF 50,000/month)
contribution_base = min(gross_pay, ceiling)

CNSS Employee = contribution_base × cnss_employee_rate  (default 3 %)
CNSS Employer = contribution_base × cnss_employer_rate  (default 19 %)
```

Rates and the minimum wage are configurable in **Central African Republic Payroll Settings**. Data availability for CAR is limited; the defaults above are best estimates and should be verified against the current CNSS circular before going live.

> **Unverified:** CAR payroll data is difficult to source independently. The CNSS employer rate may include pension, work injury, and family allowances bundled together. Verify with local counsel before filing.

## Export and scheduling

Export to Excel for the CNSS monthly declaration.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Central African Republic country page](../countries/central-african-republic.md)
- [CAR PIT Return](car-pit-return.md)
