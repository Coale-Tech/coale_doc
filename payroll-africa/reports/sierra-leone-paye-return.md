---
title: Sierra Leone PAYE Return
order: 430
---

The **Sierra Leone PAYE Return** report shows each employee's PAYE deduction and NASSIT employee contribution for the selected Sierra Leone company and period. Use it to prepare the monthly PAYE return for the National Revenue Authority (NRA) Sierra Leone.

## Who uses it

- HR Managers and HR Users preparing the monthly PAYE return for Sierra Leone.
- Payroll accountants reconciling PAYE deductions.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Sierra Leone company only. |
| **From Date** | Date | ✓ | Start of pay period. |
| **To Date** | Date | ✓ | End of pay period. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings in SLE. |
| **PAYE** | `paye` | Currency | Amount of the `PAYE` salary component — progressive income tax. |
| **NASSIT Employee** | `nassit_emp` | Currency | Amount of the `NASSIT Employee` component (shown for reconciliation). |

A totals row is appended.

## How numbers are calculated

```python
nassit_employee = min(gross, ceiling) × 5%
taxable_income  = gross - nassit_employee          # NASSIT deductible
paye            = progressive_paye(taxable_income) # Annual threshold SLE 36,000,000
```

The Sierra Leone calculator deducts NASSIT employee contribution from gross before applying progressive PAYE bands. The annual PAYE-free threshold is SLE 36,000,000 (approximately SLE 3,000,000/month). Rates come from **Sierra Leone Payroll Settings**.

> **Unverified:** No salary slips for a Sierra Leone company exist on the sandbox site; values are derived from calculator source only.

## Screenshot

![Sierra Leone PAYE Return showing all submitted slips with PAYE and NASSIT at zero](../images/sierra-leone-paye-return-01-report.png)

No Sierra Leonean employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Sierra Leone](../countries/sierra-leone.md) — PAYE bands, NASSIT rates
- [Sierra Leone NASSIT Remittance](sierra-leone-nassit-remittance.md) — pension schedule
