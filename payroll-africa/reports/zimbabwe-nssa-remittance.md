---
title: Zimbabwe NSSA Remittance
order: 1100
---

The **Zimbabwe NSSA Remittance** report lists employee and employer National Social Security Authority (NSSA) pension contributions for the selected Zimbabwe company and pay period. Use it to prepare the monthly NSSA remittance.

## Who uses it

- HR Managers and HR Users preparing the monthly NSSA payment schedule for Zimbabwe.
- Payroll accountants reconciling pension deductions.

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
| **NSSA Employee** | `nssa_emp` | Currency | Amount of the `NSSA Pension Employee` component. |
| **NSSA Employer** | `nssa_empr` | Currency | Amount of the `NSSA Pension Employer` component. |

A totals row is appended.

## How numbers are calculated

```python
# NSSA ceiling: annual USD 8,400 → monthly USD 700 (2025)
nssa_ceiling_monthly = nssa_annual_ceiling / 12    # From Zimbabwe Payroll Settings
nssa_base            = min(gross_pay, nssa_ceiling_monthly)
nssa_employee        = nssa_base × 4.5%            # Employee rate
nssa_employer        = nssa_base × 4.5%            # Employer rate (same amount)
```

Both employee and employer contribute 4.5 % of gross pay (or the capped base if gross exceeds the ceiling). The annual NSSA ceiling is configured in **Zimbabwe Payroll Settings** (`nssa_annual_ceiling`; default USD 8,400/year).

> **Unverified:** No salary slips for a Zimbabwe company exist on the sandbox site; values are derived from calculator source only.

## Screenshot

![Zimbabwe NSSA Remittance showing five employees with zero NSSA amounts — no Zimbabwe company is configured on this site](../images/zimbabwe-nssa-remittance-01-report.png)

The company filter is restricted to Zimbabwe companies (`get_query: { country: "Zimbabwe" }`). No Zimbabwe company is configured on this sandbox site, so the report returns "Nothing to show". When a Zimbabwe company is added and payroll is run, the relevant components will populate.


## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Zimbabwe](../countries/zimbabwe.md) — NSSA ceiling, PAYE, AIDS Levy
- [Zimbabwe PAYE Return](zimbabwe-paye-return.md) — PAYE and AIDS Levy return
