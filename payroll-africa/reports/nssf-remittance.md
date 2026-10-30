---
title: NSSF Remittance
order: 270
---

The **NSSF Remittance** report lists each Kenya employee's National Social Security Fund (NSSF) contributions — employee and employer portions — together with the NSSF membership number and National ID. It supports the monthly NSSF remittance.

## Who uses it

- HR Managers and HR Users preparing the monthly NSSF payment schedule for Kenya.
- Payroll accountants reconciling NSSF deductions.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Kenya company only (`get_query` restricts to `country = "Kenya"`). The report auto-selects the first Kenya company on load. |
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

The Kenya calculator applies the NSSF Tier I / Tier II graduated contribution schedule from **Kenya Payroll Settings**. The total combined rate (employee + employer) depends on the employee's gross against the Lower Earnings Limit (LEL) and Upper Earnings Limit (UEL) bands. NSSF is not deductible for PAYE purposes under the current Kenya rules.

> **Known bug — `Unknown column 'e.nssf_no'`:** The report SQL joins `tabEmployee` on `e.nssf_no` and `e.national_id`. These columns **do not exist** in the Employee DocType on this installation — the custom fields were never migrated (`nssf_no`, `national_id` are absent from the Employee field list). Running the report raises `pymysql.err.OperationalError: (1054, "Unknown column 'e.nssf_no' in 'field list'")`. To fix this, add the missing Employee custom fields via **Customize Form → Employee** and add `nssf_no` (Data) and `national_id` (Data), or run the app's `setup_kenya()` migration to install them.

## Screenshot

![NSSF Remittance showing Server Error dialog: MySQLdb.OperationalError (1054) "Unknown column 'e.nssf_no' in 'SELECT'" — source: payroll_africa (app)](../images/nssf-remittance-01-report.png)

Running the NSSF Remittance report raises `MySQLdb.OperationalError: (1054, "Unknown column 'e.nssf_no' in 'SELECT'")`, source identified as **payroll_africa (app)**. The report cannot produce data until the `nssf_no` and `national_id` custom fields are added to the Employee DocType (see Known bug above).


## Export and scheduling

Use **Actions → Export** to download to Excel or CSV once the bug above is resolved.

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
