---
title: Togo PIT Return
order: 1050
---

The **Togo PIT Return** report shows each employee's Personal Income Tax (Impôt sur le Revenu des Personnes Physiques, IRPP, shown as `PIT`) and CNSS employee deduction for the selected Togo company and period.

## Who uses it

- HR Managers and HR Users preparing the monthly income-tax return for Togo.
- Payroll accountants reconciling PIT deductions.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Togo company only. |
| **From Date** | Date | ✓ | Start of pay period. |
| **To Date** | Date | ✓ | End of pay period. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings in XOF. |
| **PIT** | `pit` | Currency | Amount of the `PIT` salary component — progressive IRPP. |
| **CNSS Employee** | `cnss_emp` | Currency | Amount of the `CNSS Employee` component (shown for reconciliation). |

A totals row is appended.

## How numbers are calculated

```python
cnss_employee  = min(gross, ceiling) × 4%
inam_employee  = min(gross, ceiling) × 5%    # INAM health, decree 2023
taxable_income = gross - cnss_employee - inam_employee
pit            = progressive_irpp(taxable_income)
# Annual IRPP-free threshold: XOF 900,000 (XOF 75,000/month)
# Progressive bands: 3%, 10%, 15%, 20%, 25%, 30%, 35%
```

Taxable income is gross minus CNSS and INAM employee contributions. Income below XOF 900,000/year is exempt. Rates come from **Togo Payroll Settings**.

> **Unverified:** No salary slips for a Togo company exist on the sandbox site; values are derived from calculator source only.

## Screenshot

![Togo PIT Return showing five employees with zero PIT and CNSS amounts — no Togo company is configured on this site](../images/togo-pit-return-01-report.png)

The report is shown running for a different company; PIT and CNSS Employee are zero because no Togo salary structures have been run on this site. When a Togo company is configured and payroll is run, the IRPP and CNSS Pension components will populate.


## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Togo](../countries/togo.md) — PIT bands, CNSS rates, INAM
- [Togo CNSS Remittance](togo-cnss-remittance.md) — pension schedule
