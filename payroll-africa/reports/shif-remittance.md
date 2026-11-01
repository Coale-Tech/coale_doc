---
title: SHIF Remittance
order: 960
---

The **SHIF Remittance** report lists each Kenya employee's Social Health Insurance Fund (SHIF) deduction for the selected period. It supports the monthly SHIF remittance to the Social Health Authority (SHA).

## Who uses it

- HR Managers and HR Users preparing the monthly SHIF payment schedule for Kenya.
- Payroll accountants reconciling SHIF deductions.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Kenya company only (`get_query` restricts to `country = "Kenya"`). |
| **From Date** | Date | ✓ | Start of pay period. |
| **To Date** | Date | ✓ | End of pay period. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **National ID** | `national_id` | Data | `e.national_id` joined from `tabEmployee`. |
| **Gross Pay** | `gross_pay` | Currency | Total gross earnings in KES. |
| **SHIF Contribution** | `shif` | Currency | Amount of the `SHIF` salary component. |

A totals row is appended.

SHIF replaced the previous NHIF in October 2023. The Kenya calculator computes SHIF as a percentage
of gross pay from **Kenya Payroll Settings** (`shif_rate`, default 2.75 %). SHIF is also one of
the allowable deductions reducing taxable income for Kenya PAYE.

The **National ID** column reads `e.national_id` from the Employee record via SQL JOIN. This custom
field is installed by the app during `after_install` / `after_migrate` (see
[Salary Slip Custom Fields](../reference/salary-slip-custom-fields.md)). Populate the field on
each Employee record to see values in the report.

## Screenshot

![SHIF Remittance showing five Kenya employees with gross pay and SHIF contributions](../images/shif-remittance-01-report.png)

The report runs against a Kenya company for February 2026. Five employees are listed. The
**National ID** column is blank in the sandbox (field exists but is unpopulated). SHIF is 2.75 % of
gross pay: for example, a gross of Sh 150,000 produces a SHIF contribution of Sh 4,125.

## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Kenya](../countries/kenya.md) — SHIF rates, NSSF tiers
- [NSSF Remittance](nssf-remittance.md) — pension schedule
- [P10 Monthly Tax Return](p10-monthly-tax-return.md) — PAYE return
- [Salary Slip Custom Fields](../reference/salary-slip-custom-fields.md) — Kenya Employee fields
