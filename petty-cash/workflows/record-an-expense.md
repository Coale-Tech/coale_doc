---
title: Record an expense
order: 10
---

Spend from the float against an expense template. The app posts a submitted Journal Entry that debits the expense and credits petty cash.

![Record Expense dialog](../images/record-an-expense-01-dialog.png)

## Prerequisites

- A [float](../getting-started/set-up-a-float.md) with at least one expense template.
- A balance at least equal to the amount.
- Submit access to Journal Entry.

## Steps

1. On the **Dashboard**, choose **Record Expense**.
2. Pick the **Expense Type** (a template). Its description, linked Journal Entry Template and debit account appear under the field.
3. Enter the **Amount**. The dialog shows "Sufficient balance available" or "Amount exceeds available balance".
4. Set the **Expense Date**.
5. Leave **Cost Center** at the float's, or choose another non-group cost centre of the same company to charge the cost elsewhere.
6. Enter the **Receipt Reference** (required when the float demands it) and a description.
7. Choose **Record Expense**.

The button stays disabled until a template is chosen, the amount is above zero and within the balance, a date is set, and a receipt reference is given when required. A balance below 1000 shows an amber low-balance warning; this threshold is fixed in the page code and is separate from the float's replenishment trigger.

## What the system does

`create_expense` rechecks the amount, the balance and the receipt rule on the server, then creates and submits one Journal Entry:

- Voucher type **Cash Entry**, or the voucher type and naming series of the template's Journal Entry Template.
- Debit: the template's debit account, else the float's default expense account.
- Credit: the float's petty cash account.

## Verify

The toast names the new voucher. It appears under **Journal Entries** and **Transactions** as an Expense, and the balance on the dashboard falls by the amount.

## Errors

| Message | Cause |
|---|---|
| Insufficient petty cash balance. Current balance: N | Amount above the GL balance |
| Amount must be greater than zero | Zero or negative amount |
| Receipt reference is required | The float requires one and none was entered |
| No expense account configured for this template | The template and the float both lack an expense account |
