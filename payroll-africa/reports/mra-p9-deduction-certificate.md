---
title: MRA P9 Deduction Certificate
order: 340
---

The **MRA P9 Deduction Certificate** generates a full-year monthly breakdown of PAYE deductions for one employee in Malawi. Each row represents one calendar month of the selected fiscal year, showing gross pay, pension deduction, taxable pay, and PAYE for that month. The P9 certificate is given to employees at year-end and is used when filing personal income tax returns with the Malawi Revenue Authority.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/mra_p9_deduction_certificate/`. Script Report. Roles: **HR User**, **HR Manager**.

The JavaScript file (`mra_p9_deduction_certificate.js`) defines three required filters and auto-fills **Company** from the first Malawi company on page load.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | **Yes** | Malawi company only (`country = "Malawi"`). Auto-filled on load. |
| Employee | `employee` | Link → Employee | **Yes** | The employee for whom the certificate is generated. |
| Fiscal Year | `fiscal_year` | Link → Fiscal Year | **Yes** | The Malawi fiscal year (typically April–March). |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Month | `month` | Data | Month name in fiscal-year order: April, May, June, July, August, September, October, November, December, January, February, March. |
| Gross Pay | `gross_pay` | Currency | `gross_pay` from the submitted salary slip for that month, or blank if no submitted slip found. |
| Pension Deduction | `pension_deduction` | Currency | `Pension Employee MW` component amount for that month. |
| Taxable Pay | `taxable_pay` | Currency | `gross_pay − pension_deduction` computed in Python. |
| PAYE | `paye` | Currency | `PAYE MW` component amount for that month. |

## How numbers are calculated

The report iterates months in the order April → March (Malawi fiscal year convention). For each month it queries `tabSalary Slip` directly:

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

> **Important:** The fiscal year must cover Malawi's April–March tax year. If the Frappe **Fiscal Year** document is configured as January–December (as in the demo site), the report will show April–December of the start year only; the January–March months will be outside the fiscal year range and will be skipped. Configure a Malawi-specific fiscal year (e.g. `2025-2026`, 1 April 2025 – 31 March 2026) for correct results.

## Screenshot

![MRA P9 Deduction Certificate for one Malawi employee](../images/mra-p9-deduction-certificate-01-report.png)

> The demo site uses a January–December fiscal year "2026". With this configuration the report covers April–December 2026 only. The sample Malawi slips are for January and March 2026, which fall outside the April–December range of fiscal year 2026, so the report shows empty rows. In production, configure an April–March fiscal year.

## Export and scheduling

Use **Actions → Export** for CSV or Excel. Generate one certificate per employee at year-end (March) and distribute with the annual payroll summary.

## Country page

See [Malawi](../countries/malawi.md) for P9 certificate requirements, pension rules, and MRA filing deadlines.
