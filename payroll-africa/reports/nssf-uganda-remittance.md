---
title: NSSF Uganda Remittance
order: 840
---

The **NSSF Uganda Remittance** report lists employee and employer National Social Security Fund (NSSF) contributions for the selected Uganda company and pay period. It supports the monthly NSSF remittance schedule.

## Who uses it

- HR Managers and HR Users preparing the NSSF payment schedule for Uganda.
- Payroll accountants reconciling social security deductions.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Uganda company only (`get_query` restricts to `country = "Uganda"`). |
| **From Date** | Date | ✓ | Start of pay period. |
| **To Date** | Date | ✓ | End of pay period. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **NSSF Member No** | `ug_nssf_no` | Data | Employee custom field `ug_nssf_no` (NSSF membership number). |
| **Gross Monthly Wage** | `gross_pay` | Currency | Total gross earnings. |
| **Employee (5%)** | `nssf_employee` | Currency | Amount of the `NSSF Employee UG` component. |
| **Employer (10%)** | `nssf_employer` | Currency | Amount of the `NSSF Employer UG` component. |
| **Total Contribution** | `total_nssf` | Currency | `nssf_employee + nssf_employer`. |

A totals row is appended.

## How numbers are calculated

```python
nssf_employee = component('NSSF Employee UG')    # 5% of gross
nssf_employer = component('NSSF Employer UG')    # 10% of gross
total_nssf    = nssf_employee + nssf_employer    # 15% combined
```

The Uganda calculator computes 5 % employee and 10 % employer contributions on gross pay. There is no statutory ceiling in Uganda for NSSF (as at the rates configured in **Uganda Payroll Settings**).

**Sample data (CoaleTech Uganda, March 2026):**

| Employee Name | Gross (UGX) | Employee 5 % | Employer 10 % | Total |
|---|---|---|---|---|
| Ronald Mugisha | 4,000,000 | 200,000 | 400,000 | 600,000 |
| Sarah Nakamya | 3,000,000 | 150,000 | 300,000 | 450,000 |
| Joseph Ssenyonga | 2,000,000 | 100,000 | 200,000 | 300,000 |
| Agnes Namutebi | 1,800,000 | 90,000 | 180,000 | 270,000 |
| Henry Kato | 1,500,000 | 75,000 | 150,000 | 225,000 |
| **Total** | **12,300,000** | **615,000** | **1,230,000** | **1,845,000** |

## Screenshot

![NSSF Uganda Remittance showing five CoaleTech Uganda employees for March 2026 — employee 5 % and employer 10 % of gross monthly wage](../images/nssf-uganda-remittance-01-report.png)

CoaleTech Uganda, March 2026. Five employees, gross UGX 1,500,000–4,000,000. NSSF Member No is blank until populated on each Employee record. Employee contributes 5 % and employer 10 %, totalling 15 % combined.


## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Uganda](../countries/uganda.md) — NSSF rates
- [URA PAYE Return](ura-paye-return.md) — PAYE return
