---
title: PenCom Remittance
order: 330
---

The **PenCom Remittance** report lists employee and employer pension contributions for the Contributory Pension Scheme (CPS) administered by the National Pension Commission (PenCom) in Nigeria. It supports the monthly remittance to each employee's Pension Fund Administrator (PFA).

## Who uses it

- HR Managers and HR Users preparing the monthly pension remittance schedule.
- Payroll accountants reconciling pension deductions against PFA transfers.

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
| **RSA PIN** | `ng_rsa_pin` | Data | Employee custom field `ng_rsa_pin` (Retirement Savings Account PIN assigned by the PFA). |
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings. |
| **Employee (8%)** | `pension_employee` | Currency | Amount of the `Pension Employee NG` component. |
| **Employer (10%)** | `pension_employer` | Currency | Amount of the `Pension Employer NG` component. |
| **Total (18%)** | `total_pension` | Currency | `pension_employee + pension_employer`. |

A totals row is appended.

## How numbers are calculated

```python
pension_employee = component('Pension Employee NG')   # 8% of gross
pension_employer = component('Pension Employer NG')   # 10% of gross
total_pension    = pension_employee + pension_employer  # 18% combined
```

The Nigeria calculator computes 8 % of gross pay for the employee and 10 % for the employer. The combined 18 % is the minimum required by PenCom; employers may voluntarily contribute more. Rates are read from **Nigeria Payroll Settings** (`pension_employee_rate`, `pension_employer_rate`).

**Sample data (March 2026, sample company for Nigeria):**

| Employee | Gross (₦) | Employee 8 % | Employer 10 % | Total 18 % |
|---|---|---|---|---|
| HR-EMP-00011 | 900,000 | 72,000 | 90,000 | 162,000 |
| HR-EMP-00012 | 700,000 | 56,000 | 70,000 | 126,000 |

> **Note:** `ng_rsa_pin` is null in the sample dataset; populate this on each Employee record with the PFA-assigned RSA PIN.

## Screenshot

![PenCom Remittance showing 5 Nigeria employees for March 2026](../images/pencom-remittance-01-report.png)

The sample Nigeria company has 5 submitted salary slips for March 2026. Total pension contributions: Employee 8% = ₦220,000; Employer 10% = ₦275,000; Total 18% = ₦495,000. The RSA PIN column is blank because `ng_rsa_pin` was not populated in the demo data.

## Export and scheduling

Use **Actions → Export** to download to Excel or CSV for PFA submission.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Nigeria](../countries/nigeria.md) — pension rates, PenCom rules
- [Nigeria PAYE Schedule](nigeria-paye-schedule.md) — PAYE schedule
- [NHF Remittance](nhf-remittance.md) — housing fund
