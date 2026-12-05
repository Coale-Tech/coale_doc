---
title: Petty cash
order: 220
---

Petty cash is the small cash float a cashier keeps to pay everyday costs: transport, cleaning supplies, a supplier who must be paid in cash. The Petty Cash page of the web app (`/Hotel/petty-cash`) shows the float balance, records each expense against an expense template, pays supplier invoices from the float, and tops the float up from the bank. Every action posts a Journal Entry or Payment Entry against the petty cash account, so the balance always equals the General Ledger. Settings are described in [Petty Cash Settings](../reference/petty-cash-settings.md); a top-up that goes through approval uses [Petty Cash Replenishment Request](../reference/petty-cash-replenishment-request.md).

![Petty cash dashboard with current balance, imprest amount, today's expenses and quick actions](../images/petty-cash-01-dashboard.png)

## Prerequisites

- [Petty Cash Settings](../reference/petty-cash-settings.md) has the company and petty cash account, and for top-ups the bank account. At least one expense template exists.
- The user has one of the roles System Manager, Accounts Manager, Accounts User or Restaurant Cashier. Replenishing the float needs System Manager or Accounts Manager.
- The petty cash page is in the Finance group of the sidebar (**Petty Cash**). The **Settings** tab is visible to managers, and to cashiers when **Allow Cashiers to View Settings** is ticked.

## Read the dashboard

Open `/Hotel/petty-cash`. The **Dashboard** tab shows:

- **Current Balance** and the **Imprest** amount. The balance is the General Ledger balance of the petty cash account.
- A status card: **Balance OK**, or **Replenishment Needed** (with a red `!` on the tab) when the balance is below the **Replenishment Trigger**.
- **Today's Expenses** with the number of transactions and the amount received today.
- **Quick Actions**: **Pay Supplier**, **Record Expense** and **Replenish Cash**.
- **Recent Transactions** (the last 20 postings on the account).

If the account is not configured, the page shows `Petty Cash account not configured` and managers get a **Configure Settings** button.

## Record an expense

1. On the **Dashboard** click **Record Expense**.
2. Choose the **Expense Type** (an expense template, shown as `Template name (Category)`). The card below shows the template and its debit account.
3. Enter the **Amount**. The dialog shows `Sufficient balance available` or an insufficient balance warning.
4. Set the **Expense Date**, enter the **Receipt Reference** (required when **Require Receipt Reference** is ticked in the settings, otherwise optional) and an optional **Description**.
5. Click **Record Expense**.

![Record Expense dialog with expense type, amount, date, receipt reference and description](../images/petty-cash-02-record-expense.png)

What the system does: it creates and submits a Journal Entry of type Cash Entry that debits the template's debit account (or the **Default Expense Account**) and credits the petty cash account (or the template's credit account). The receipt reference is stored as the cheque number and the remark defaults to `Petty cash expense: {template}`. When **Link Transactions to POS Session** is ticked and the entry carries a POS opening entry, the entry is linked to it.

## Pay a supplier from petty cash

1. Click **Pay Supplier**. The dialog shows `Petty Cash Available` with the balance, or `Low Petty Cash Balance`.
2. Search the **Supplier** and select it. The supplier's currency, payable account and **Outstanding Invoices** appear.
3. Enter the **Payment Amount**, tick the invoices to pay, and click **Auto-Allocate** to distribute the amount over the ticked invoices in the order listed, or type an amount against each invoice. **Clear** removes the ticks and allocations. **Total Allocated** shows the sum.
4. Check **Posting Date**, **Mode of Payment**, **Reference No** (a reference such as `PC-{date}-{supplier}` is generated when empty), **Payment Amount**, **Reference Date** and **Remarks**.
5. Click **Create Payment Entry**.

