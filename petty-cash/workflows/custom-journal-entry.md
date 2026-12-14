---
title: Post a custom journal entry
order: 40
---

Post a balanced entry that is not a template expense, for example a correction or an unusual cost. The tab on the Petty Cash page creates a submitted Journal Entry with one debit line and one credit line.

![Journal Entries tab](../images/custom-journal-entry-01-tab.png)

## Prerequisites

Submit access to Journal Entry. The accounts and cost centres you use must belong to the float's company.

## Steps

1. Open the **Journal Entries** tab and choose **New Journal Entry**.
2. Fill the header: posting date, title, entry type (Journal Entry, Inter Company Journal Entry, Bank Entry, Cash Entry or other types offered), optional finance book, and the user remark. The company is fixed to the float's.
3. In the **Debit (Expense)** block pick the account and amount. The **Credit (Petty Cash)** block is filled with the petty cash account and mirrors the amount. Both blocks default to the float's cost centre.
4. Watch the indicator: it reads **Balanced** when debit equals credit.
5. Choose **Create Journal Entry**.

The form refuses the same account on both sides, a debit of zero, and unequal amounts.

## What the system does

`create_journal_entry` posts in the float's company, requires the float's petty cash account to appear in the entry, rejects any account of another company, validates each cost centre, then inserts and submits.

> **Note:** The API accepts any number of account rows. The tab builds exactly two. Use the API or the standard Journal Entry form for split entries.

## Verify

The entry is listed under **Recent Journal Entries** with its type and status, and in **Transactions** if it touches the petty cash account.
