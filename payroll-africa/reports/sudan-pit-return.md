---
title: Sudan PIT Return
order: 1030
---

The **Sudan PIT Return** report shows each employee's Personal Income Tax (PIT) and NSIF employee deduction for the selected Sudan company and period.

## Who uses it

- HR Managers and HR Users preparing the monthly PIT return for Sudan.
- Payroll accountants reconciling income-tax deductions.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Sudan company only. |
| **From Date** | Date | ✓ | Start of pay period. |
| **To Date** | Date | ✓ | End of pay period. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings in SDG. |
| **PIT** | `pit` | Currency | Amount of the `PIT` salary component — progressive income tax. |
| **NSIF Employee** | `nsif_emp` | Currency | Amount of the `NSIF Employee` component (shown for reconciliation). |

A totals row is appended.

## How numbers are calculated

```python
nsif_base      = min(gross_pay, nsif_ceiling)  # Ceiling SDG 100,000/month
nsif_employee  = nsif_base × 8%
taxable_income = gross_pay - nsif_employee     # NSIF deductible
pit            = progressive_tax(taxable_income)
# Annual PIT-free threshold: SDG 120,000/year (SDG 10,000/month)
# Bands: 10%–20% progressive (SDG 120,000 – 360,000 / 360,000 – 720,000 / 720,000+)
```

NSIF employee is deducted from gross before applying progressive PIT. The annual tax-free threshold is SDG 120,000 (SDG 10,000/month). The calculator notes limited rate reliability due to current events; verify rates with the competent authority.

> **Unverified:** No salary slips for a Sudan company exist on the sandbox site; values are derived from calculator source only.

## Screenshot

![Sudan PIT Return showing five employees with zero PIT and NSIF Employee amounts — no Sudan company is configured on this site](../images/sudan-pit-return-01-report.png)

The report is shown running for a different company; PIT and NSIF Employee are zero because no Sudan salary structures have been run on this site. When a Sudan company is configured and payroll is run, the PIT and NSIF components will populate.


## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Sudan](../countries/sudan.md) — PIT brackets, NSIF rates
- [Sudan NSIF Remittance](sudan-nsif-remittance.md) — NSIF schedule
