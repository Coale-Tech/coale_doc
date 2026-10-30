---
title: SHIF Remittance
order: 410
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

## How numbers are calculated

SHIF replaced the previous NHIF in October 2023. The Kenya calculator computes SHIF as a percentage of gross pay from **Kenya Payroll Settings** (`shif_rate`). SHIF is also one of the allowable deductions reducing taxable income for Kenya PAYE.

> **Known bug — `Unknown column 'e.national_id'`:** The report SQL joins `tabEmployee` on `e.national_id`. This column **does not exist** in the Employee DocType on this installation — the custom field was never migrated. Running the report raises `pymysql.err.OperationalError: (1054, "Unknown column 'e.national_id' in 'field list'")`. To fix this, add the `national_id` (Data) custom field on the Employee DocType via **Customize Form → Employee**, or run the app's `setup_kenya()` migration.

## Screenshot

![SHIF Remittance showing SQL error for missing e.national_id column](../images/shif-remittance-01-report.png)

Running the report with a Kenya company triggers the `(1054, "Unknown column 'e.national_id' in 'SELECT'")` error. The report cannot produce data until the `national_id` custom field is added to the Employee DocType.

## Export and scheduling

Use **Actions → Export** to download to Excel or CSV once the bug above is resolved.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Kenya](../countries/kenya.md) — SHIF rates, NSSF tiers
- [NSSF Remittance](nssf-remittance.md) — pension schedule
- [P10 Monthly Tax Return](p10-monthly-tax-return.md) — PAYE return
