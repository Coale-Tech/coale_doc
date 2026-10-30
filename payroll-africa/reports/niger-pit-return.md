---
title: Niger PIT Return
order: 260
---

The **Niger PIT Return** report shows each employee's Personal Income Tax (impôt sur le revenu, PIT) and CNSS employee deduction for the selected Niger company and period. Use it to prepare the monthly PIT remittance to the Direction Générale des Impôts (DGI) Niger.

## Who uses it

- HR Managers and HR Users preparing the monthly income-tax return for Niger.
- Payroll accountants reconciling PIT deductions.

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
| **PIT** | `pit` | Currency | Amount of the `PIT` component — progressive income tax. |
| **CNSS Employee** | `cnss_emp` | Currency | Amount of the `CNSS Pension Employee` component (also shown for reconciliation). |

A totals row is appended.

## How numbers are calculated

```python
cnss_employee   = min(gross, 8×SMIG) × 5.25%
amo_employee    = min(gross, 8×SMIG) × 2.5%
taxable_income  = gross - cnss_employee - amo_employee
pit             = progressive_tax(taxable_income, annual_threshold=500_000 XOF)
```

The Niger calculator deducts CNSS pension (5.25 %) and AMO health (2.5 %) from gross before applying progressive income-tax brackets. Income up to XOF 500,000 per year is exempt. Rates come from **Niger Payroll Settings**.

> **Unverified:** No salary slips for a Niger company exist on the sandbox site; values are derived from calculator source only.

## Screenshot

![Niger PIT Return showing employees from multiple countries — PIT and CNSS Employee are zero because no Niger salary structures are configured on this site](../images/niger-pit-return-01-report.png)

No Niger company is configured on this site. The report ran across all companies (no JS filter restriction); 20 rows appear because each employee is listed twice (one row per deduction entry). PIT and CNSS Pension Employee are zero for all rows. Configure a Niger company and assign the Niger salary structure to see populated values.


## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Niger](../countries/niger.md) — PIT brackets, CNSS rates
- [Niger CNSS Remittance](niger-cnss-remittance.md) — pension schedule
