---
title: Niger CNSS Remittance
order: 240
---

The **Niger CNSS Remittance** report lists each employee's CNSS (Caisse Nationale de Sécurité Sociale) pension contributions — employee and employer — for the selected Niger company and pay period. Use it to prepare the monthly CNSS remittance to CNSS Niger.

## Who uses it

- HR Managers and HR Users preparing the monthly CNSS pension schedule for Niger.
- Payroll accountants reconciling social security deductions.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Niger company only. |
| **From Date** | Date | ✓ | Start of pay period. |
| **To Date** | Date | ✓ | End of pay period. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings in XOF. |
| **CNSS Employee** | `cnss_emp` | Currency | Amount of the `CNSS Pension Employee` component. |
| **CNSS Employer** | `cnss_empr` | Currency | Amount of the `CNSS Pension Employer` component. |

A totals row is appended.

## How numbers are calculated

```python
cnss_base     = min(gross_pay, minimum_wage × 8)   # Ceiling: 8× SMIG
cnss_employee = cnss_base × 5.25%                  # From Niger Payroll Settings
cnss_employer = cnss_base × 16.4%                  # From Niger Payroll Settings
```

Niger CNSS pension is 5.25 % from the employee and approximately 16.4 % from the employer (the employer rate includes branches beyond pension). Contributions are capped at 8 times the minimum wage (SMIG; default XOF 70,000/month). Rates are read from **Niger Payroll Settings** (`cnss_employee_rate`, `cnss_employer_rate`).

> **Unverified:** No salary slips for a Niger company exist on the sandbox site; column values are derived from calculator source only.

## Screenshot

![Niger CNSS Remittance showing employees from multiple countries — CNSS Employee and CNSS Employer are zero because no Niger salary structures are configured on this site](../images/niger-cnss-remittance-01-report.png)

No Niger company is configured on this site. The report has no JS filter file, so it ran across all companies; 20 rows appear because each employee is listed twice (one row per deduction entry — a known SQL JOIN behaviour). CNSS Pension Employee and CNSS Pension Employer are zero for all rows. Configure a Niger company and assign the Niger salary structure to see populated values.


## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Niger](../countries/niger.md) — CNSS rates, AMO health, PIT
- [Niger PIT Return](niger-pit-return.md) — income tax return
