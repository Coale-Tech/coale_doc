---
title: P10 Monthly Tax Return
order: 310
---

The **P10 Monthly Tax Return** report produces the KRA P10A payroll return — the official monthly PAYE submission form required by the Kenya Revenue Authority. It pivots salary-component data into the P10A column layout using the `p10a_tax_deduction_card_type` tag on each Salary Component.

## Who uses it

- HR Managers and HR Users preparing the monthly P10A PAYE return for Kenya.
- Payroll accountants assembling the statutory KRA submission.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **Company** | Link → Company | ✓ | Kenya company only (`get_query` restricts to `country = "Kenya"`). |
| **Employee** | Link → Employee | — | Optional; limits the report to one employee. |
| **From Date** | Date | ✓ | Start of period (`ss.posting_date >=`). |
| **To Date** | Date | ✓ | End of period (`ss.posting_date <=`). |

## Columns

The report generates one row per employee. The first three columns are fixed; the remaining columns correspond to the 31 P10A fields defined in `P10A_TAGS`:

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Tax ID / PIN** | `tax_id` | Data | `e.tax_id` from Employee — the employee's KRA PIN. |
| **Employee** | `employee` | Link → Employee | ERPNext Employee ID. |
| **Employee Name** | `employee_name` | Data | Full name. |
| **Basic Salary** | `basic_salary` | Currency | Salary component tagged `Basic Salary`. |
| **Housing Allowance** | `housing_allowance` | Currency | Component tagged `Housing Allowance`. |
| **Transport Allowance** | `transport_allowance` | Currency | Component tagged `Transport Allowance`. |
| **Leave Pay** | `leave_pay` | Currency | Component tagged `Leave Pay`. |
| **Overtime** | `overtime` | Currency | Component tagged `Overtime`. |
| **Total Cash Pay** | `total_cash_pay` | Currency | Computed aggregate. |
| **Taxable Pay** | `taxable_pay` | Currency | Component tagged `Taxable Pay`. |
| **Tax Payable** | `tax_payable` | Currency | Component tagged `Tax Payable`. |
| **PAYE Tax** | `paye_tax` | Currency | Component tagged `PAYE Tax`. |
| *(+ 19 more P10A fields)* | — | Currency | All 31 P10A tags produce a column; see `P10A_TAGS` in the source. |

## How numbers are calculated

```python
# From p10_monthly_tax_return.py
for row in detail_rows:
    tag = sc.p10a_tax_deduction_card_type
    employee_data[employee][tag.lower().replace(" ", "_")] += amount
```

The report does **not** compute totals itself. It reads amounts directly from submitted salary slips, looking up the `p10a_tax_deduction_card_type` attribute on each `tabSalary Component`. Components without that tag are excluded. To appear in the P10 report, each salary component must have its **P10A Tax Deduction Card Type** field set in the Salary Component master.

## Known issue

> **Bug — `Unknown column 'e.tax_id'`:** The report SQL selects `e.tax_id` from `tabEmployee` via a JOIN. This column is absent from the Employee DocType on this installation, causing the report to fail with `pymysql.err.OperationalError: (1054, "Unknown column 'e.tax_id' in 'field list'")`. Populate the `tax_id` field on the Employee DocType (ensure the field is present in the installed HRMS version) and populate KRA PINs on each Employee record before running this report.

## Screenshot

![P10 Monthly Tax Return showing SQL error for missing e.tax_id column](../images/p10-monthly-tax-return-01-report.png)

Running the report with a Kenya company and February 2026 dates raises the `(1054, "Unknown column 'e.tax_id' in 'SELECT'")` error. The error dialog identifies **payroll_africa** as the source. The report cannot produce data until the `tax_id` custom field is added to the Employee DocType.

## Export and scheduling

Use **Actions → Export** to download to Excel or CSV for KRA iTax upload once the issue above is resolved.

## Permissions

| Role | Access |
|---|---|
| HR User | ✓ Run |
| HR Manager | ✓ Run |

## Related pages

- [Kenya](../countries/kenya.md) — PAYE bands, tax reliefs
- [P9A Tax Deduction Card](p9a-tax-deduction-card.md) — annual per-employee card
- [NSSF Remittance](nssf-remittance.md) — pension schedule
- [SHIF Remittance](shif-remittance.md) — health insurance
