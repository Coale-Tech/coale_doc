---
title: Replenish cash
order: 30
---

Top the float up from the bank. A manager posts the cash movement immediately, and a custodian can ask for it as a draft.

![Replenish Petty Cash dialog](../images/replenish-cash-01-dialog.png)

## Replenish now

Prerequisites: write access to the float (Accounts Manager or System Manager) and submit access to Journal Entry; a **Bank Account for Replenishment** on the float; a balance below the imprest amount.

1. On the **Dashboard**, choose **Replenish Cash**.
2. The dialog shows the current balance, the imprest amount and the suggested replenishment (imprest minus balance). Choose **Use Suggested** or type an amount.
3. Set the date, bank account and a reference number for the withdrawal.
4. Choose **Replenish Cash**.

The server posts a submitted Journal Entry of voucher type **Bank Entry** that debits petty cash and credits the bank account. The cheque number is `REP-<date>` unless you supply a reference. If the balance is at or above the imprest amount it stops with "No replenishment needed. Petty cash is at or above imprest level." If you leave the amount empty through the API it defaults to the shortfall; an amount you supply is used as given.

## Request a replenishment

A custodian who cannot post uses the **Replenishments** tab.

![Replenishments tab](../images/replenish-cash-02-requests-tab.png)

1. Choose **New Request**.
2. Enter the posting date, the requested amount (the shortfall is suggested) and a reason.
3. Choose **Create Request**.

`create_replenishment_request` needs a bank account on the float and an amount above zero. It saves a **draft** Bank Entry. An Accounts Manager reviews it in the Journal Entry form and submits it.

## Verify

The new voucher is listed in **Replenishments** as Draft or Completed, and after submission the dashboard balance rises. The tab lists Bank Entries that debit the float's petty cash account.
