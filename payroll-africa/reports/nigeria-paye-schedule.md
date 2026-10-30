---
title: Nigeria PAYE Schedule
order: 250
---

The **Nigeria PAYE Schedule** report produces the monthly Pay-As-You-Earn schedule for submission to the relevant State Internal Revenue Service (SIRS). It shows gross pay, pension and NHF deductions, computed taxable income, and PAYE withheld for each employee.

## Who uses it

- HR Managers and HR Users preparing the monthly PAYE schedule for Nigeria.
- Payroll accountants reconciling PAYE against state revenue authority requirements.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Nigeria company only. |
| **From Date** | Date | ✓ | Start of pay period. |
| **To Date** | Date | ✓ | End of pay period. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **TIN** | `ng_tin` | Data | Employee custom field `ng_tin` (Tax Identification Number). |
| **Payer ID** | `ng_payer_id` | Data | Employee custom field `ng_payer_id` (State PAYE employer reference). |
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings. |
| **Pension (8%)** | `pension_deduction` | Currency | Amount of the `Pension Employee NG` component (8 % of gross). |
| **NHF (2.5%)** | `nhf` | Currency | Amount of the `NHF NG` component (2.5 % of basic). |
| **Taxable Income** | `taxable_income` | Currency | `gross_pay − pension_deduction − nhf`. |
| **PAYE** | `paye` | Currency | Amount of the `PAYE NG` component. |

A totals row is appended.

## How numbers are calculated

```python
pension  = component('Pension Employee NG')   # 8% of gross
nhf      = component('NHF NG')                # 2.5% of basic
taxable  = gross_pay - pension - nhf
paye     = component('PAYE NG')
```

The Nigeria calculator reduces taxable income by employee pension and NHF before applying the progressive PAYE bands from **Nigeria PAYE Band** records. The state-level PAYE bands apply after a standard monthly personal allowance (20 % of gross or ₦200,000, whichever is higher, plus itemised reliefs as configured in Nigeria Payroll Settings).

**Sample data (CoaleTech Nigeria, March 2026):**

| Employee Name | Gross (₦) | Pension 8 % | NHF 2.5 % | Taxable | PAYE |
|---|---|---|---|---|---|
| Chukwu Okafor | 900,000 | 72,000 | 22,500 | 805,500 | 191,731 |
| Amina Bello | 700,000 | 56,000 | 17,500 | 626,500 | 148,771 |
| Emeka Nwosu | 500,000 | 40,000 | 12,500 | 447,500 | 105,811 |
| Fatima Ibrahim | 350,000 | 28,000 | 8,750 | 313,250 | 73,591 |
| Tunde Adeyemi | 300,000 | 24,000 | 7,500 | 268,500 | 62,851 |
| **Total** | **2,750,000** | **220,000** | **68,750** | **2,461,250** | **582,755** |

> **Note:** `ng_tin` and `ng_payer_id` are blank in the sample dataset; populate these on each Employee record before submitting to the State IRS.

## Screenshot

![Nigeria PAYE Schedule showing five CoaleTech Nigeria employees for March 2026 — pension 8 %, NHF 2.5 %, taxable income, and PAYE](../images/nigeria-paye-schedule-01-report.png)

CoaleTech Nigeria, March 2026. Five employees, gross ₦300,000–900,000. TIN and Payer ID columns are blank. PAYE column is partially truncated at the right edge of the report viewport; use horizontal scroll or export to see full values.


## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Nigeria](../countries/nigeria.md) — PAYE bands, statutory rates
- [PenCom Remittance](pencom-remittance.md) — pension schedule
- [NHF Remittance](nhf-remittance.md) — housing fund
- [NHIS Schedule](nhis-schedule.md) — health insurance
