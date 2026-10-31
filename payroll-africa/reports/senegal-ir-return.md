---
title: Senegal IR Return
order: 940
---

The **Senegal IR Return** report shows each employee's income tax (Impôt sur le Revenu, IR) and IPRES employee deduction for the selected Senegal company and period. Use it to prepare the monthly IR remittance to the Direction Générale des Impôts (DGI) Sénégal.

## Who uses it

- HR Managers and HR Users preparing the monthly income-tax return for Senegal.
- Payroll accountants reconciling IR deductions.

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
| **Income Tax** | `income_tax` | Currency | Amount of the `Income Tax` salary component — progressive IR. |
| **IPRES Employee** | `ipres_emp` | Currency | Amount of the `IPRES Pension Employee` component (shown for reconciliation). |

A totals row is appended.

## How numbers are calculated

```python
ipres_employee  = min(gross, 4×SMIG) × 5.6%
css_employee    = min(gross, ceiling) × ~3%    # If CSS health insurance configured
amo_employee    = min(gross, ceiling) × 3%     # If AMO configured (>20 employees)
taxable_income  = gross - ipres_employee - css_employee - amo_employee
income_tax      = progressive_ir(taxable_income)   # Threshold: XOF 630,000/year
```

Taxable income is reduced by IPRES and health-insurance contributions before applying progressive IR brackets. Income below XOF 630,000/year (XOF 52,500/month) is exempt. Family deductions (XOF 100,000 per dependent child) may apply if configured in **Senegal Payroll Settings**. Rates come from **Senegal Payroll Settings**.

> **Unverified:** No salary slips for a Senegal company exist on the sandbox site; values are derived from calculator source only.

## Screenshot

![Senegal IR Return showing all submitted slips with IR and IPRES at zero](../images/senegal-ir-return-01-report.png)

No Senegalese employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Senegal](../countries/senegal.md) — IR brackets, IPRES, CSS rates
- [Senegal IPRES Remittance](senegal-ipres-remittance.md) — pension schedule
