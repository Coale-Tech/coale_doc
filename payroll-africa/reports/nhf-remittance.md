---
title: NHF Remittance
order: 210
---

The **NHF Remittance** report lists the National Housing Fund (NHF) deductions for each employee in the selected Nigeria company and period. It supports the monthly NHF remittance to the Federal Mortgage Bank of Nigeria (FMBN).

## Who uses it

- HR Managers and HR Users preparing the monthly NHF payment schedule.
- Payroll accountants reconciling NHF deductions before remittance.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Nigeria company only (`get_query` restricts to `country = "Nigeria"`). |
| **From Date** | Date | ✓ | Start of pay period (`ss.start_date >=`). |
| **To Date** | Date | ✓ | End of pay period (`ss.end_date <=`). |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **NHF No** | `ng_nhf_no` | Data | Employee custom field `ng_nhf_no` (NHF subscriber number). |
| **Basic Salary** | `basic_salary` | Currency | Amount of the `Basic Salary` earnings component (from `parentfield = 'earnings'`). |
| **NHF (2.5%)** | `nhf_amount` | Currency | Amount of the `NHF NG` deduction component — 2.5 % of basic salary. |

A totals row is appended.

## How numbers are calculated

```python
basic_salary = amount WHERE salary_component = 'Basic Salary'
                        AND parentfield = 'earnings'
nhf_amount   = amount WHERE salary_component = 'NHF NG'
```

The Nigeria calculator applies `NHF = basic_salary × 0.025`. NHF is deducted from the employee only; there is no employer contribution for NHF. Only the employee's `Basic Salary` component is used as the base — allowances and other earnings are excluded.

**Sample data (CoaleTech Nigeria, March 2026):**

| Employee Name | Basic Salary (₦) | NHF 2.5 % |
|---|---|---|
| Chukwu Okafor | 900,000 | 22,500 |
| Amina Bello | 700,000 | 17,500 |
| Emeka Nwosu | 500,000 | 12,500 |
| Fatima Ibrahim | 350,000 | 8,750 |
| Tunde Adeyemi | 300,000 | 7,500 |
| **Total** | **2,750,000** | **68,750** |

## Screenshot

![NHF Remittance showing five CoaleTech Nigeria employees for March 2026, basic salary ₦300,000–900,000, NHF 2.5 %](../images/nhf-remittance-01-report.png)

CoaleTech Nigeria, March 2026. NHF No is blank on each employee; populate `ng_nhf_no` on the Employee record before FMBN submission. NHF is computed as 2.5 % of basic salary.


## Export and scheduling

Use **Actions → Export** to download to Excel or CSV. Configure an **Auto Email Report** for monthly automated delivery.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Nigeria](../countries/nigeria.md) — statutory rates
- [NHIS Schedule](nhis-schedule.md) — health insurance schedule
- [Nigeria PAYE Schedule](nigeria-paye-schedule.md) — PAYE schedule
- [PenCom Remittance](pencom-remittance.md) — pension schedule