![Pay Supplier dialog listing the supplier's outstanding invoices with allocation fields](../images/petty-cash-06-pay-supplier.png)

What the system does: it creates and submits a Payment Entry (type Pay, party type Supplier) paid from the petty cash account and allocates it to the ticked invoices (only rows with an amount above zero). The supplier's balance drops on the [Supplier Statement Report](../reports/supplier-statement-report.md).

## Replenish the float

1. A manager clicks **Replenish Cash**. The dialog shows the **Current Balance**, the **Imprest Amount** and a **Suggested Replenishment** that restores the balance to the imprest level; **Use Suggested** copies it into **Replenishment Amount**.
2. Check **Replenishment Date** and the **Bank Account** (prefilled from the settings), and enter the **Reference Number** of the withdrawal.
3. Click **Replenish Cash**. The line **After Replenishment** shows the resulting balance.

![Replenish Petty Cash dialog with balance, imprest amount, suggested replenishment and bank account](../images/petty-cash-05-replenish-cash.png)

What the system does: it creates and submits a Bank Entry Journal Entry that debits the petty cash account and credits the bank account. The cheque number defaults to `REP-{date}`.

### Replenishment requests

The **Replenishments** tab lists the replenishment Bank Entries that debit the petty cash account, with date, requested amount and status (Draft, Completed or Cancelled). **New Request** asks for **Posting Date**, **Petty Cash Account**, **Requested Amount** and **Reason for Replenishment** and creates a draft Bank Entry (debit petty cash, credit the settings bank account). A manager reviews and submits that draft from `/desk/journal-entry`. A request that follows the document approval flow is entered in Desk as a [Petty Cash Replenishment Request](../reference/petty-cash-replenishment-request.md).

![Replenishments tab listing replenishment entries with status](../images/petty-cash-03-replenishments.png)

## Other tabs

- **Transactions**: the postings on the petty cash account with **From Date**, **To Date** and **Type** (All Types, Expense, Replenishment). Columns: Date, Type, Voucher, In, Out, Against, Description. The tab badge shows today's expense count.
- **Journal Entries**: a form to create a Journal Entry (Company, Posting Date, Title, Entry Type, debit lines with Account, Debit Amount, Cost Center, party and reference fields, and the petty cash credit line) and the list of recent Journal Entries that touch the petty cash account.
- **Payments**: a form to create a Payment Entry (Posting Date, Party Type, Party, Amount, Mode of Payment, Reference No, Reference Date, Remarks) and the list of recent Payment Entries paid from or to the petty cash account.
- **Settings**: edits [Petty Cash Settings](../reference/petty-cash-settings.md), including the expense templates (add, edit, delete) and the **Allow Cashiers to View Settings** switch.

![Settings tab of the petty cash page](../images/petty-cash-04-settings.png)

## How to verify

- The **Current Balance** on the dashboard changes by the amount of the entry; refresh with the **Refresh** button.
- The entry is in **Transactions** with its Journal Entry or Payment Entry number, or in `/desk/journal-entry` and `/desk/payment-entry`.
- In the General Ledger the petty cash account shows the matching debit or credit.

## Common errors and fixes

| Message | Cause | Fix |
|---|---|---|
| `Petty Cash Settings not configured` | The settings record has no petty cash account. | Save the settings. |
| `Amount must be greater than zero` | The amount is 0 or negative. | Enter a positive amount. |
| `Receipt reference is required` | **Require Receipt Reference** is ticked and the field is empty. | Enter the receipt number. |
| `Expense template '{0}' not found` | The template was removed from the settings. | Choose another expense type. |
| `No expense account configured for this template` | The template and the settings have no debit account. | Set **Debit Account (Expense)** on the template or **Default Expense Account**. |
| `Insufficient petty cash balance. Current balance: {0}` | The amount is above the float. | Replenish first or reduce the amount. |
| `Not permitted to create journal entries` | The user lacks an Accounts or cashier role. | Assign a role from the prerequisites. |
| `Not permitted to replenish petty cash. Requires Accounts Manager role.` | A cashier tried to replenish. | Ask an Accounts Manager. |
| `No replenishment needed. Petty cash is at or above imprest level.` | The balance is at or above the imprest amount and no amount was given. | Enter an amount, or leave the float as it is. |
| `Bank account not specified and no default configured` | No bank account in the dialog or the settings. | Select the bank account or set it in the settings. |
| `Bank account not configured in Petty Cash Settings` | **New Request** was used without a bank account in the settings. | Set **Bank Account for Replenishment**. |
| `Supplier {0} not found` | The supplier no longer exists. | Select another supplier. |
| `Not permitted to modify petty cash settings` | The user is not a manager. | Use an Accounts Manager or System Manager account. |

## Related pages

- [Petty Cash Settings](../reference/petty-cash-settings.md), [Petty Cash Replenishment Request](../reference/petty-cash-replenishment-request.md).
- [Supplier Statement Report](../reports/supplier-statement-report.md), [Staff accounts](staff-accounts.md).
