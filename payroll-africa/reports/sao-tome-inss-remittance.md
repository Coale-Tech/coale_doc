---
title: Sao Tome INSS Remittance
order: 910
---

The **Sao Tome INSS Remittance** report lists employee and employer Instituto Nacional de Segurança Social (INSS) contributions for the selected Sao Tome and Príncipe company and pay period. Use it to prepare the monthly INSS remittance schedule.

## Who uses it

- HR Managers and HR Users preparing the monthly INSS payment schedule for Sao Tome and Príncipe.
- Payroll accountants reconciling social security deductions.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Sao Tome and Príncipe company only. |
| **From Date** | Date | ✓ | Start of pay period. |
| **To Date** | Date | ✓ | End of pay period. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings in STN (dobra). |
| **INSS Employee** | `inss_emp` | Currency | Amount of the `INSS Employee` component. |
| **INSS Employer** | `inss_empr` | Currency | Amount of the `INSS Employer` component. |

A totals row is appended.

## How numbers are calculated

```python
inss_base     = min(gross_pay, inss_ceiling)   # Ceiling from Sao Tome Payroll Settings
inss_employee = inss_base × 5%                 # Default employee rate
inss_employer = inss_base × 7%                 # Default employer rate
```

INSS rates and ceiling are read from **Sao Tome Payroll Settings** (`inss_employee_rate`, `inss_employer_rate`, `inss_ceiling`). The default ceiling is STN 500,000/month. The calculator docstring references rates of 8 % (employee) and 12 % (employer), which may reflect the official statutory rates; the actual rates applied depend on the values configured in Sao Tome Payroll Settings.

> **Unverified:** No salary slips for a Sao Tome company exist on the sandbox site; values are derived from calculator source only.

## Screenshot

![Sao Tome INSS Remittance showing all submitted slips with INSS components at zero](../images/sao-tome-inss-remittance-01-report.png)

No Sao Tomean employees in the sample site — all INSS Employee and INSS Employer values are zero. Apply a company filter in production to restrict results to Sao Tome e Príncipe companies.

## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Sao Tome and Príncipe](../countries/sao-tome-and-principe.md) — INSS rates, PIT
- [Sao Tome PIT Return](sao-tome-pit-return.md) — income tax return
