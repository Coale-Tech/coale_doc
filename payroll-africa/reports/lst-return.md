---
title: LST Return
order: 590
---

The **LST Return** report lists each employee's monthly take-home pay and Local Service Tax (LST) deducted for the selected period in Uganda. Employers are required to deduct LST monthly and remit it to the local authority where employees' places of work are located. The report supports that remittance.

## Registration

Registered under **Payroll Africa** at `payroll_africa/payroll_africa/payroll_africa/report/lst_return/`. Script Report. Roles: **HR User**, **HR Manager**.

The JavaScript file (`lst_return.js`) defines three required filters and fills **Company** with your default company when it is a Ugandan company, otherwise with the first Ugandan company.

## Filters

| Filter | Fieldname | Type | Required | Description |
|--------|-----------|------|----------|-------------|
| Company | `company` | Link → Company | **Yes** | Uganda company only (`country = "Uganda"`). Auto-filled on load. |
| From Date | `from_date` | Date | **Yes** | Earliest slip start date. Defaults to one month before today. |
| To Date | `to_date` | Date | **Yes** | Latest slip end date. Defaults to today. |

## Columns

| Column | Fieldname | Type | Description |
|--------|-----------|------|-------------|
| Employee | `employee` | Link → Employee | Employee document ID. |
| Employee Name | `employee_name` | Data | Name from the salary slip. |
| Monthly Take-Home | `net_pay` | Currency | `ss.net_pay` — the employee's net pay (take-home) from the slip, used to determine the LST band. |
| LST Deducted | `lst_amount` | Currency | LST amount deducted (`LST` salary component). |

## How numbers are calculated

Queries `tabSalary Slip` (`docstatus = 1`) with `standard_slip_conditions`, then calls `fetch_component_amounts()` for:

```
LST → lst_amount
```

The LST amount is set by the Uganda calculator based on the employee's annual net pay band. For example, at the top Uganda LST band (annual net > UGX 10,000,000) the annual LST is UGX 100,000, giving a monthly deduction of UGX 8,333.33.

## Screenshot

![LST Return showing 5 Uganda employees for March 2026](../images/lst-return-01-report.png)

The sample company for Uganda has 5 submitted slips for March 2026. All employees show LST Deducted of Sh 8,333.33 (top annual band of Sh 100,000 ÷ 12 months), reflecting that all demo employees fall in the highest income bracket.

## Export and scheduling

Use **Actions → Export** to download as CSV or Excel. Schedule via **Report Subscription** for end-of-month delivery; include the local authority payment reference.

## Country page

See [Uganda](../countries/uganda.md) for LST band thresholds and local authority remittance rules.
