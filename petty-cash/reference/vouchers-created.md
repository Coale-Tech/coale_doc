---
title: Vouchers the app creates
order: 30
---

The app adds no transaction DocType. Everything is a standard ERPNext voucher, which is why reports, cancellations and audits work as usual.

| Action | Voucher | Type or detail | Debit | Credit |
|---|---|---|---|---|
| Record Expense | Journal Entry (submitted) | **Cash Entry**, or the template's Journal Entry Template | Template or default expense account | Petty cash account |
| Replenish Cash | Journal Entry (submitted) | **Bank Entry**, cheque no `REP-<date>` by default | Petty cash account | Bank account |
| Replenishment request | Journal Entry (draft) | **Bank Entry** | Petty cash account | Bank account |
| Pay Supplier | Payment Entry (submitted) | Pay, supplier party | Supplier payable account | Petty cash account |
| Custom journal entry | Journal Entry (submitted) | Chosen entry type | Your debit | Your credit |

## Cancelling

Cancel a voucher from its own form. Cancelled vouchers drop out of the Journal Entries and Payments lists, and their GL entries are reversed, so the balance corrects itself.

## Role

The fixture role **Petty Cash Custodian** is created on install.
