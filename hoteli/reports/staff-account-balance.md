---
title: Staff Account Balance
order: 180
---

The Staff Account Balance report shows, for each employee, how much has been charged to their staff account, how much of it is settled, what is still owed, the date of the last charge and the number of charges that are still open. Accounts and restaurant managers use it to see who owes what before payroll and to follow up open charges. The figures come from [Staff Account Transaction](../reference/staff-account-transaction.md) records; see [Staff accounts](../workflows/staff-accounts.md) for how charges arise. Open it at `/desk/query-report/Staff Account Balance`.

![Staff Account Balance report for one department showing two employees with total charges, outstanding balance and pending transactions](../images/staff-account-balance-01-report.png)

## Roles

System Manager, Hotel Manager, Restaurant Manager, Accounts Manager. The report is a script report on **Staff Account Transaction** with a total row.

## Filters

| Filter | Fieldname | Type | Default | Mandatory | Description |
|---|---|---|---|---|---|
| Employee | `employee` | Link (Employee) | none | No | Show one employee only. |
| Department | `department` | Link (Department) | none | No | Show employees of one department. |
| From Date | `from_date` | Date | Today minus 1 month | No | Only charges with a **Transaction Date** on or after this date are counted. |
| To Date | `to_date` | Date | Today | No | Only charges with a **Transaction Date** on or before this date are counted. |
| Show Only Outstanding | `show_only_outstanding` | Check | Ticked | No | Hides employees whose remaining amount is zero or less. |

There are no dependent filters.

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| Employee | `employee` | Link (Employee) | Employee ID. |
| Employee Name | `employee_name` | Data | Employee name. |
| Department | `department` | Link (Department) | Department on the charges. |
| Designation | `designation` | Data | Designation on the employee record. |
| Total Charges | `total_charges` | Currency | Sum of **Amount** of the employee's charges in the period. |
| Total Repayments | `total_repayments` | Currency | Sum of **Paid Amount** of those charges. |
| Outstanding Balance | `outstanding_balance` | Currency | Sum of **Remaining Amount** of those charges. Shown red above zero, blue below zero and teal at zero. |
| Last Transaction Date | `last_transaction_date` | Date | Latest **Transaction Date** among the charges. |
| Pending Transactions | `pending_transactions` | Int | Number of charges whose status is `Pending` or `Partially Settled`. Shown orange when above zero. |

## How the numbers are calculated

- Only records of type `Charge` with a transaction date between **From Date** and **To Date** are used, grouped by employee, name and department. If an employee's charges carry different departments, they appear on separate rows.
- **Total Charges**, **Total Repayments** and **Outstanding Balance** are the sums of **Amount**, **Paid Amount** and **Remaining Amount**. For every charge, Outstanding Balance equals Total Charges minus Total Repayments.
- With **Show Only Outstanding** ticked, an employee is listed only when the sum of **Remaining Amount** is above zero.
- In the example above, the department filter shows two employees with 1,500.00 and 3,400.00 outstanding. The total row at the bottom shows 4,900.00 charged, 0.00 repaid and 4,900.00 outstanding.

## Buttons

- **Staff Account Transactions** opens the list of all charges.

## Export and print

Use **Actions > Export** for CSV or Excel, or the printer icon for a PDF. The total row is included in the export.

## Related pages

- [Staff accounts](../workflows/staff-accounts.md), [Staff Account Transaction](../reference/staff-account-transaction.md).
- [Supplier Statement Report](supplier-statement-report.md), [Negative Stock Report](negative-stock-report.md).
