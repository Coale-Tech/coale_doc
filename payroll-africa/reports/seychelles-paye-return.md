---
title: Seychelles PAYE Return
order: 950
---

The **Seychelles PAYE Return** report lists each employee's PAYE deduction and the employer Social Security Contribution (SSCR) for the selected Seychelles company and pay period. Use it to prepare the monthly PAYE return for the Seychelles Revenue Commission (SRC).

## Who uses it

- HR Managers and HR Users preparing the monthly PAYE return for Seychelles.
- Payroll accountants reconciling PAYE and SSCR obligations.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Seychelles company only. |
| **From Date** | Date | ✓ | Start of pay period. |
| **To Date** | Date | ✓ | End of pay period. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings in SCR. |
| **PAYE** | `paye` | Currency | Amount of the `PAYE` component — progressive income tax. |
| **Social Security Employer** | `social_empr` | Currency | Amount of the `Social Security Employer` component — 5 % of gross, employer only. |

A totals row is appended.

## How numbers are calculated

```python
# Social Security — Employer only (5%, capped)
ss_base  = min(gross_pay, ss_ceiling)    # Ceiling: SCR 15,000/month (default)
ss_empr  = ss_base × 5%

# PAYE — progressive monthly bands (SCR)
# 0 – 8,555.50       : 0%
# 8,555.51 – 10,027.75: 15%
# 10,027.76 – 13,630  : 20%
# Over 13,630         : 30%
paye = progressive_paye(gross_pay)
```

There is no employee social security contribution in Seychelles — only PAYE is deducted from the employee's salary. The employer pays SSCR separately. PAYE bands and the SSCR rate/ceiling are read from **Seychelles Payroll Settings**.

> **Unverified:** No salary slips for a Seychelles company exist on the sandbox site; values are derived from calculator source only.

## Screenshot

![Seychelles PAYE Return showing all submitted slips with PAYE components at zero](../images/seychelles-paye-return-01-report.png)

No Seychellois employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Seychelles](../countries/seychelles.md) — PAYE bands, SSCR rates
