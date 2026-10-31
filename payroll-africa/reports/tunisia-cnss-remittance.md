---
title: Tunisia CNSS Remittance
order: 1070
---

The **Tunisia CNSS Remittance** report lists employee CNSS, employer CNSS, and Social Solidarity Contribution (SSC) for each employee in the selected Tunisia company and pay period. Use it to prepare the monthly CNSS remittance to the Caisse Nationale de Sécurité Sociale (CNSS Tunisia).

## Who uses it

- HR Managers and HR Users preparing the monthly CNSS payment schedule for Tunisia.
- Payroll accountants reconciling social security deductions.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Tunisia company only. |
| **From Date** | Date | ✓ | Start of pay period. |
| **To Date** | Date | ✓ | End of pay period. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **CNSS Employee (9.18%)** | `cnss_employee` | Currency | Amount of the `CNSS Employee` component. |
| **CNSS Employer (17.07%)** | `cnss_employer` | Currency | Amount of the `CNSS Employer` component. |
| **Social Solidarity Contribution (0.5%)** | `ssc` | Currency | Amount of the `Social Solidarity Contribution` component. |
| **Total CNSS** | `total_cnss` | Currency | `cnss_employee + cnss_employer + ssc`. |

A totals row is appended (note: `gross_pay` is not a column in this report).

## How numbers are calculated

```python
cnss_employee = gross_pay × 9.68%    # LF2025, Law 48/2024 — code default
cnss_employer = gross_pay × 17.07%   # Standard rate (16.57% for wholly exporting companies)
ssc           = gross_pay × 0.5%     # Social Solidarity Contribution 2023–2026
total_cnss    = cnss_employee + cnss_employer + ssc
```

> **Note on rates:** The column header says 9.18 % but the calculator code default is 9.68 % (`cnss_employee_rate or 9.68`). The 9.18 % figure reflects an earlier rate. The rate applied at runtime depends on the value configured in **Tunisia Payroll Settings** (`cnss_employee_rate`). Verify the current statutory rate before generating remittances.

Rates are read from **Tunisia Payroll Settings**.

> **Unverified:** No salary slips for a Tunisia company exist on the sandbox site; values are derived from calculator source only.

## Screenshot

![Tunisia CNSS Remittance showing five employees with zero CNSS amounts — no Tunisia company is configured on this site](../images/tunisia-cnss-remittance-01-report.png)

The report is shown running for a different company; CNSS Employee, CNSS Employer, and Social Solidarity Contribution are zero because no Tunisia salary structures have been run on this site. When a Tunisia company is configured and payroll is run, the CNSS components will populate.


## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Tunisia](../countries/tunisia.md) — CNSS rates, IRPP brackets
- [Tunisia IRPP Remittance](tunisia-irpp-remittance.md) — income tax return
