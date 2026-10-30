---
title: Sierra Leone NASSIT Remittance
order: 420
---

The **Sierra Leone NASSIT Remittance** report lists employee and employer National Social Security and Insurance Trust (NASSIT) contributions for the selected Sierra Leone company and pay period. Use it to prepare the monthly NASSIT remittance.

## Who uses it

- HR Managers and HR Users preparing the monthly NASSIT payment schedule for Sierra Leone.
- Payroll accountants reconciling social security deductions.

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
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings in SLE (leone). |
| **NASSIT Employee** | `nassit_emp` | Currency | Amount of the `NASSIT Employee` component. |
| **NASSIT Employer** | `nassit_empr` | Currency | Amount of the `NASSIT Employer` component. |

A totals row is appended.

## How numbers are calculated

```python
nassit_base     = min(gross_pay, nassit_ceiling)  # Ceiling from Sierra Leone Payroll Settings
nassit_employee = nassit_base × 5%                # Employee rate (default)
nassit_employer = nassit_base × 10%               # Employer rate (default)
```

Rates are read from **Sierra Leone Payroll Settings** (`nassit_employee_rate`, `nassit_employer_rate`, `nassit_ceiling`).

> **Unverified:** No salary slips for a Sierra Leone company exist on the sandbox site; values are derived from calculator source only.

## Screenshot

![Sierra Leone NASSIT Remittance showing all submitted slips with NASSIT components at zero](../images/sierra-leone-nassit-remittance-01-report.png)

No Sierra Leonean employees in the sample site. Apply a company filter in production.

## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Sierra Leone](../countries/sierra-leone.md) — NASSIT rates, PAYE bands
- [Sierra Leone PAYE Return](sierra-leone-paye-return.md) — income tax return
