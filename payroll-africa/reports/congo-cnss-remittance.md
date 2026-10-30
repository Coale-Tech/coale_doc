---
title: Congo CNSS Remittance
order: 230
---

The **Congo CNSS Remittance** report lists monthly social security contributions due to the Caisse Nationale de Sécurité Sociale (CNSS) and the CAMU (Caisse d'Assurance Maladie Universelle) of the Republic of Congo (Congo-Brazzaville) for each employee. It shows the employer CNSS share, the employee CNSS share, and the employer CAMU health contribution.

![Congo CNSS Remittance report — no employees in sandbox](../images/congo-cnss-remittance-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Filter to the Congo entity. |
| From Date | `from_date` | Date | Minimum `ss.start_date`. |
| To Date | `to_date` | Date | Maximum `ss.end_date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay`. |
| CNSS Employer | `cnss_empr` | Currency | Salary component `CNSS Employer` (statistical) — employer social security. |
| CNSS Employee | `cnss_employee` | Currency | Salary component `CNSS Employee` — employee social security contribution. |
| CNAMGS Employer | `cnamgs` | Currency | Salary component `CNAMGS Health Employer` (statistical) — CAMU health contribution. |

A totals row sums all currency columns.

## Calculation

```
CNSS ceiling = cnss_ceiling setting  (default XAF 1,200,000/month)
cnss_base    = min(gross_pay, CNSS ceiling)

CNSS Employer = cnss_base × cnss_rate        (default 20.285 %)
CNSS Employee = min(gross_pay, 1,500,000) × cnss_employee_rate  (default 4 %)

CAMU base    = max(gross_pay − 500,000, 0)   (income above XAF 500,000/month)
CNAMGS Health Employer = CAMU base × cnamgs_rate  (default 0.5 %)
```

The `CongoCalculator` (source: `payroll_africa/calculators/congo.py`) stores results as salary components. All rates and ceilings are configurable in **Congo Payroll Settings**.

## Export and scheduling

Export to Excel for CNSS and CAMU monthly declarations.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Congo country page](../countries/congo.md)
- [Congo PIT Return](congo-pit-return.md)
