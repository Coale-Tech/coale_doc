---
title: Trust Account Ledger
order: 160
---

The **Trust Account Ledger** is the permanent, read-only record of every trust movement. A row is written automatically when a [Trust Account Transaction](trust-account-transaction.md) is submitted or cancelled; you never create one by hand. Only System Manager and Legal Admin can read it. The [Trust Account Statement](../reports/trust-account-statement.md) report is built from it.

![Trust Account Ledger list](../images/trust-accounting-04-ledger-list.png)

Names follow `TAL-.YYYY.-.######`.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Transaction | `transaction` | Link |  | Links to `Trust Account Transaction`. |
| Client | `client` | Link | Yes | Links to `Customer`. |
| Transaction Date | `transaction_date` | Date |  |  |
| Transaction Type | `transaction_type` | Data |  |  |
| Amount | `amount` | Currency |  |  |
| Balance Change | `balance_change` | Currency |  |  |
| Balance After | `balance_after` | Currency |  |  |
| Description | `description` | Small Text |  |  |

## Naming and type

- DocType: `Trust Account Ledger` (module Client Services), standard.
- Naming: `TAL-.YYYY.-.######`, for example `TAL-2026-000006`.
- Linked DocTypes: `Trust Account Transaction`, `Customer`.
- Track changes: yes.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes |  |  |  |  |
| Legal Admin | Yes |  |  |  |  |
