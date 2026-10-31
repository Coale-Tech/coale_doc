---
title: Senegal IPRES Remittance
order: 930
---

The **Senegal IPRES Remittance** report lists employee and employer IPRES (Institution de Prévoyance Retraite du Sénégal) pension contributions for the selected Senegal company and pay period. Use it to prepare the monthly remittance to IPRES.

## Who uses it

- HR Managers and HR Users preparing the monthly IPRES pension schedule for Senegal.
- Payroll accountants reconciling pension deductions.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Senegal company only. |
| **From Date** | Date | ✓ | Start of pay period. |
| **To Date** | Date | ✓ | End of pay period. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings in XOF. |
| **IPRES Employee** | `ipres_emp` | Currency | Amount of the `IPRES Pension Employee` component. |
| **IPRES Employer** | `ipres_empr` | Currency | Amount of the `IPRES Pension Employer` component. |

A totals row is appended.

## How numbers are calculated

```python
ipres_ceiling = 4 × SMIG                        # Default: 4 × XOF 74,750 = XOF 299,000/month
ipres_base    = min(gross_pay, ipres_ceiling)
ipres_employee = ipres_base × 5.6%              # From Senegal Payroll Settings
ipres_employer = ipres_base × 8.4%              # From Senegal Payroll Settings
```

IPRES pension contributions are capped at 4 times the SMIG (minimum wage, XOF 74,750/month as of 2025), giving a monthly ceiling of XOF 299,000. Rates (5.6 % employee, 8.4 % employer) are read from **Senegal Payroll Settings**.

> **Unverified:** No salary slips for a Senegal company exist on the sandbox site; values are derived from calculator source only.

## Screenshot

![Senegal IPRES Remittance showing all submitted slips with IPRES components at zero](../images/senegal-ipres-remittance-01-report.png)

No Senegalese employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Senegal](../countries/senegal.md) — IPRES rates, CSS health, IR income tax
- [Senegal IR Return](senegal-ir-return.md) — income tax return
