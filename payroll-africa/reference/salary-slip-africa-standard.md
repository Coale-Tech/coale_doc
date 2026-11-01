---
title: Salary Slip Africa Standard Print Format
order: 40
---

**Salary Slip Africa Standard** is a custom Jinja print format for the Salary Slip DocType. It produces a clean, currency-aware payslip that includes employer contribution rows and a year-to-date summary.

Source: `payroll_africa/payroll_africa/print_format/salary_slip_africa_standard/`

## Print format properties

| Property | Value |
|----------|-------|
| Name | Salary Slip Africa Standard |
| DocType | Salary Slip |
| Module | Payroll Africa |
| Standard | Yes |
| Type | Jinja |
| Disabled | No |
| Print Format Builder | No (raw Jinja HTML) |

## How to use

1. Open a Salary Slip (draft or submitted).
2. Click the **Print** icon (top-right of the form).
3. In the print dialog, select **Salary Slip Africa Standard** from the **Format** dropdown.
4. Click **Print** or **PDF**.

To make this the default print format for all Salary Slips, open **Customize Form**, choose **Salary Slip**, set **Default Print Format** to `Salary Slip Africa Standard` and save. The app does not set it as the default itself.

## Layout

The print format is composed of six sections, rendered with Espresso palette hex values (`#f8f8f8`, `#383838`, `#171717`, etc.) and the Inter/Helvetica font stack. Values are hardcoded (not CSS custom properties) so the PDF renderer (wkhtmltopdf) can resolve them.

![Print preview of the Kenya sample slip in Salary Slip Africa Standard](../images/salary-slip-africa-standard-01-preview.png)

### 1. Header

Two-column table:
- Left: Company name (`company.company_name`), company address and tax ID (if set), telephone.
- Right: "PAYSLIP" title, slip name (`doc.name`), pay date (`doc.posting_date` or `doc.end_date`).

### 2. Employee Details

Four-column table with:

| Left label | Left value | Right label | Right value |
|-----------|-----------|-------------|-------------|
| Employee ID | `doc.employee` | Pay Period | `doc.start_date – doc.end_date` |
| Employee Name | `doc.employee_name` | Working Days | `doc.total_working_days` |
| Department | `doc.department` | Payment Days | `doc.payment_days` |
| Designation | `doc.designation` | Leave Without Pay | `doc.leave_without_pay` |
| Payroll Country *(if set)* | `employee.payroll_country` | Branch | `doc.branch` |
| Tax PIN / ID *(if set)* | `employee.tax_id` or `employee.kra_pin` | | |

The `Payroll Country` row is conditionally rendered — it appears only when `employee.payroll_country` is non-empty. This allows the format to work for all 54 countries without modification.

### 3. Earnings & Deductions

Side-by-side two-column table:

**Earnings (left):**
- One row per earning component with `amount > 0`
- Subtotal row: **Gross Pay**

**Deductions (right):**
- One row per deduction component with `amount > 0` **and** `do_not_include_in_total = 0` (i.e. employee-only deductions)
- Subtotal row: **Total Deductions** (`doc.total_deduction`) — matches the listed rows exactly

**Employer Contributions (below deductions, conditional):**
- Rendered only when one or more `deductions` rows have `do_not_include_in_total = 1`
- A second table with heading **Employer Contributions**, listing each statutory employer-only row (e.g. NSSF Employer, Employer Housing Levy, NITA). No subtotal row — these amounts are not deducted from employee net pay.

All monetary amounts are formatted with `frappe.utils.fmt_money(amount, currency=currency)`, where `currency` is resolved as `doc.currency or company.default_currency or "KES"`.

### 4. Net Pay

Prominently displayed in a bordered box:
- **Net Pay** label with the formatted `doc.net_pay` amount (monospace, 14pt).
- Below the box: net pay in words (`doc.total_in_words`) if set.

### 5. Year-to-Date Summary

Conditionally rendered table (only when any earning row has a `year_to_date` value or `doc.year_to_date` is set):

| Column | Source |
|--------|--------|
| Gross YTD | Sum of `year_to_date` across all earning rows |
| Deductions YTD | Sum of `year_to_date` across all deduction rows |
| Net YTD | `doc.year_to_date` if set, else Gross YTD − Deductions YTD |

### 6. Footer

Centered footer note: *"This is a computer-generated payslip and does not require a signature."* — followed by the resolved country name (`employee.payroll_country or company.country`).

## Employer contributions on the printout

Employer-only statutory rows (`NSSF Employer`, `Employer Housing Levy`, `NITA` and their equivalents for other countries) are stored in the `deductions` child table as statistical rows (`do_not_include_in_total = 1`, `statistical_component = 1`). This HRMS version has no `employer_contributions` child table on Salary Slip.

The print format (v0.0.4+) excludes these rows from the Deductions table by checking `not row.do_not_include_in_total`. They are instead shown in a separate **Employer Contributions** block below the deductions table. The **Total Deductions** subtotal (`doc.total_deduction`) now matches the printed deduction rows exactly.
