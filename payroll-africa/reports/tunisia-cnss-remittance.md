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
| **CNSS Employee (rate%)** | `cnss_employee` | Currency | Amount of the `CNSS Employee` component. The column header shows the `cnss_employee_rate` configured in **Tunisia Payroll Settings** (e.g. `CNSS Employee (9.68%)`). |
| **CNSS Employer (rate%)** | `cnss_employer` | Currency | Amount of the `CNSS Employer` component. Column header shows `cnss_employer_rate` from Tunisia Payroll Settings (default 17.07 %). |
| **Social Solidarity Contribution (0.5%)** | `ssc` | Currency | Amount of the `Social Solidarity Contribution` component. |
| **Total CNSS** | `total_cnss` | Currency | `cnss_employee + cnss_employer + ssc`. |

A totals row is appended (note: `gross_pay` is not a column in this report).

## How numbers are calculated

```python
cnss_employee = gross_pay × cnss_employee_rate    # from Tunisia Payroll Settings; confirmed 9.68 %
cnss_employer = gross_pay × cnss_employer_rate    # default 17.07 % (16.57 % for wholly-exporting companies)
ssc           = gross_pay × 0.5%                  # Social Solidarity Contribution 2023–2026
total_cnss    = cnss_employee + cnss_employer + ssc
```

Both CNSS rates are read from **Tunisia Payroll Settings** (`cnss_employee_rate`,
`cnss_employer_rate`). The column headers reflect whatever rates are configured: for example,
if `cnss_employee_rate` is 9.68, the header reads **CNSS Employee (9.68%)**. The confirmed
statutory employee CNSS rate is 9.68 % (LF2025, Law 48/2024).

> **Unverified:** No salary slips for a Tunisia company exist on the sandbox site; values are derived from calculator source only.

## Screenshot

![Tunisia CNSS Remittance — the report runs with no data because no Tunisia company is configured on this site](../images/tunisia-cnss-remittance-01-report.png)

The company filter is restricted to Tunisia companies. No Tunisia company is configured on this
sandbox site, so the report shows "Nothing to show". The column headers display the CNSS rates
configured in **Tunisia Payroll Settings** at render time.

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
