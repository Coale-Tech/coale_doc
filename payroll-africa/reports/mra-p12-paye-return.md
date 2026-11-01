---
title: MRA P12 PAYE Return
order: 700
---

The **MRA P12 PAYE Return** report generates the monthly PAYE schedule (P12 form) required by the Malawi Revenue Authority (MRA). It shows each employee's gross pay, pension deduction, computed taxable pay, and PAYE tax for the selected month. This report is submitted together with the PAYE remittance.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/mra_p12_paye_return/`. Script Report. Roles: **HR User**, **HR Manager**.

The JavaScript file (`mra_p12_paye_return.js`) defines three required filters and fills **Company** with your default company when it is a Malawi company, otherwise with the first Malawi company.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | **Yes** | Malawi company only (`country = "Malawi"`). Auto-filled on load. |
| From Date | `from_date` | Date | **Yes** | Earliest slip start date. Defaults to one month before today. |
| To Date | `to_date` | Date | **Yes** | Latest slip end date. Defaults to today. |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| Tax No | `mw_tax_no` | Data | Malawi Tax Identification Number from `tabEmployee.mw_tax_no` (custom field). |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` from the salary slip header. |
| Pension Deduction | `pension_deduction` | Currency | Employee pension contribution (`Pension Employee MW` component). |
| Taxable Pay | `taxable_pay` | Currency | `gross_pay − pension_deduction`, computed in Python. |
| PAYE | `paye` | Currency | PAYE income tax deducted on the slip (`PAYE MW` component). |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) joined with `tabEmployee` (for `mw_tax_no`), then calls `fetch_component_amounts()` for:

```
Pension Employee MW → pension_deduction
PAYE MW             → paye
```

`taxable_pay = flt(row.gross_pay) - pension_deduction` is computed in Python per row. Malawi PAYE is calculated on taxable pay (gross less the mandatory 5% pension). The `PAYE MW` component name distinguishes the Malawi-specific PAYE from the generic `PAYE` used by other countries.

## Screenshot

![MRA P12 PAYE Return showing 5 Malawi employees for March 2026](../images/mra-p12-paye-return-01-report.png)

The sample company for Malawi has 5 submitted salary slips for March 2026. The **Tax No** column is blank because `mw_tax_no` was not populated in the demo data.

## Verified calculation (March 2026 example)

From the live site, employee with gross pay of MWK 800,000:
- Pension Deduction (5%) = MWK 40,000
- Taxable Pay = MWK 760,000
- PAYE MW = MWK 248,583.33

## Export and scheduling

Use **Actions → Export** for CSV or Excel. The MRA P12 form requires monthly filing; schedule a **Report Subscription** to deliver the report on the last working day of each month.

## Country page

See [Malawi](../countries/malawi.md) for PAYE tax bands, pension deduction rules, and MRA P12 submission requirements.
