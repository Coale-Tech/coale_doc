---
title: NSSF Tanzania Remittance
order: 280
---

The **NSSF Tanzania Remittance** report lists employee and employer National Social Security Fund (NSSF) contributions for the selected Tanzania company and pay period. Use it to prepare the monthly NSSF remittance schedule for the National Social Security Fund of Tanzania.

## Who uses it

- HR Managers and HR Users preparing the Tanzania NSSF payment schedule.
- Payroll accountants reconciling NSSF deductions.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Tanzania company only (`get_query` restricts to `country = "Tanzania"`). |
| **From Date** | Date | ✓ | Start of pay period. |
| **To Date** | Date | ✓ | End of pay period. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **NSSF Member No** | `tz_nssf_no` | Data | Employee custom field `tz_nssf_no`. |
| **Gross Monthly Wage** | `gross_pay` | Currency | Total gross earnings. |
| **Employee (10%)** | `nssf_employee` | Currency | Amount of the `NSSF Employee TZ` component. |
| **Employer (10%)** | `nssf_employer` | Currency | Amount of the `NSSF Employer TZ` component. |
| **Total Contribution** | `total_nssf` | Currency | `nssf_employee + nssf_employer`. |

A totals row is appended.

## How numbers are calculated

```python
nssf_employee = component('NSSF Employee TZ')    # 10% of gross
nssf_employer = component('NSSF Employer TZ')    # 10% of gross
total_nssf    = nssf_employee + nssf_employer    # 20% combined
```

Tanzania NSSF is 10 % from each side (employee and employer), giving 20 % combined. Rates are read from **Tanzania Payroll Settings**.

**Sample data (CoaleTech Tanzania, March 2026):**

| Employee Name | Gross (TZS) | Employee 10 % | Employer 10 % | Total |
|---|---|---|---|---|
| Baraka Mwakaje | 1,200,000 | 120,000 | 120,000 | 240,000 |
| Neema Kimaro | 950,000 | 95,000 | 95,000 | 190,000 |
| Juma Msuya | 650,000 | 65,000 | 65,000 | 130,000 |
| Amina Shayo | 500,000 | 50,000 | 50,000 | 100,000 |
| Hassan Mwendapole | 400,000 | 40,000 | 40,000 | 80,000 |
| **Total** | **3,700,000** | **370,000** | **370,000** | **740,000** |

## Screenshot

![NSSF Tanzania Remittance showing five CoaleTech Tanzania employees for March 2026 — employee 10 % and employer 10 % of gross monthly wage](../images/nssf-tanzania-remittance-01-report.png)

CoaleTech Tanzania, March 2026. Five employees, gross TZS 400,000–1,200,000. NSSF Member No is blank until populated on each Employee record. Employee and employer each contribute 10 %, totalling 20 % combined.


## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Tanzania](../countries/tanzania.md) — NSSF rates
- [TRA Employment Taxes](tra-employment-taxes.md) — combined TRA return
