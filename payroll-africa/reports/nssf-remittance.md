---
title: NSSF Remittance
order: 820
---

The **NSSF Remittance** report lists each Kenya employee's National Social Security Fund (NSSF) contributions — employee and employer portions — together with the NSSF membership number and National ID. It supports the monthly NSSF remittance.

## Who uses it

- HR Managers and HR Users preparing the monthly NSSF payment schedule for Kenya.
- Payroll accountants reconciling NSSF deductions.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Kenya company only (`get_query` restricts to `country = "Kenya"`). On load the report keeps your default company when it is a Kenya company; otherwise it selects the first Kenya company. |
| **From Date** | Date | ✓ | Start of pay period (defaults to one month ago). |
| **To Date** | Date | ✓ | End of pay period (defaults to today). |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **NSSF No** | `nssf_no` | Data | `e.nssf_no` joined from `tabEmployee`. |
| **National ID** | `national_id` | Data | `e.national_id` joined from `tabEmployee`. |
| **Employee Contribution** | `nssf_employee` | Currency | Amount of the `NSSF Employee` salary component. |
| **Employer Contribution** | `nssf_employer` | Currency | Amount of the `NSSF Employer` salary component. |
| **Total NSSF** | `total_nssf` | Currency | `nssf_employee + nssf_employer`. |

A totals row is appended.

## How numbers are calculated

The Kenya calculator applies the NSSF Year 4 contribution schedule from **Kenya Payroll Settings**.
Employee and employer each contribute 6 % of gross pay, subject to a Lower Earnings Limit (LEL)
of KES 9,000 (capped contribution KES 540) and an Upper Earnings Limit (UEL) of KES 108,000
(maximum additional contribution KES 5,940). Total maximum combined per employee per month is
KES 12,960 (KES 6,480 each side). NSSF is not deductible for PAYE purposes under current Kenya rules.

The **NSSF No** and **National ID** columns read `e.nssf_no` and `e.national_id` from the Employee
record via SQL JOIN. These custom fields are installed by the app during `after_install` /
`after_migrate` (see [Salary Slip Custom Fields](../reference/salary-slip-custom-fields.md)).
Populate the fields on each Employee record to see values in the report.

## Screenshot

![NSSF Remittance showing five Kenya employees with employee and employer NSSF contributions](../images/nssf-remittance-01-report.png)

The report runs against a Kenya company for February 2026, returning five employees. The **NSSF No**
and **National ID** columns are blank in the sandbox (fields exist but are unpopulated). Employee
and employer contributions are Sh 2,160.00 each per employee.

## Export and scheduling

Use **Actions → Export** to download to Excel or CSV.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Kenya](../countries/kenya.md) — NSSF tiers, housing levy, SHIF
- [SHIF Remittance](shif-remittance.md) — health insurance schedule
- [P10 Monthly Tax Return](p10-monthly-tax-return.md) — PAYE return
- [P9A Tax Deduction Card](p9a-tax-deduction-card.md) — annual tax card
- [Salary Slip Custom Fields](../reference/salary-slip-custom-fields.md) — Kenya Employee fields
