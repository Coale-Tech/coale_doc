---
title: Review and export transactions
order: 50
---

The Transactions tab lists the GL rows of the petty cash account, so what you see is what the books hold.

![Transactions tab](../images/review-and-export-transactions-01-list.png)

## Steps

1. Open the **Transactions** tab.
2. Filter by **From Date**, **To Date** and **Type** (All Types, Expense, Replenishment). Choose **Search**, or **Reset**.
3. Choose rows per page (25, 50 or 100). The footer shows total in, total out and net for the filtered rows.
4. Tick rows and choose **Export Selected**, or choose **Export** with nothing ticked to download all filtered rows as CSV.

The server returns up to 500 rows per request by default (`get_petty_cash_transactions`), so for a longer period narrow the date range.

## Other tabs

| Tab | Content |
|---|---|
| Journal Entries | Non-cancelled Journal Entries that touch the petty cash account |
| Payments | Payment Entries paid from or to the petty cash account |
| Replenishments | Bank Entries that debit the petty cash account |

Each list links to the voucher form.
