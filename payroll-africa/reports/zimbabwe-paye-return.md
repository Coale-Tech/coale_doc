---
title: Zimbabwe PAYE Return
order: 1110
---

The **Zimbabwe PAYE Return** report shows each employee's PAYE deduction and AIDS Levy for the selected Zimbabwe company and period. Use it to prepare the monthly PAYE return for the Zimbabwe Revenue Authority (ZIMRA).

## Who uses it

- HR Managers and HR Users preparing the monthly PAYE return for Zimbabwe.
- Payroll accountants reconciling PAYE and AIDS Levy deductions before ZIMRA submission.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Zimbabwe company only (`get_query` restricts to `country = "Zimbabwe"`). On load the report keeps your default company when it is a Zimbabwe company; otherwise it selects the first Zimbabwe company. |
| **From Date** | Date | ✓ | Start of pay period. |
| **To Date** | Date | ✓ | End of pay period. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings in ZiG or USD. |
| **PAYE** | `paye` | Currency | Amount of the `PAYE` salary component — progressive income tax. |
| **AIDS Levy** | `aids_levy` | Currency | Amount of the `AIDS Levy` component — 3 % of PAYE. |

A totals row is appended.

## How numbers are calculated

```python
# NSSA deducted first
nssa_employee   = min(gross_pay, monthly_ceiling) × 4.5%
taxable_income  = gross_pay - nssa_employee

# PAYE — monthly formula method (USD tables, 2025)
# 0 – 100       : 0%
# 100.01 – 300  : 20% − 20
# 300.01 – 1000 : 25% − 35
# 1000.01 – 2000: 30% − 85
# 2000.01 – 3000: 35% − 185
# 3000.01+      : 40% − 335
paye      = formula_method_paye(taxable_income)

# AIDS Levy: 3% of PAYE
aids_levy = paye × 3%
```

NSSA employee contribution is deducted from gross before PAYE is computed. The AIDS Levy is then applied as 3 % of the computed PAYE (not of gross pay). Rates come from **Zimbabwe Payroll Settings** (`aids_levy_rate`, `nssa_rate`).

> **Unverified:** No salary slips for a Zimbabwe company exist on the sandbox site; values are derived from calculator source only.

## Screenshot

![Zimbabwe PAYE Return showing five Rwanda employees with zero PAYE and AIDS Levy — no Zimbabwe company is configured on this site](../images/zimbabwe-paye-return-01-report.png)

The company filter is restricted to Zimbabwe companies (`get_query: { country: "Zimbabwe" }`). No Zimbabwe company is configured on this sandbox site, so the report returns "Nothing to show". When a Zimbabwe company is added and payroll is run, the relevant components will populate.


## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Zimbabwe](../countries/zimbabwe.md) — PAYE formula method, AIDS Levy, NSSA
- [Zimbabwe NSSA Remittance](zimbabwe-nssa-remittance.md) — pension schedule
