---
title: Cost to Company
order: 230
---

The **Cost to Company** report shows the full employer cost of each employee for a payroll period: gross pay, all employee deductions, net pay, every employer-only statutory contribution as a separate dynamic column, and the computed cost-to-company total. It runs across all countries and all companies in a single view, making it useful for board-level payroll cost reporting.

![Cost to Company report showing Angola sample data for March 2026](../images/cost-to-company-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Restricts rows to salary slips for that company. Leave blank to include all companies. |
| Employee | `employee` | Link → Employee | Restricts to a single employee. |
| Department | `department` | Link → Department | Restricts to all employees in the department. |
| From Date | `from_date` | Date | Minimum `start_date` of salary slips included (`ss.start_date >= from_date`). |
| To Date | `to_date` | Date | Maximum `end_date` of salary slips included (`ss.end_date <= to_date`). |

## Columns

Fixed columns appear first:

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Department | `department` | Link → Department | Department at time of payroll. |
| Designation | `designation` | Link → Designation | Job title at time of payroll. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` from the salary slip. |
| Employee Deductions | `employee_deductions` | Currency | Sum of all non-statistical deduction components on the slip (income tax, social security employee share, etc.). |
| Net Pay | `net_pay` | Currency | `ss.net_pay` from the salary slip. |

**Dynamic employer-contribution columns** — one column per unique `salary_component` found in `tabSalary Detail` where `parentfield = 'deductions'` and `statistical_component = 1` across all slips in the filter range. Column `fieldname` is the component name lower-cased with spaces replaced by underscores. Columns are sorted alphabetically by component name. Typical examples: `inss_employer_ao`, `inss_pension_employer_cd`.

Two fixed trailing columns:

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Total Employer Contributions | `total_employer_contributions` | Currency | Sum of all dynamic employer-contribution columns for the row. |
| Cost to Company | `cost_to_company` | Currency | `gross_pay + total_employer_contributions`. |

## Calculation

1. Salary slips are selected: `docstatus = 1` plus any applied filter conditions.
2. A single `tabSalary Detail` query fetches all deduction rows for those slips.
3. Rows with `statistical_component = 1` are treated as employer-only contributions; rows without are treated as employee deductions.
4. `employee_deductions` = sum of non-statistical deduction amounts on the slip.
5. `total_employer_contributions` = sum of statistical deduction amounts on the slip.
6. `cost_to_company` = `gross_pay + total_employer_contributions`.

The report does **not** add employer contributions to gross pay to compute net pay; `net_pay` is taken directly from `ss.net_pay`. The employer-contribution columns exist for cost transparency, not for payroll accounting.

## Export and scheduling

Use the **Export** button (CSV, Excel, PDF) in the report toolbar. Schedule via **Auto Email Report** in the Frappe Desk to deliver monthly to finance leadership.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Employer Contributions](employer-contributions.md) — employer-only view without net pay / employee columns
- [Statutory Deductions Summary](statutory-deductions-summary.md) — summarises statutory deductions without dynamic columns
