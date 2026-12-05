---
title: Staff Account Transaction
order: 320
---

A Staff Account Transaction records one amount charged to an employee's staff account, for example a restaurant bill that an employee is allowed to settle later. The record holds the employee, the amount, how much is paid and still owed, the status and links to the invoice and accounting documents behind the charge. Cashiers create charges from the Restaurant POS (see [Staff accounts](../workflows/staff-accounts.md)); the records are listed at `/desk/staff-account-transaction`, and the totals per employee are in the [Staff Account Balance](../reports/staff-account-balance.md) report.

![Staff Account Transaction list filtered to five pending charges with outstanding balance per employee](../images/staff-account-transaction-01-list.png)

![Staff Account Transaction form for a pending charge of 1,500 showing the outstanding balance indicator and references section](../images/staff-account-transaction-02-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Series | `naming_series` | Select | Yes | Option `SAT-.YYYY.-`. |
| Employee | `employee` | Link | Yes | The employee who is charged. Link to **Employee**. |
| Employee Name | `employee_name` | Read Only | No | Fetched from `employee.employee_name`. |
| Department | `department` | Link | No | Fetched from `employee.department`. Link to **Department**. |
| Transaction Type | `transaction_type` | Select | Yes | The only option is `Charge`. |
| Transaction Date | `transaction_date` | Date | Yes | Default `Today`. |
| Amount | `amount` | Currency | Yes | Amount charged to the employee. |
| Paid Amount | `paid_amount` | Currency | No | Read-only. Part of the amount already settled. Can change after submission. |
| Remaining Amount | `remaining_amount` | Currency | No | Read-only. `Amount` minus `Paid Amount`. Can change after submission. |
| Status | `status` | Select | Yes | Options: `Pending`, `Partially Settled`, `Settled`. Default `Pending`. Calculated on save (see below). Can change after submission. |
| Settlement Method | `settlement_method` | Select | No | Options: blank, `Manual`, `Salary Deduction`. |
| **References** *(section break)* | | | | |
| POS Invoice | `restaurant_order` | Link | No | Link to **POS Invoice**. |
| Sales Invoice | `sales_invoice` | Link | No | The invoice that was charged to the staff account. Link to **Sales Invoice**. |
| Payment Entry | `payment_entry` | Link | No | Payment Entry that moved the invoice to the staff account. Link to **Payment Entry**. |
| Additional Salary | `additional_salary` | Link | No | Salary deduction created for this charge. Link to **Additional Salary**. |
| Description | `description` | Small Text | No | Free text. The POS charge writes `Invoice {name} charged to staff account`. |
| Outstanding Balance | `outstanding_balance` | Currency | No | Read-only. The employee's total remaining amount across all charges, including this one. |
| Amended From | `amended_from` | Link | No | Read-only. Set when the record is amended. Link to **Staff Account Transaction**. |

## Naming, structure and links

Module `hoteli`. Naming: by the **Series** field (`SAT-.YYYY.-`, for example `SAT-2026-00257`). Submittable. Track changes is on (version history). Renaming is allowed. Default sort `modified` DESC. Links to: **Employee**, **Department**, **POS Invoice**, **Sales Invoice**, **Payment Entry**, **Additional Salary**.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Hotel Manager | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |
| Restaurant Manager | Yes |  |  |  | Yes | Yes | Yes | Yes | Yes |

The Submit permission is not part of the shipped permission set. Grant Submit with the Role Permissions Manager to the roles that charge bills to staff accounts (typically the cashier role), because the POS charge saves and submits the record as the logged-in user.

## Controller behaviour

`staff_account_transaction.py` recalculates the record on every save (`validate`):

- **Employee Name** and **Department** are copied from the employee.
- For a `Charge`, the amount is treated as fully paid when an **Additional Salary** is linked or **Settlement Method** is `Manual` or `Salary Deduction`; otherwise **Paid Amount** is 0. **Remaining Amount** is `Amount` minus `Paid Amount`.
- **Status** is `Settled` when nothing remains, `Partially Settled` when part is paid, otherwise `Pending`.
- **Outstanding Balance** is the sum of the **Remaining Amount** of the employee's other charges plus this one.

**Before cancel (`before_cancel`)**

- `Cannot cancel transaction linked to Additional Salary {0}. Cancel the Additional Salary first.`

The form shows an **Outstanding Balance** indicator (red when above zero, green otherwise) and, after choosing an employee on a new record, the message **Current Balance**. The list view colours the status: Pending orange, Partially Settled blue, Settled green. The whitelisted method `get_staff_account_balance(employee)` returns the total remaining amount of the employee's charges.

When a cashier charges a bill, `charge_to_staff_account` (in `staff_account_api.py`) creates the record:

- `Employee {0} is not active` when the employee is not Active.
- `Amount must be greater than zero` when the amount is 0 or less.
- It uses the Mode of Payment `Staff Account` (created when missing) and the account `Staff Charges`; without that account it stops with the title `Missing Staff Charges Account`.
- A draft POS invoice is submitted with the `Staff Account` payment. A Payment Entry (outstanding invoice) or a Journal Entry (invoice already paid) moves the amount to the staff charges account. The Staff Account Transaction is then inserted and submitted with status `Pending`.

`charge_invoice_to_staff_account(sales_invoice, employee)` is the call the POS uses. It needs a Finance, Manager, Front Desk or Restaurant role and returns:

- `Sales Invoice and Employee are required`
- `Sales Invoice {0} not found`
- `Invoice has no amount to charge`

## Related pages

- [Staff accounts](../workflows/staff-accounts.md), [Staff Account Balance](../reports/staff-account-balance.md).
- [Hotel Settings](hotel-settings.md), [Restaurant Settings](restaurant-settings.md).
