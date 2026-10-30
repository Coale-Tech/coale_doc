---
title: NHIS Schedule
order: 230
---

The **NHIS Schedule** report lists the National Health Insurance Scheme (NHIS) contributions for each employee in the selected Nigeria company and period, showing both the employee (5 %) and employer (10 %) portions. It supports the monthly NHIS remittance schedule.

## Who uses it

- HR Managers and HR Users preparing the NHIS payment schedule for Nigeria.
- Payroll accountants reconciling health-insurance deductions.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Nigeria company only. |
| **From Date** | Date | ✓ | Start of pay period (`ss.start_date >=`). |
| **To Date** | Date | ✓ | End of pay period (`ss.end_date <=`). |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings from the submitted slip. |
| **Employee (5%)** | `nhis_employee` | Currency | Amount of the `NHIS Employee NG` component. |
| **Employer (10%)** | `nhis_employer` | Currency | Amount of the `NHIS Employer NG` component. |
| **Total (15%)** | `total_nhis` | Currency | `nhis_employee + nhis_employer`. |

A totals row is appended.

## How numbers are calculated

```python
nhis_employee = amount WHERE salary_component = 'NHIS Employee NG'
nhis_employer = amount WHERE salary_component = 'NHIS Employer NG'
total_nhis    = nhis_employee + nhis_employer
```

The Nigeria calculator computes `NHIS Employee = gross_pay × 0.05` and `NHIS Employer = gross_pay × 0.10`, giving a combined 15 % of gross pay. Both components are recorded as deductions in the salary slip (the employer portion is recorded in `parentfield = 'employer_contributions'` or `deductions` depending on the salary structure configuration).

**Sample data (CoaleTech Nigeria, March 2026):**

| Employee Name | Gross (₦) | Employee 5 % | Employer 10 % | Total 15 % |
|---|---|---|---|---|
| Chukwu Okafor | 900,000 | 45,000 | 90,000 | 135,000 |
| Amina Bello | 700,000 | 35,000 | 70,000 | 105,000 |
| Emeka Nwosu | 500,000 | 25,000 | 50,000 | 75,000 |
| Fatima Ibrahim | 350,000 | 17,500 | 35,000 | 52,500 |
| Tunde Adeyemi | 300,000 | 15,000 | 30,000 | 45,000 |
| **Total** | **2,750,000** | **137,500** | **275,000** | **412,500** |

## Screenshot

![NHIS Schedule showing five CoaleTech Nigeria employees for March 2026 — employee 5 %, employer 10 %, total 15 % of gross](../images/nhis-schedule-01-report.png)

CoaleTech Nigeria, March 2026. Five employees, gross ₦300,000–900,000. Employee contributes 5 % and employer 10 % of gross, totalling 15 % per employee.


## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Nigeria](../countries/nigeria.md) — statutory rates
- [NHF Remittance](nhf-remittance.md) — housing fund
- [Nigeria PAYE Schedule](nigeria-paye-schedule.md) — PAYE
- [PenCom Remittance](pencom-remittance.md) — pension
