---
title: Petty Cash
order: 10
---

Petty Cash (app `petty_cash`, publisher CoaleTech) is an imprest petty cash console for ERPNext v16. One Desk page, `/desk/petty-cash`, lets a custodian record expenses, pay suppliers, post journal entries and replenish cash, with a balance that is always the live balance of the petty cash account in the general ledger.

The source is public at `https://github.com/Coale-Tech/petty_cash` and is licensed GPL-3.0. The app requires ERPNext and, per its README, Frappe and ERPNext v16.

![Petty Cash dashboard](images/dashboard-01-overview.png)

## The idea

Every money movement is a native ERPNext voucher: a Journal Entry (Cash Entry) for an expense, a Payment Entry for a supplier payment, a Journal Entry (Bank Entry) for a replenishment. The app keeps no second ledger. The balance on the dashboard is the GL balance of the float's petty cash account, so it cannot drift from the books.

A **Petty Cash Float** is one fund per cost centre, with its own cash account, imprest amount and replenishment trigger. A company can run any number of floats.

## What is in the app

| Part | What it gives you | Where |
|---|---|---|
| Petty Cash page | Dashboard, Transactions, Journal Entries, Payments, Replenishments and Settings tabs | `/desk/petty-cash` |
| Petty Cash Float | The fund definition, with expense templates | `/desk/petty-cash-float` |
| Customer Statement | A script report and a PDF print format for a customer ledger with ageing | Selling sidebar, and **View** menu on a Customer |
| Add Multiple Items | A **Select Items** dialog with stock per warehouse, on selling, buying and stock documents | Items table of those documents |

> **Note:** Customer Statement and Add Multiple Items ship in this app but are not petty cash features. They are documented here because installing the app installs them.

## Sections

- [Getting started](getting-started/README.md): install, create a float, give people access.
- [Workflows](workflows/README.md): record an expense, pay a supplier, replenish, post a journal entry, review and export, add multiple items.
- [Reference](reference/README.md): the two DocTypes and the vouchers the app creates.
- [Reports](reports/README.md): Customer Statement.
- [Administration](administration/README.md): API methods, troubleshooting, upgrade and uninstall.
- [Developer](developer/README.md): architecture and extension points.
