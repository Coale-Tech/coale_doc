---
title: Staff accounts
order: 210
---

A staff account lets an employee take a restaurant or bar bill on account instead of paying at the till. The cashier charges the bill to the employee from the Restaurant POS, Hoteli moves the amount from the sales invoice to the Staff Charges account and records a Staff Account Transaction, and managers read the balance per employee in the Staff Account Balance report. This page covers recording a charge and checking what each employee owes. The record is described in [Staff Account Transaction](../reference/staff-account-transaction.md) and the report in [Staff Account Balance](../reports/staff-account-balance.md).

## Prerequisites

- The employee is **Active** in HR.
- The company has a non-group account named **Staff Charges** (an asset account for amounts owed by employees). Without it the charge stops with the title `Missing Staff Charges Account`.
- The Mode of Payment `Staff Account` is created automatically on the first charge.
- The cashier's role can open the Restaurant POS and has Submit permission on **Staff Account Transaction** (see [Staff Account Transaction](../reference/staff-account-transaction.md#permissions)).
- The bill is a served order that appears in the POS finalize list.

## Charge a bill to an employee

1. Open the Restaurant POS at `/Hotel/pos/restaurant` and click **Finalize Order**. The **Finalize Orders** dialog opens on the **Served Orders** tab.
2. Tick the checkbox of exactly one served order. The **Charge to Staff** button is enabled only when one order is selected.
3. Click **Charge to Staff**. The **Charge to Staff Account** dialog shows the invoice and the **Amount to Charge**: the outstanding amount of the order, or its grand total when nothing is outstanding.
4. Type in the search box to find the employee by name, department or designation. The list shows Employee, Department and the employee's current **Balance**.
5. Click the employee's row, then click **Confirm Charge**. A message such as `Charged 1,500.00 to {employee name}'s staff account` confirms the charge and the dialog closes.

## What the system does in the background

- A draft POS invoice is submitted with the payment mode `Staff Account` for the full amount.
- A Payment Entry (when the invoice has an outstanding amount) or a Journal Entry (when the invoice was already paid) moves the amount to the **Staff Charges** account.
- A **Staff Account Transaction** of type `Charge` is created and submitted with status `Pending`. It carries the employee, the amount, the invoice reference and the description `Invoice {name} charged to staff account`. Its **Remaining Amount** equals the amount.
- The employee's **Outstanding Balance** rises by the amount.

## Record a charge without an invoice

A manager can also create a charge directly in Desk, for example for a meal allowance overrun that has no invoice.

1. Go to `/desk/staff-account-transaction` and click **Add Staff Account Transaction**.
2. Choose the **Employee**, set **Transaction Date** and **Amount**, and enter a **Description**. The **Transaction Type** is `Charge`.
3. Save and submit. No ledger entries are posted for a record made this way; it only appears in the staff balances.

![Staff Account Transaction form for a pending charge with employee, amount, remaining amount and status](../images/staff-account-transaction-02-form.png)

## Check balances

1. Open `/desk/staff-account-transaction` to see the charges with their status and outstanding balance.

   ![Staff Account Transaction list with pending charges for two employees](../images/staff-account-transaction-01-list.png)

2. Open the **Staff Account Balance** report (`/desk/query-report/Staff Account Balance`) to see one row per employee with total charges, repayments, outstanding balance and the number of open charges.

   ![Staff Account Balance report with two employees and a total row](../images/staff-account-balance-01-report.png)

3. In the web app, open **Payments** (`/Hotel/payments`) and select the **Staff Charges** tab for the same figures, with cards for Total Charges, Total Repayments, Outstanding Balance, Pending Transactions, Employees and Total Transactions, and an **Export CSV** button.

## How to verify

- The new Staff Account Transaction has the status `Pending` and the invoice in **Sales Invoice**.
- The employee's row in the Staff Account Balance report increases by the amount.
- The Journal Entry or Payment Entry that moved the amount is listed in **Payment Entry** or in the General Ledger under the `Staff Charges` account.

## Common errors and fixes

| Message | Cause | Fix |
|---|---|---|
| `Employee {0} is not active` | The employee's status is not Active. | Choose an active employee or reactivate the employee in HR. |
| `Amount must be greater than zero` | The charge amount is 0 or negative. | Charge an invoice with an amount to pay. |
| `Invoice has no amount to charge` | The invoice has nothing outstanding and no grand total. | Select another order. |
| `Sales Invoice {0} not found` | The invoice was deleted or renamed. | Reload the finalize list and select the order again. |
| `Sales Invoice and Employee are required` | The dialog was confirmed without an employee. | Select the employee row first. |
| `Missing Staff Charges Account` | The company has no account named **Staff Charges**. | Create the account under the company's assets and charge again. |
| `Insufficient Permission for Staff Account Transaction` | The cashier's role has no Submit permission on **Staff Account Transaction**. | Grant Submit with the Role Permissions Manager. |

## Related pages

- [Staff Account Transaction](../reference/staff-account-transaction.md), [Staff Account Balance](../reports/staff-account-balance.md).
- [Petty cash](petty-cash.md), [Chef dashboard and production](chef-dashboard-and-production.md).
