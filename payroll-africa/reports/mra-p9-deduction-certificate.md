---
title: MRA P9 Deduction Certificate
order: 710
---

The **MRA P9 Deduction Certificate** generates a full-year monthly breakdown of PAYE deductions for one employee in Malawi. Each row represents one calendar month of the selected fiscal year, showing gross pay, pension deduction, taxable pay, and PAYE for that month. The P9 certificate is given to employees at year-end and is used when filing personal income tax returns with the Malawi Revenue Authority.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/mra_p9_deduction_certificate/`. Script Report. Roles: **HR User**, **HR Manager**.

The JavaScript file (`mra_p9_deduction_certificate.js`) defines three required filters and fills **Company** with your default company when it is a Malawi company, otherwise with the first Malawi company.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | **Yes** | Malawi company only (`country = "Malawi"`). Auto-filled on load. |
| Employee | `employee` | Link → Employee | **Yes** | The employee for whom the certificate is generated. |
| Fiscal Year | `fiscal_year` | Link → Fiscal Year | **Yes** | The Malawi fiscal year (typically April–March). |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Month | `month` | Data | Month name in fiscal-year start order. For a calendar fiscal year (January–December) the rows run January, February … December; for a Malawi April–March fiscal year they run April, May … March. |
| Gross Pay | `gross_pay` | Currency | `gross_pay` from the submitted salary slip for that month, or blank if no submitted slip found. |
| Pension Deduction | `pension_deduction` | Currency | `Pension Employee MW` component amount for that month. |
| Taxable Pay | `taxable_pay` | Currency | `gross_pay − pension_deduction` computed in Python. |
| PAYE | `paye` | Currency | `PAYE MW` component amount for that month. |

## How numbers are calculated

The report reads `year_start_date` from the selected Fiscal Year document, then iterates 12 calendar months forward from that date. For each month it queries `tabSalary Slip` directly:

```python
SELECT name, gross_pay
FROM `tabSalary Slip`
WHERE docstatus = 1
  AND employee = %(employee)s
  AND start_date >= %(month_start)s
  AND end_date   <= %(month_end)s
  AND company    = %(company)s
LIMIT 1
```

Then fetches `Pension Employee MW` and `PAYE MW` from `tabSalary Detail` via `frappe.db.get_value` for that slip. Months with no submitted salary slip return an empty row (all values blank).

## Screenshot

![MRA P9 Deduction Certificate — CoaleTech Malawi, fiscal year 2026 (January–December), employee HR-EMP-00041](../images/mra-p9-deduction-certificate-01-report.png)

The certificate uses the fiscal year's `year_start_date` to determine month order. For the January–December fiscal year "2026" the rows run January through December. January and March show payroll data; all other months are blank because no submitted salary slip exists for those periods.

## Sample data

Captured for CoaleTech Malawi, fiscal year 2026, employee HR-EMP-00041:

| Month | Gross Pay (MWK) | Pension Deduction | Taxable Pay | PAYE |
|---|---|---|---|---|
| January | 800,000 | 40,000 | 760,000 | 250,166.67 |
| February | — | — | — | — |
| March | 800,000 | 40,000 | 760,000 | 248,583.33 |
| April–December | — | — | — | — |

## Export and scheduling

Use **Actions → Export** for CSV or Excel. Generate one certificate per employee at year-end (March) and distribute with the annual payroll summary.

## Country page

See [Malawi](../countries/malawi.md) for P9 certificate requirements, pension rules, and MRA filing deadlines.
