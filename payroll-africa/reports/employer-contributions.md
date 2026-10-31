---
title: Employer Contributions
order: 290
---

The **Employer Contributions** report lists every statutory employer-side contribution per employee per payroll period across all countries. Unlike [Cost to Company](cost-to-company.md), this report omits employee deductions and net pay; it is designed for the accounting team reconciling employer payroll obligations — pension fund remittances, provident fund contributions, social insurance, risk insurance — to the general ledger.

![Employer Contributions report showing Angola sample data for March 2026](../images/employer-contributions-01-report.png)

## Filters

| Filter | Fieldname | Type | Description |
|---|---|---|---|
| Company | `company` | Link → Company | Restricts rows to that company's submitted slips. Leave blank for all. |
| From Date | `from_date` | Date | Minimum `ss.start_date` of included slips. |
| To Date | `to_date` | Date | Maximum `ss.end_date` of included slips. |

## Columns

Fixed leading columns:

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link → Employee | Employee ID. |
| Employee Name | `employee_name` | Data | Employee display name. |
| Gross Pay | `gross_pay` | Currency | `ss.gross_pay` from the salary slip. |

**Dynamic employer-contribution columns** — one column per unique `salary_component` where `parentfield = 'deductions'` and `statistical_component = 1` in `tabSalary Detail` across the filtered slips. Columns are sorted alphabetically. Fieldnames are the component name lower-cased with spaces replaced by underscores.

Fixed trailing column:

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Total Employer Cost | `total_employer_cost` | Currency | Sum of all dynamic employer-contribution columns for the row. |

## Calculation

1. Submitted salary slips are selected with the filter conditions applied.
2. All `tabSalary Detail` rows are fetched in a single query where `statistical_component = 1` and `parentfield = 'deductions'`.
3. Each unique `salary_component` becomes a dynamic column.
4. Each employer-contribution amount is placed in the matching dynamic column for the slip's employee row.
5. `total_employer_cost` = sum of all dynamic column amounts for that row.

## Export and scheduling

Use the **Export** button for CSV / Excel. The resulting file provides the row-by-row detail needed to fill statutory remittance schedules for each fund.

## Permissions

| Role | Access |
|---|---|
| HR User | Can run |
| HR Manager | Can run |

## Related pages

- [Cost to Company](cost-to-company.md) — adds employee deductions, net pay, and the cost-to-company total
- [Statutory Deductions Summary](statutory-deductions-summary.md)
