---
title: Sao Tome PIT Return
order: 370
---

The **Sao Tome PIT Return** report shows each employee's Personal Income Tax (PIT) and INSS employee deduction for the selected Sao Tome and Príncipe company and period. Use it to prepare the monthly PIT remittance.

## Who uses it

- HR Managers and HR Users preparing the monthly income-tax return for Sao Tome and Príncipe.
- Payroll accountants reconciling PIT deductions.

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
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings in STN. |
| **PIT** | `pit` | Currency | Amount of the `PIT` salary component — progressive income tax. |
| **INSS Employee** | `inss_emp` | Currency | Amount of the `INSS Employee` component (shown for reconciliation). |

A totals row is appended.

## How numbers are calculated

```python
inss_base      = min(gross_pay, inss_ceiling)
inss_employee  = inss_base × 5%                  # Default
taxable_income = gross_pay - inss_employee
pit            = progressive_tax(taxable_income)  # Annual threshold STN 600,000
```

The calculator deducts INSS employee from gross before applying progressive PIT brackets. Income below STN 600,000/year is exempt. Rates are read from **Sao Tome Payroll Settings**.

> **Unverified:** No salary slips for a Sao Tome company exist on the sandbox site; values are derived from calculator source only.

## Screenshot

![Sao Tome PIT Return showing all submitted slips with PIT and INSS at zero](../images/sao-tome-pit-return-01-report.png)

No Sao Tomean employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Sao Tome and Príncipe](../countries/sao-tome-and-principe.md) — PIT brackets, INSS rates
- [Sao Tome INSS Remittance](sao-tome-inss-remittance.md) — INSS schedule
